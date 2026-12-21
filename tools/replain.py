"""Re-render unposted non-xmas reels that still carry Christmas decor, in queue order; commit+push every 3.
Usage: python3 tools/replain.py [minutes]   (done list: tools/replain_done.txt, so the next run resumes)"""
import csv, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch, briefs, hooks
os.chdir(batch.OUT)
DONE = 'tools/replain_done.txt'
TRAILER = "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01YLnQLWQR8QRu6efbdurv3S"
libs = {fn: l for l, fn in batch.PLAN}
libs.update({e[2]: e[1] for e in briefs.ENTRIES})

def git(*a):
    subprocess.check_call(['git'] + list(a))

def todo():
    done = set(open(DONE).read().split()) if os.path.exists(DONE) else set()
    posted = {r[0] for r in csv.reader(open('posted.csv'))}
    out = []
    for r in list(csv.reader(open('schedule.csv', newline='')))[1:]:
        fn = r[3]; n = int(r[0])
        if fn not in posted and fn not in done and '_xmas_' not in fn and 51 <= n <= 138 and n != 56:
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

if __name__ == '__main__':
    end = time.time() + 60 * float(sys.argv[1] if len(sys.argv) > 1 else 50)
    batchf = []
    for fn in todo():
        if time.time() > end:
            break
        t = time.time(); tmp = f'/tmp/claude-0/re_{fn}'
        subprocess.check_call([sys.executable, 'tools/make.py', libs[fn], tmp])
        os.replace(tmp, fn)   # atomic: never a partial file in the repo
        batchf.append(fn); print(fn, round(time.time() - t), 's', flush=True)
        if len(batchf) == 3:
            commit(batchf); batchf = []
    if batchf:
        commit(batchf)
    print('left', len(todo()), flush=True)
