"""Score the models' answers against known_answers.csv, and compare them with each other.

Save each answer as answers/NAME.csv, then run: python score.py
"""
import csv
import re
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).parent
RULES = ["H1", "K1", "D1", "S1", "A1", "N0"]
posts = {int(r["id"]): r for r in csv.DictReader((HERE / "known_answers.csv").open(encoding="utf-8"))}


def read(path):
    """Read an answer, ignoring code fences or text around the table."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, line in enumerate(lines) if re.match(r"\s*id\s*,", line))
    answer = {}
    for row in csv.reader(lines[start + 1:], skipinitialspace=True):
        if len(row) >= 2 and row[0].strip().isdigit():
            words = row[2].strip().strip('"') if len(row) > 2 else ""
            answer[int(row[0])] = (set(re.findall("|".join(RULES), row[1])), words)
    return answer


def alpha(answers, rule):
    """Krippendorff's alpha for one yes-or-no rule. 1 is full agreement, 0 is chance."""
    units = [[rule in a[i][0] for a in answers if i in a] for i in posts]
    units = [u for u in units if len(u) > 1]
    n = sum(map(len, units))
    observed = sum(2 * sum(u) * (len(u) - sum(u)) / (len(u) - 1) for u in units) / n
    yes = sum(map(sum, units))
    expected = 2 * yes * (n - yes) / (n * (n - 1))
    return 1 - observed / expected if expected else float("nan")


answers = {p.stem: read(p) for p in sorted((HERE / "answers").glob("*.csv"))}
for name, answer in answers.items():
    missing = sorted(set(posts) - set(answer))
    invented = [i for i, (_, w) in answer.items()
                if i in posts and w and not all(part.strip(" .\"'").lower() in posts[i]["text"].lower()
                                                for part in re.split(r"\.\.\.|…|;|\|", w))]
    print(f"\n{name}: {len(answer)} answers, missing {missing or 'none'}, trigger words not in the post: {invented or 'none'}")
    for rule in RULES:
        truth = {i for i in answer if i in posts and rule in posts[i]["expected"]}
        given = {i for i in answer if i in posts and rule in answer[i][0]}
        print(f"  {rule}  found {len(truth & given)} of {len(truth)}, wrongly given {sorted(given - truth) or 'never'}, missed {sorted(truth - given) or 'none'}")
if len(answers) > 1:
    print("\nAgreement between the models (Krippendorff's alpha):")
    for rule in RULES:
        print(f"  {rule}  {alpha(list(answers.values()), rule):.2f}")
