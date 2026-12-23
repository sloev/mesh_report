"""Label posts with one open model on this machine.

pip install llama-cpp-python
python panel.py MODEL.gguf POSTS.csv OUT.csv [RUNS]     (POSTS.csv needs the columns id and text)

Every post is labelled twice unless RUNS is 1, with the rules and the posts in a different order.
"""
import csv
import json
import random
import sys
import time
from pathlib import Path

from llama_cpp import Llama, LlamaGrammar

HERE = Path(__file__).parent
model, source, target = sys.argv[1:4]
RUNS = int(sys.argv[4]) if len(sys.argv) > 4 else 2
LABELS = ["A1", "S1", "D1", "H1", "K1", "N0"]
GRAMMAR = LlamaGrammar.from_string(r'''
root ::= "{\"labels\": [" label (", " label)? "], \"words\": \"" char* "\"}"
label ::= "\"A1\"" | "\"S1\"" | "\"D1\"" | "\"H1\"" | "\"K1\"" | "\"N0\""
char ::= [^"\\\n]
''', verbose=False)

llm = Llama(model, n_ctx=2048, n_threads=4, seed=1, verbose=False)
rules = (HERE / "rules.md").read_text(encoding="utf-8")
posts = [(r["id"], r["text"]) for r in csv.DictReader(open(source, encoding="utf-8"))]
done = {}
if Path(target).exists():
    done = {(r["id"], r["run"]) for r in csv.DictReader(open(target, encoding="utf-8"))}


def instructions(run):
    """The second run lists the rules in the opposite order."""
    head, rest = rules.split("RULES\n")
    lines, tail = rest.split("\n\n", 1)
    order = lines.split("\n")
    return head + "RULES\n" + "\n".join(order if run == 1 else order[::-1]) + "\n\n" + tail


with open(target, "a", newline="", encoding="utf-8") as handle:
    out = csv.writer(handle, lineterminator="\n")
    if not done:
        out.writerow(["id", "run", "labels", "words"])
    start = time.time()
    for run in range(1, RUNS + 1):
        order = posts[:]
        random.Random(run).shuffle(order)
        for number, text in order:
            if (number, str(run)) in done:
                continue
            answer = llm.create_chat_completion(
                messages=[{"role": "user", "content": f'{instructions(run)}\nPOST:\n"""\n{text}\n"""\n\nAnswer with JSON only.'}],
                grammar=GRAMMAR, temperature=0, max_tokens=70)["choices"][0]["message"]["content"]
            try:
                data = json.loads(answer)
            except ValueError:  # cut off in the middle of the words
                data = {"labels": [x for x in LABELS if f'"{x}"' in answer], "words": answer.split('"words": "')[-1]}
            labels = [x for x in LABELS if x in data["labels"]]
            if "A1" in labels:
                labels = [x for x in labels if x != "S1"]
            if len(labels) > 1:
                labels = [x for x in labels if x != "N0"]
            out.writerow([number, run, " ".join(labels), data["words"]])
            handle.flush()
print(f"{Path(model).name}: {time.time() - start:.0f} s")
