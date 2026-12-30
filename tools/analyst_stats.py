#!/usr/bin/env python3
"""usage: analyst_stats.py <post_analytics.json> -> per-reel table, medians by slot/length/weekday. Reels aged>=24h only."""
import json,sys,statistics as st,datetime as d
j=json.load(open(sys.argv[1]));now=d.datetime.now(d.timezone.utc)
rows=[]
for r in j['reels']:
    t=d.datetime.fromisoformat(r['postedAt'].replace('Z','+00:00'))
    if (now-t).total_seconds()<86400: continue
    h=t.hour; slot='C' if h<5 else 'A' if h<14 else 'B'
    rows.append(dict(id=r['shortcode'],t=t,slot=slot,wd=t.strftime('%a'),v=r.get('views'),s=r.get('saves'),sh=r.get('shares'),dur=r.get('durationSeconds'),skip=r.get('skipRate'),w=r.get('avgWatchedPct'),cap=r['captionPreview'][:40]))
vs=[x['v'] for x in rows if x['v'] is not None]
med=st.median(vs);print('n',len(rows),'median',med,'2x',2*med)
for x in sorted(rows,key=lambda x:-(x['v'] or 0)):print(x['id'],x['t'].strftime('%m-%d %H'),x['slot'],x['v'],x['s'],x['sh'],x['dur'],x['skip'],x['w'],x['cap'])
def grp(k,f=lambda x:x):
    g={}
    for x in rows:
        if x['v'] is not None:g.setdefault(f(x[k]) if k!='dur' else f(x),[]).append(x['v'])
    return {a:(len(b),st.median(b)) for a,b in g.items()}
print('slot',grp('slot'));print('weekday',grp('wd'))
print('len',grp('dur',lambda x:'<=30' if x['dur'] and x['dur']<=30 else '>30'))
