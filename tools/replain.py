"""Re-render unposted non-xmas reels that still carry Christmas decor, in queue order; commit+push every 3.
Usage: python3 tools/replain.py [minutes]   (done list: tools/replain_done.txt, so the next run resumes)"""
import csv, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import library, batch, briefs, hooks, make, reel
os.chdir(batch.OUT)
DONE = 'tools/replain_done.txt'
TRAILER = "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01YLnQLWQR8QRu6efbdurv3S"
libs = {fn: l for l, fn in batch.PLAN}
libs.update({e[2]: e[1] for e in briefs.ENTRIES})
libs['138_tut_canon-chords-in-bb.mp4'] = 'm93'   # renamed from 93

def git(*a):
    subprocess.check_call(['git'] + list(a))

def todo():
    done = set(open(DONE).read().split()) if os.path.exists(DONE) else set()
    posted = {r[0] for r in csv.reader(open('posted.csv'))}
    out = []
    for r in list(csv.reader(open('schedule.csv', newline='')))[1:]:
        fn = r[3]; n = int(r[0])
        if fn not in posted and fn not in done and '_xmas_' not in fn and 75 <= n <= 138:
            out.append(fn)
    return out

def captions(files):
    rows = list(csv.reader(open('schedule.csv', newline='')))
    for r in rows[1:]:
        if r[3] in files and int(r[0]) in hooks.CAPTIONS:
            end = next(e for e in briefs.E if e in r[4])
            r[4] = hooks.CAPTIONS[int(r[0])] + end
    with open('schedule.csv', 'w', newline='') as fh:
        csv.writer(fh, lineterminator='\r\n').writerows(rows)

def commit(files):
    git('pull', '-q', '--rebase', '--autostash', 'origin', 'main')
    captions(files)
    with open(DONE, 'a') as fh:
        fh.write(''.join(f + '\n' for f in files))
    git('add', DONE, 'schedule.csv', *files)
    git('commit', '-q', '-m', 'Producer: plain (no Christmas decor) re-render ' + ' '.join(f.split('_')[0] for f in files) + '\n\n' + TRAILER)
    git('pull', '-q', '--rebase', '--autostash', 'origin', 'main')
    git('push', '-q', 'origin', 'main')

def render(fn):
    """Video only (plain theme via make.dress); the existing QA-checked audio stream is copied unchanged."""
    song = make.dress(library.LIB[libs[fn]](), fn)
    assert song['theme'] == 'plain', fn
    sil, vid, tmp = '/tmp/claude-0/sil.wav', '/tmp/claude-0/re_v.mp4', '/tmp/claude-0/re_m.mp4'
    ff = ['ffmpeg', '-loglevel', 'error', '-y']
    subprocess.check_call(ff + ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', str(song['duration']), sil])
    reel.render_video(song, sil, vid)
    subprocess.check_call(ff + ['-i', vid, '-i', fn, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', tmp])
    os.replace(tmp, fn)   # atomic: never a partial file in the repo

if __name__ == '__main__':
    end = time.time() + 60 * float(sys.argv[1] if len(sys.argv) > 1 else 50)
    batchf = []
    for fn in todo():
        if time.time() > end:
            break
        t = time.time(); render(fn)
        batchf.append(fn); print(fn, round(time.time() - t), 's', flush=True)
        if len(batchf) == 3:
            commit(batchf); batchf = []
    if batchf:
        commit(batchf)
    print('left', len(todo()), flush=True)
