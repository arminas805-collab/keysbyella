#!/usr/bin/env python3
"""Stack qa_measure.py thumbnails: python3 tools/qa_montage.py a.mp4 b.mp4 ... -> $QA_OUT/m0.jpg, m1.jpg (4 reels each)."""
import sys,os,glob
from PIL import Image,ImageDraw
out=os.environ.get('QA_OUT','/tmp/claude-0/qa'); files=sys.argv[1:]
for k in range(0,len(files),4):
    rows=[]
    for f in files[k:k+4]:
        stem=os.path.basename(f)[:-4]
        fr=sorted(glob.glob(f'{out}/{stem}_*.jpg'),key=lambda p:float(p.rsplit('_',1)[1][:-4]))[:5]
        im=Image.new('RGB',(1800,640),'white')
        for i,p in enumerate(fr): im.paste(Image.open(p),(360*i,0))
        ImageDraw.Draw(im).text((5,5),stem,fill='red')
        rows.append(im.resize((1500,533)))
    o=Image.new('RGB',(1500,536*len(rows)),'red')
    for i,r in enumerate(rows): o.paste(r,(0,536*i))
    o.save(f'{out}/m{k//4}.jpg',quality=85)
    print(f'{out}/m{k//4}.jpg')
