#!/usr/bin/env python3
"""List unposted PASS reels longer than N seconds (default 30), in posting order.
Duration comes from the newest qa.csv note ('35.4s'). Usage: python3 tools/long_queue.py [max_seconds]
Producer: re-render/trim these (cap 22 s) BEFORE they reach the front of the queue."""
import csv, re, sys
lim = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
posted = {r[0] for r in csv.reader(open('posted.csv', newline='')) if r}
qa = {}
for r in csv.reader(open('qa.csv', newline='')):
    if len(r) >= 7 and r[2] == "PASS":
        m = re.search(r'(\d+(?:\.\d+)?)s\b', r[6])
        if m: qa[r[0]] = float(m.group(1))
rows = [r for r in csv.reader(open('schedule.csv', newline='')) if r and r[0].isdigit()]
n = 0
for r in rows:
    f = r[3]
    if f in posted or f not in qa or qa[f] <= lim: continue
    n += 1; print(f"{r[0]:>4} {qa[f]:5.1f}s {f}")
print(f"{n} unposted PASS reels > {lim:.0f}s")
