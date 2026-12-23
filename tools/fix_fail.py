"""One-command Reviewer-FAIL fix. Usage: python3 tools/fix_fail.py [--gain DB] [--plain] N [N ...]
N = reel number (file found in schedule.csv). --gain re-muxes audio with volume=DB (video copied);
--plain re-renders the video without Christmas decor (tools/replain.render, audio copied);
then deletes ALL qa.csv rows of the file (so the Reviewer must re-check) and prints qa_measure flags.
Run in background: nohup timeout 600 python3 tools/fix_fail.py --plain 74 75 76 > /tmp/claude-0/fix.log 2>&1 &"""
import csv, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replain
args = sys.argv[1:]
gain = float(args[args.index('--gain') + 1]) if '--gain' in args else 0.0
if '--gain' in args: del args[args.index('--gain'):args.index('--gain') + 2]
plain = '--plain' in args
nums = [a for a in args if a.isdigit()]
sched = {r[0]: r[3] for r in list(csv.reader(open('schedule.csv', newline='')))[1:]}
files = [sched[n] for n in nums]
for fn in files:
    if plain:
        replain.render(fn)
    if gain:
        tmp = '/tmp/claude-0/fix_g.mp4'
        subprocess.check_call(['ffmpeg', '-loglevel', 'error', '-y', '-i', fn, '-c:v', 'copy', '-af', f'volume={gain}dB',
                               '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp])
        os.replace(tmp, fn)
    rows = open('qa.csv', newline='').read().splitlines(keepends=True)
    open('qa.csv', 'w', newline='').writelines(l for l in rows if not l.startswith(fn + ','))
    print('fixed', fn, flush=True)
    subprocess.call([sys.executable, 'tools/qa_measure.py', fn])
