"""PRODUCER: full re-render (audio+video, so falling notes match the swung audio) of queue reels. Usage: python3 tools/reswing.py N [N ...]
Needed after a change in chords.py audio timing (swing 12-27). Deletes the file's qa rows (Reviewer must re-check) and prints qa_measure flags.
Run in background: nohup timeout 900 python3 tools/reswing.py 95 96 > /tmp/claude-0/reswing.log 2>&1 &"""
import csv, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import library, batch, briefs, make, reel
libs = {fn: l for l, fn in batch.PLAN}
libs.update({e[2]: e[1] for e in briefs.ENTRIES})
libs['138_tut_canon-chords-in-bb.mp4'] = 'm93'
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sched = {r[0]: r[3] for r in list(csv.reader(open('schedule.csv', newline='')))[1:]}
for n in sys.argv[1:]:
    fn = sched[n]; s = make.dress(library.LIB[libs[fn]](), fn)
    wav, tmp = '/tmp/claude-0/rs.wav', '/tmp/claude-0/rs.mp4'
    make.audio(s, wav); reel.render_video(s, wav, tmp); os.replace(tmp, fn)
    rows = open('qa.csv', newline='').read().splitlines(keepends=True)
    open('qa.csv', 'w', newline='').writelines(l for l in rows if not l.startswith(fn + ','))
    open("tools/swing_done.txt", "a").write(fn + "\n")
    print('reswung', fn, 'swing', s.get('swing'), flush=True)
    subprocess.call([sys.executable, 'tools/qa_measure.py', fn])
