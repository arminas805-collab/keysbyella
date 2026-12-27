#!/usr/bin/env python3
"""COACH: do Reviewer scores predict views? Usage: calibrate.py views.csv   (views.csv: file,views). Latest qa row per file.
Prints per score_viral band: n, median views, share above account median. Needs >= 20 reels with views."""
import csv, sys, statistics as st
v = {r[0]: float(r[1]) for r in list(csv.reader(open(sys.argv[1])))[1:] if r[1].strip()}
q = {}
for r in list(csv.reader(open('qa.csv', encoding='utf-8')))[1:]: q[r[0]] = r
rows = [(q[f][3], x) for f, x in v.items() if f in q and q[f][3]]
if len(rows) < 20: sys.exit(f'only {len(rows)} reels with views and score: too few, keep thresholds')
med = st.median(x for _, x in rows)
for s in sorted({s for s, _ in rows}):
    xs = [x for t, x in rows if t == s]
    print(f'viral {s}: n={len(xs)} median={st.median(xs):.0f} above_account_median={sum(x > med for x in xs)/len(xs):.0%}')
