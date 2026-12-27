#!/usr/bin/env python3
"""PUBLISHER/PRODUCER: next candidates with a VARIETY rule. Usage: pick_next.py [n=5] [gap=5]
Candidate = unposted + latest qa row PASS (non-xmas after 12-25). Skips a family (progression/song) seen in the last `gap` posts when an
alternative exists. Also prints the family mix of the whole queue (repetition check). Family = filename minus number, _tut_, key suffix."""
import csv, re, sys, collections
n = int(sys.argv[1]) if len(sys.argv) > 1 else 5; gap = int(sys.argv[2]) if len(sys.argv) > 2 else 5
def fam(f):
    b = re.sub(r'^\d+_(xmas_)?(tut_|hook_)?', '', f[:-4])
    b = re.sub(r'-(in|key)-[a-g](b|s|-flat|-sharp)?(-?m(inor)?)?$', '', b)
    b = re.sub(r'-(e|a|d|g|c|f|bb|eb|ab)-minor$', '', b)
    b = re.sub(r'-3-steps$|-left-hand$', '', b)
    for k in ('canon', 'royal-road', 'andalusian', 'saddest', '50s-loop', 'pop-loop', 'rock-chords', '12-bar-blues', 'jazz-251', 'minor-jazz',
              'dreamy-loop', '3-chords', 'campfire', 'folk-3', 'ode-to-joy', 'gymnopedie', 'twinkle', 'fur-elise', 'moonlight', 'jazz'):
        if k in b: return k
    return b
posted = [r[0] for r in list(csv.reader(open('posted.csv')))[1:]]
qa = {}
for r in list(csv.reader(open('qa.csv', encoding='utf-8')))[1:]: qa[r[0]] = r[2]
un = [r[3] for r in list(csv.reader(open('schedule.csv', newline='', encoding='utf-8')))[1:]
      if r[3] not in posted and qa.get(r[3]) == 'PASS' and '_xmas_' not in r[3]]
recent = [fam(f) for f in posted[-gap:]]; out = []
for f in un:
    if fam(f) not in recent: out.append(f); recent = (recent + [fam(f)])[-gap:]
    if len(out) == n: break
print('recent families:', [fam(f) for f in posted[-gap:]]); print('next (variety order):')
for f in out: print(' ', f, '[%s]' % fam(f))
print('queue mix:', collections.Counter(fam(f) for f in un).most_common(12))
