#!/usr/bin/env python3
"""Queue counter + next candidate. Usage: python3 tools/queue_count.py  (run from repo root)
Prints unposted, postable (QA PASS, name has _tut_/_xmas_/_hook_), unreviewed files, and the next candidate
(xmas first until 2026-12-25, then non-xmas; lowest number). Shows hours since last post (need >=3).
--project 92 93 : estimated post date (UTC, 3 slots/day, number order) for those numbers,
as "PASS only" and as "if all unreviewed pass". Sub-format swaps are ignored."""
import csv, re, datetime as dt, os, sys
rd=lambda f:list(csv.DictReader(open(f)))
sched=rd('schedule.csv'); posted={r['file']:r for r in rd('posted.csv')}
qa={}
for r in rd('qa.csv'): qa[r['file']]=r['verdict']  # last row wins
now=dt.datetime.now(dt.timezone.utc).replace(tzinfo=None); xmas_ok=now.date()<=dt.date(2026,12,25)
un=[r['file'] for r in sched if r['file'] not in posted and os.path.exists(r['file'])]
ok=lambda f:qa.get(f)=='PASS' and re.search(r'_(tut|xmas|hook)_',f)
post=[f for f in un if ok(f)]
noqa=[f for f in un if f not in qa]
num=lambda f:int(f.split('_')[0])
cands=sorted(post,key=lambda f:(('_xmas_' not in f) if xmas_ok else ('_xmas_' in f),num(f)))
if not xmas_ok: cands=[f for f in cands if '_xmas_' not in f]
print(f'unposted={len(un)} postable={len(post)} unreviewed={len(noqa)}')
print('unreviewed:',' '.join(sorted(noqa,key=num)))
print('next 5:',cands[:5])
ts=[r['posted_utc'] for r in posted.values() if r['posted_utc']]
if ts:
    last=dt.datetime.strptime(max(ts),'%Y-%m-%dT%H:%MZ'); print('last post',max(ts),f'{(now-last).total_seconds()/3600:.1f}h ago')

def project(files, want):
    left=list(files); t=now.replace(second=0,microsecond=0); out={}
    while left and len(out)<len(want):
        t+=dt.timedelta(minutes=1)
        if (t.hour,t.minute) not in ((0,7),(10,7),(17,7)): continue
        xm=t.date()<=dt.date(2026,12,25)
        pool=[f for f in left if xm or '_xmas_' not in f]
        if not pool: break
        f=min(pool,key=lambda f:(('_xmas_' not in f) if xm else False,num(f)))
        left.remove(f)
        if num(f) in want: out[num(f)]=t.strftime('%m-%d %H:%M')
    return out
if '--project' in sys.argv:
    want=[int(a) for a in sys.argv[sys.argv.index('--project')+1:]]
    a=project(post,want); b=project([f for f in un if qa.get(f)!='FAIL' and (ok(f) or f in noqa)],want)
    for n in want: print(f'{n}: PASS-only {a.get(n,"not posted")} | all-pass {b.get(n,"not posted")}')
