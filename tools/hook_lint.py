#!/usr/bin/env python3
"""Hook vs caption lint for unposted reels. Usage (repo root): python3 tools/hook_lint.py [--all]
Builds each month.py entry's song dict (no render), reads the on-screen hook, and prints
(a) hooks shared by 2+ unposted reels, (b) New Year / Christmas themed hooks whose schedule caption has no matching theme word.
Reels from tools/briefs.py are not covered (their caption is written with the hook). Needs ~10 s."""
import csv, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import month, library, hooks as override
root = month.ROOT
rows = {r['file']: r for r in csv.DictReader(open(os.path.join(root, 'schedule.csv')))}
posted = {r['file'] for r in csv.DictReader(open(os.path.join(root, 'posted.csv')))}
hooks = {}
for e, (lib, fn) in zip(month.ENTRIES, month.PLAN):
    if fn in posted or fn not in rows: continue
    try: h = library.LIB[lib]()['hook'].replace('\n', ' ')
    except Exception as x: h = f'?{x.__class__.__name__}'
    hooks[fn] = override.HOOKS.get(int(fn.split('_')[0]), h).replace('\n', ' ')
by = {}
for fn, h in hooks.items(): by.setdefault(h, []).append(fn)
print('shared hooks:')
for h, fs in by.items():
    if len(fs) > 1: print(' ', repr(h), '->', [f.split('_')[0] for f in fs])
THEMES = [('2027|new year|resolution', '2027|new year|resolution|day 1'), ('christmas|carol', 'christmas|🎄|carol|jingle|silent|deck|joy')]
bad = 0
for fn, h in hooks.items():
    cap = rows[fn]['caption'].lower()
    for hk, cp in THEMES:
        if re.search(hk, h.lower()) and not re.search(cp, cap):
            print('MISMATCH', fn.split('_')[0], '| hook:', h, '| caption:', cap[:70]); bad += 1
print(f'checked {len(hooks)} unposted month.py reels, {bad} mismatches')
