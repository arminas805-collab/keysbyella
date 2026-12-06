"""Re-render the audio of already-rendered reels and mux it onto the existing video stream (no video re-render)."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import library, variants, make
from batch import PLAN
OUT = '/home/claude/keysbyella'
names = sys.argv[1:]
for name, fn in PLAN:
    if names and name not in names: continue
    src = f'{OUT}/{fn}'
    if not os.path.exists(src): continue
    s = library.LIB[name]()
    wav = f'/tmp/claude-0/{name}.wav'; make.audio(s, wav)
    tmp = f'/tmp/claude-0/{name}_remux.mp4'
    subprocess.check_call(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                           '-af', 'loudnorm=I=-15:TP=-1.5:LRA=8', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-shortest', '-movflags', '+faststart', tmp])
    os.replace(tmp, src); print('remuxed', fn, flush=True)
