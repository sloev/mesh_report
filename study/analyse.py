"""Analyse the panel's labels. Usage: python analyse.py KEY.csv POSTS.csv LABELS.csv [LABELS.csv ...]
Follows the method fixed in COMMUNITY_STUDY_PLAN.md. Prints totals only, never text or names."""
import csv, random, sys
from collections import defaultdict
from itertools import combinations
key = {r['id']: r for r in csv.DictReader(open(sys.argv[1]))}
text = {r['id']: r['text'].lower() for r in csv.DictReader(open(sys.argv[2]))}
S = []
for f in sys.argv[3:]:
    d = {}; ok = n = 0
    for r in csv.DictReader(open(f)):
        d[r['id'], r['run']] = set(r['labels'].split())
        if r['words']: n += 1; ok += r['words'].lower() in text[r['id']]
    S.append(d); same = sum(d[i, '1'] == d[i, '2'] for i in key)
    print(f.split('/')[-1], 'rows', len(d), '| same labels both runs', same, 'of', len(key), '| words copied exactly', ok, 'of', n)
C = ['reticulum', 'meshtastic', 'meshcore']
def alpha(l):
    U = [[l in s[i, r] for s in S] for i in key for r in '12']; m = len(S); n = m * len(U)
    o = sum(sum(u) * (m - sum(u)) * 2 / (m - 1) for u in U) / n; y = sum(map(sum, U))
    return 1 - o / (2 * y * (n - y) / (n * (n - 1))) if 0 < y < n else float('nan')
def verdict(l, need): return {i: all(sum(l in s[i, r] for s in S) >= need for r in '12') for i in key}
def groups(v, c):
    g = defaultdict(list)
    for i, k in key.items():
        if k['community'] == c: g[k['writer']].append(v[i])
    return list(g.values())
def draw(g, R):
    p = [x for w in R.choices(g, k=len(g)) for x in w]; return sum(p) / len(p)
def ci(x): x = sorted(x); return x[int(.025 * len(x))], x[int(.975 * len(x)) - 1]
for l, name, need in (('A1', 'Attacks a person', 3), ('K1', 'Kind', 2)):
    print(f'\n{name}: agreement on real comments {alpha(l):.2f}')
    for s, f in zip(S, sys.argv[3:]):
        print('   alone', f.split('/')[-1][2:10], {c: sum(l in s[i, '1'] and l in s[i, '2'] for i in key if key[i]['community'] == c) for c in C})
    v = verdict(l, need); R = random.Random(1); B = {}
    for c in C:
        g = groups(v, c); n = sum(map(len, g)); k = sum(map(sum, g)); B[c] = [draw(g, R) for _ in range(5000)]
        a, b = ci(B[c]); print(f'   {c}: {k} of {n} = {100*k/n:.1f}% ({100*a:.1f} to {100*b:.1f}), from {sum(any(w) for w in g)} of {len(g)} writers; upper limit if zero, by writers: {100*(1-.025**(1/len(g))):.0f}%')
    for a, b in combinations(C, 2):
        lo, hi = ci([x - y for x, y in zip(B[a], B[b])]); print(f'   {a} minus {b}: {100*lo:.1f} to {100*hi:.1f} points', 'DIFFERENCE' if lo > 0 or hi < 0 else 'no clear difference')
