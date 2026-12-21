#!/usr/bin/env python3
"""Reviewer measurements: python3 tools/qa_measure.py file.mp4 -> one JSON line; frames in $QA_OUT/<stem>_<t>.jpg"""
import sys,subprocess,json,os,re,numpy as np
from scipy.io import wavfile
from scipy.signal import stft
f=sys.argv[1]; out=os.environ.get('QA_OUT','/tmp/claude-0/qa'); stem=os.path.basename(f)[:-4]
os.makedirs(out,exist_ok=True)
def sh(c): return subprocess.run(c,capture_output=True,text=True)
pr=json.loads(sh(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f]).stdout)
v=[s for s in pr['streams'] if s['codec_type']=='video'][0]; a=[s for s in pr['streams'] if s['codec_type']=='audio']
dur=float(pr['format']['duration'])
r={'file':os.path.basename(f),'res':f"{v['width']}x{v['height']}",'vc':v['codec_name'],'ac':a[0]['codec_name'] if a else None,'dur':round(dur,1)}
e=sh(['ffmpeg','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-']).stderr
S=e[e.rfind('Summary:'):]
r['lufs']=float(re.search(r'I:\s+(-?[\d.]+) LUFS',S).group(1)); r['tp']=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',S).group(1))
w=f'{out}/{stem}.wav'; sh(['ffmpeg','-y','-i',f,'-ac','1','-ar','44100',w])
sr,x=wavfile.read(w); x=x.astype(float)/32768
on=np.where(np.abs(x)>0.01)[0]; r['start_s']=round(on[0]/sr,2) if len(on) else None
r['clip']=int((np.abs(x)>0.999).sum())
fr,t,Z=stft(x,sr,nperseg=4096); P=np.abs(Z)**2; tot=P.sum()
r['hb%']=round(100*P[fr>6000].sum()/tot,2); r['cent']=int((fr[:,None]*P).sum()/tot)
# pitch estimate first 8 s: dominant low-mid peaks via average spectrum
m=P[:, (t<8)].mean(1); band=(fr>60)&(fr<1100); idx=np.argsort(m*band)[-6:]
names=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def nm(h): n=round(69+12*np.log2(h/440)); return names[n%12]+str(n//12-1)
r['peaks']=sorted({nm(fr[i]) for i in idx if fr[i]>0})
# low-end energy and onsets
env=np.abs(x); h=sr//100; e10=env[:len(env)//h*h].reshape(-1,h).max(1)
sil=0;best=0
for q in e10<0.003:
    sil=sil+1 if q else 0; best=max(best,sil)
r['maxsil_s']=best/100
for tt in [0.3,2,6,12,max(dur-1.5,0)]:
    sh(['ffmpeg','-y','-ss',str(tt),'-i',f,'-frames:v','1','-vf','scale=360:-1',f'{out}/{stem}_{tt:.1f}.jpg'])
r['flags']=[k for k,bad in (('lufs',not -16<=r['lufs']<=-12),('tp',r['tp']>-1),('late_start',r['start_s'] is None or r['start_s']>0.5),('clip',r['clip']>0),('harsh',r['hb%']>8 or r['cent']>2500),('format',r['res']!='1080x1920' or r['vc']!='h264' or r['ac']!='aac' or not 3<=r['dur']<=90)) if bad]
print(json.dumps(r))
