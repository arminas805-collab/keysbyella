#!/usr/bin/env python3
"""WATCHER: did each of the last N days get its 3 slots (00:07, 10:07, 17:07 UTC, +-2h)? Usage: slot_check.py [days=2]
Prints posts per day, missing slots, double posts (same file or two posts < 3h apart)."""
import csv, sys
from datetime import datetime, timedelta, timezone
days = int(sys.argv[1]) if len(sys.argv) > 1 else 2
rows = list(csv.reader(open('posted.csv', encoding='utf-8')))[1:]
def ts(s): return datetime.strptime(s[:16], '%Y-%m-%dT%H:%M').replace(tzinfo=timezone.utc)
posts = sorted((ts(r[1]), r[0]) for r in rows if r[1])
now = datetime.now(timezone.utc)
files = [f for _, f in posts]
print('double files:', sorted({f for f in files if files.count(f) > 1}) or 'none')
for (a, _), (b, f) in zip(posts, posts[1:]):
    if b - a < timedelta(hours=3): print('GAP<3h:', a, b, f)
for d in range(days, -1, -1):
    day = (now - timedelta(days=d)).replace(hour=0, minute=0, second=0, microsecond=0)
    for h, m in ((0, 7), (10, 7), (17, 7)):
        slot = day.replace(hour=h, minute=m)
        if slot > now - timedelta(minutes=30): continue
        hit = [f for t, f in posts if abs((t - slot).total_seconds()) <= 7200]
        print(slot.strftime('%m-%d %H:%M'), hit[0] if hit else 'MISSING')
