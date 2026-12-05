import struct, subprocess, wave, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT=os.path.dirname(os.path.abspath(__file__)); SR=44100
# ---------- sampled piano from the system SoundFont ----------
def load_sf2(path):
    d=open(path,'rb').read(); ch={}
    def walk(a,b):
        while a+8<=b:
            i=d[a:a+4]; n=struct.unpack('<I',d[a+4:a+8])[0]
            if i in (b'RIFF',b'LIST'): walk(a+12,a+8+n)
            else: ch[i]=d[a+8:a+8+n]
            a+=8+n+(n&1)
    walk(0,len(d))
    rec=lambda k,f:[struct.unpack(f,ch[k][i:i+struct.calcsize(f)]) for i in range(0,len(ch[k]),struct.calcsize(f))]
    ph=rec(b'phdr','<20sHHHIII'); pb=rec(b'pbag','<HH'); pg=rec(b'pgen','<HH')
    ins=rec(b'inst','<20sH'); ib=rec(b'ibag','<HH'); ig=rec(b'igen','<HH'); sh=rec(b'shdr','<20sIIIIIBbHH')
    smp=np.frombuffer(ch[b'smpl'],dtype='<i2').astype(np.float32)/32768
    k=next(j for j,p in enumerate(ph[:-1]) if p[1]==0 and p[2]==0)
    inst=None
    for z in range(ph[k][3],ph[k+1][3]):
        for g in range(pb[z][0],pb[z+1][0]):
            if pg[g][0]==41 and inst is None: inst=pg[g][1]
    zones=[]; glob={}
    for z in range(ins[inst][1],ins[inst+1][1]):
        gens={ig[g][0]:ig[g][1] for g in range(ib[z][0],ib[z+1][0])}
        if 53 in gens: zones.append({**glob,**gens})
        else: glob=gens
    return zones,sh,smp
Z,SH,SMP=load_sf2('/usr/share/sounds/sf2/TimGM6mb.sf2')
def signed(v): return v-65536 if v>32767 else v
def note(m,dur,vel=70):
    def ok(z):
        lo,hi=z.get(43,0x7f00)&255,z.get(43,0x7f00)>>8; vl,vh=z.get(44,0x7f00)&255,z.get(44,0x7f00)>>8
        return lo<=m<=hi and vl<=vel<=vh
    z=next(z for z in Z if ok(z))
    _,st,en,ls,le,rate,root,corr,_,_=SH[z[53]]
    root=z.get(58,root); cents=(m-root)*100*1.0+signed(z.get(51,0))*100+signed(z.get(52,0))+corr
    step=2**(cents/1200)*rate/SR; n=int((dur+0.5)*SR); pos=np.arange(n)*step
    data=SMP[st:en]; a,b=ls-st,le-st
    if z.get(54,0)&1 and b>a: pos=np.where(pos>=b, a+np.mod(pos-a,b-a), pos)
    out=np.interp(pos,np.arange(len(data)),data,right=0)
    t=np.arange(n)/SR; env=np.exp(-t*0.9)*np.minimum(1,t/0.004)
    rel=t>dur; env[rel]*=np.exp(-(t[rel]-dur)*9)
    return out*env*(vel/100)
def render_audio(events,total,path):
    mix=np.zeros(int((total+1)*SR))
    for t,m,d in events:
        s=note(m,d, 58 if m<60 else 70); i=int(t*SR); mix[i:i+len(s)]+=s[:len(mix)-i]
    # warm low-pass + light room reverb
    F=np.fft.rfft(mix); f=np.fft.rfftfreq(len(mix),1/SR); F*=1/np.sqrt(1+(f/3200)**4)
    rng=np.random.default_rng(1); L=int(1.2*SR); ir=rng.standard_normal(L)*np.exp(-np.arange(L)/SR*5.5); ir/=np.sqrt((ir**2).sum())
    N=len(mix)+L; wet=np.fft.irfft(np.fft.rfft(np.fft.irfft(F,len(mix)),N)*np.fft.rfft(ir,N),N)[:len(mix)]
    y=np.fft.irfft(F,len(mix))+0.16*wet; y=y[:int(total*SR)]; y[-1500:]*=np.linspace(1,0,1500); y*=0.8/np.abs(y).max()
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes())
# ---------- drawing ----------
BG=(11,13,19); CREAM=(232,226,214); GREY=(135,135,140); CYAN=(45,215,250); YEL=(255,224,60); GREEN=(130,230,140); DARK=(8,10,14)
IB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
SB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def F(s,p=IB): return ImageFont.truetype(p,s)
def text(d,x,y,s,size,fill,font=IB): d.text((x,y),s,font=F(size,font),fill=fill,anchor='mm')
NAMES=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def keyboard(d,x0,y0,w,h,first,nwhite,hi,label=True):
    kw=w/nwhite; m=first; whites=[]
    while len(whites)<nwhite:
        if '#' not in NAMES[m%12]: whites.append(m)
        m+=1
    for i,m in enumerate(whites):
        x=x0+i*kw; on=m in hi
        d.rounded_rectangle([x+1.5,y0,x+kw-1.5,y0+h],10,fill=hi[m][0] if on else (232,226,212))
        if on and label:
            if hi[m][1]: 
                d.ellipse([x+kw/2-22,y0+h-112,x+kw/2+22,y0+h-68],fill=DARK); text(d,x+kw/2,y0+h-90,hi[m][1],28,(255,255,255))
            text(d,x+kw/2,y0+h-32,NAMES[m%12],28,DARK)
    for i,m in enumerate(whites):
        if NAMES[(m+1)%12].endswith('#') and i<nwhite-1:
            x=x0+(i+1)*kw; b=m+1
            d.rounded_rectangle([x-kw*0.3,y0,x+kw*0.3,y0+h*0.62],7,fill=hi[b][0] if b in hi else (22,22,26))
# ---------- reel: same 4 chords, tiny moves ----------
# (name, LH midi, [(RH midi, finger)])
CH=[('C',48,[(60,'1'),(64,'3'),(67,'5')]),('G',55,[(59,'1'),(62,'2'),(67,'5')]),
    ('Am',57,[(60,'1'),(64,'2'),(69,'5')]),('F',53,[(60,'1'),(65,'3'),(69,'5')])]
JUMP=[('C',48,[(60,'1'),(64,'3'),(67,'5')]),('G',55,[(67,'1'),(71,'3'),(74,'5')])]
def reel():
    segs=[]; t=0
    def add(label,col,chords,d):
        nonlocal t
        for c in chords: segs.append((t,d,label,col,c)); t+=d
    add('the jumpy way',(255,140,110),JUMP,1.2)
    add('smooth way · slow',CYAN,CH,2.4)
    add('see what stays put?',GREEN,CH,1.8)
    add('now in time',CYAN,CH,1.2); add('your turn',YEL,CH,1.2)
    total=t
    ev=[(s,m,d*0.95) for s,d,_,_,c in segs for m in [c[1]]+[n for n,_ in c[2]]]
    render_audio(ev,total,OUT+'/_a.wav')
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',OUT+'/_a.wav',
        '-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT+'/sample_reel_smooth-chords.mp4'],stdin=subprocess.PIPE)
    cache={}
    for fr in range(int(total*30)):
        i=max(j for j,s in enumerate(segs) if s[0]<=fr/30+1e-6)
        if i not in cache:
            s,d_,label,col,(name,lh,rh)=segs[i]
            im=Image.new('RGB',(1080,1920),BG); d=ImageDraw.Draw(im)
            text(d,540,170,'4 chords, tiny moves',68,CREAM,SB); text(d,540,238,'C · G · Am · F',38,GREY)
            w=d.textlength(label,font=F(66)); d.rounded_rectangle([540-w/2-48,335,540+w/2+48,455],60,fill=col); text(d,540,395,label,66,DARK)
            text(d,540,560,'RIGHT HAND',34,CYAN)
            text(d,540,645,'   '.join(NAMES[n%12] for n,_ in rh),96,(110,225,250))
            text(d,540,820,name,170,YEL)
            text(d,540,1010,'stop jumping between chords',60,YEL)
            hi={n:((70,218,245),f) for n,f in rh}; hi[lh]=((130,230,140),'5')
            d.rectangle([0,1145,1080,1722],fill=(4,5,8))
            keyboard(d,0,1160,1080,520,45,20,hi)
            text(d,540,1760,'green = left hand   blue = right hand   numbers = fingers',30,GREY)
            cache[i]=im.tobytes()
        p.stdin.write(cache[i])
    p.stdin.close(); p.wait(); os.remove(OUT+'/_a.wav'); return total
# ---------- carousel: before your first song ----------
W,H=1080,1350
def slide(i,title,sub=None):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    text(d,540,130,title,64,CREAM,SB)
    if sub: text(d,540,215,sub,40,YEL)
    text(d,540,1290,f'@keysbyella   {i}/7',30,GREY)
    return im,d
def lines(d,y,ls,size=46,gap=82,fill=CREAM):
    for k,s in enumerate(ls): text(d,540,y+k*gap,s,size,fill)
def hand(d,cx,left):
    xs=[-170,-80,10,100]; tops=[600,520,500,545]  # index..pinky for right hand
    sign=-1 if left else 1
    for k,(dx,top) in enumerate(zip(xs,tops)):
        x=cx+sign*(dx+50)*0.85
        d.rounded_rectangle([x-32,top,x+32,860],32,fill=(225,215,200))
        d.ellipse([x-26,top+10,x+26,top+62],fill=DARK); text(d,x,top+36,str(k+2),32,YEL)
    d.rounded_rectangle([cx-130,790,cx+130,1010],80,fill=(225,215,200))
    tx=cx-sign*165
    d.line([(cx-sign*80,940),(tx,780)],fill=(225,215,200),width=74)
    d.ellipse([tx-37,743,tx+37,817],fill=(225,215,200)); d.ellipse([tx-26,754,tx+26,806],fill=DARK); text(d,tx,780,'1',32,YEL)
def carousel():
    S=[]
    im,d=slide(1,'before your first song'); lines(d,430,['do these','4 things'],110,150,YEL)
    keyboard(d,60,760,960,330,60,8,{60:((70,218,245),'')}); lines(d,1190,['save this · swipe →'],44); S.append(im)
    im,d=slide(2,'1. sit right','2 minutes now, easier every day')
    lines(d,420,['sit on the front half of the bench','feet flat on the floor','forearms about level with the keys','shoulders loose, fingers curved'],44,130)
    lines(d,1040,['pain? stop. rest.','never force a stretch.'],48,80,(255,140,110)); S.append(im)
    im,d=slide(3,'2. number your fingers','thumbs are always 1'); hand(d,290,True); hand(d,790,False)
    text(d,290,1100,'left hand',44,CREAM); text(d,790,1100,'right hand',44,CREAM); S.append(im)
    im,d=slide(4,'3. find every C','just left of the 2 black keys')
    keyboard(d,40,420,1000,560,48,15,{m:((70,218,245),'') for m in (48,60,72)})
    lines(d,1100,['find all of them on your piano'],46); S.append(im)
    im,d=slide(5,'4. find every F','just left of the 3 black keys')
    keyboard(d,40,420,1000,560,48,15,{m:((130,230,140),'') for m in (53,65)})
    lines(d,1100,['C and F are your landmarks'],46); S.append(im)
    im,d=slide(6,'now play 5 notes','right thumb on middle C')
    keyboard(d,60,380,960,620,60,8,{m:((70,218,245),str(f)) for f,m in enumerate([60,62,64,65,67],1)})
    lines(d,1090,['up and down, slowly','one finger per key, no gaps'],46,80); S.append(im)
    im,d=slide(7,'save this checklist')
    lines(d,370,['1  sit right','2  thumbs are 1','3  C: left of 2 black keys','4  F: left of 3 black keys','5  play C D E F G'],50,120)
    lines(d,1080,['real pianist behind this page.','dm me for lessons.'],44,70,YEL); S.append(im)
    for i,im in enumerate(S,1): im.save(f'{OUT}/sample_carousel_{i}.jpg',quality=93)
    sheet=Image.new('RGB',(2160,1350*2//2),(60,60,60))
    sheet=Image.new('RGB',(2160,1350),(60,60,60))
    for i,im in enumerate(S): sheet.paste(im.resize((534,668)),((i%4)*542,(i//4)*682))
    sheet.save(OUT+'/_sheet.png')
print(reel()); carousel()
