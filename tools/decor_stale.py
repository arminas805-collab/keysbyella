"""Print numbers of unposted non-xmas reels (n>=78) last rendered before the 12-21 13:20 UTC reel.py fix: they probably carry garland.
Usage: python3 tools/decor_stale.py [COUNT]   -> then: nohup timeout 900 python3 tools/fix_fail.py --plain $(python3 tools/decor_stale.py 12) > /tmp/claude-0/fix.log 2>&1 &"""
import csv, subprocess, sys
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6; out = []
T = int(subprocess.check_output(['date', '-u', '-d', '2026-12-21 13:20:37', '+%s']))
posted = {r[0] for r in csv.reader(open('posted.csv'))}
for r in list(csv.reader(open('schedule.csv', newline='')))[1:]:
    fn, n = r[3], int(r[0])
    if fn in posted or '_xmas_' in fn or n < 78 or n >= 155: continue
    if int(subprocess.check_output(['git', 'log', '-1', '--format=%ct', '--', fn])) < T: out.append(n)
print(*out[:LIM], sep='\n')
