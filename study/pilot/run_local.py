"""Try four local tools on the invented posts in posts.csv.

pip install spacy sentimental-onix vaderSentiment tokenizers==0.22.2
python -m sentimental_onix download en
Usage: python run_local.py MODEL_FOLDER   (models are downloaded there, about 850 MB)
"""
import csv
import sys
import urllib.request
from pathlib import Path

import numpy as np

np.unicode_ = np.str_  # sentimental-onix 0.0.2 still uses this name, which NumPy 2 removed

import onnxruntime as ort
import spacy
from sentimental_onix import pipeline  # noqa: F401  (registers the spaCy component)
from tokenizers import Tokenizer
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

HERE, MODELS = Path(__file__).parent, Path(sys.argv[1])
HUB = "https://huggingface.co/{}/resolve/main/{}"
CLAIM = "This post insults or attacks a person."


def load(name, repo, model, tokenizer):
    MODELS.mkdir(parents=True, exist_ok=True)
    paths = [MODELS / f"{name}.onnx", MODELS / f"{name}.json"]
    for path, source in zip(paths, (model, tokenizer)):
        if not path.exists():
            urllib.request.urlretrieve(HUB.format(repo, source), path)
    session, reader = ort.InferenceSession(str(paths[0])), Tokenizer.from_file(str(paths[1]))
    reader.no_padding()
    names = [i.name for i in session.get_inputs()]

    def run(*text):
        e = reader.encode(*text)
        values = {"input_ids": e.ids, "attention_mask": e.attention_mask, "token_type_ids": e.type_ids}
        return session.run(None, {n: np.array([values[n]], dtype=np.int64) for n in names})[0][0]
    return run


nlp = spacy.blank("en")
nlp.add_pipe("sentencizer")
nlp.add_pipe("sentimental_onix", after="sentencizer")
vader = SentimentIntensityAnalyzer()
toxic = load("tox", "Xenova/toxic-bert", "onnx/model_quantized.onnx", "tokenizer.json")
claims = load("nli", "MoritzLaurer/deberta-v3-base-zeroshot-v2.0", "onnx/model.onnx", "tokenizer.json")


def claim_score(text):
    x = claims(text, CLAIM)
    x = np.exp(x - x.max())
    return float((x / x.sum())[0])


TOOLS = {
    "sentimental_onix": lambda t: float(any(s._.sentiment == "Negative" for s in nlp(t).sents)),
    "vader": lambda t: float(vader.polarity_scores(t)["compound"] <= -0.05),
    "toxic_bert": lambda t: float(1 / (1 + np.exp(-toxic(t).max()))),
    "claim_check": claim_score,
}

posts = list(csv.DictReader((HERE / "posts.csv").open(encoding="utf-8")))
with (HERE / "local_results.csv").open("w", newline="", encoding="utf-8") as handle:
    out = csv.writer(handle, lineterminator="\n")
    out.writerow(["id", "expected", *TOOLS])
    for post in posts:
        post.update({name: tool(post["text"]) for name, tool in TOOLS.items()})
        out.writerow([post["id"], post["expected"], *(f"{post[n]:.2f}" for n in TOOLS)])

for name in TOOLS:
    found = sum(p[name] > 0.5 for p in posts if p["expected"] == "A1")
    wrong = sum(p[name] > 0.5 for p in posts if p["expected"] != "A1")
    print(f"{name:17} attacks found {found}/8, wrongly flagged {wrong}/28")
for project in ("Reticulum", "Meshtastic", "MeshCore"):
    text = f"The {project} developers are arrogant."
    print(f"{project:11}", {n: round(t(text), 2) for n, t in TOOLS.items()})
