"""Usage: python3 make.py <song> [out.mp4] | --frame <song> <t> <out.png> | --audio <song>"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy.io import wavfile
import library, variants, tunes, month, briefs, piano, reel, hooks

def dress(s, out):
    """Queue files: non-_xmas_ reels get the plain theme (no Christmas decor); hooks.py overrides shared hooks."""
    base = os.path.basename(out); num = base.split('_')[0]
    if num.isdigit():
        if '_xmas_' not in base:
            s['theme'] = 'plain'
        s['hook'] = hooks.HOOKS.get(int(num), s['hook'])
    return s

def audio(s, path):
    y = piano.render(s['notes'], pedal=s.get('pedal', []), tail=2.2)
    n = int(s['duration'] * piano.SR)
    if y.shape[1] < n:
        y = np.pad(y, ((0, 0), (0, n - y.shape[1])))
    y = y[:, :n].copy()
    fade = int(0.35 * piano.SR)
    y[:, -fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    wavfile.write(path, piano.SR, (np.clip(y.T, -1, 1) * 32767).astype(np.int16))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--frame':
        s = library.LIB[a[1]](); f = reel.Scene(s).frame(float(a[2]))
        cv2.imwrite(a[3], cv2.cvtColor(f, cv2.COLOR_RGB2BGR)); sys.exit()
    if a[0] == '--audio':
        s = library.LIB[a[1]](); audio(s, f'/tmp/claude-0/{a[1]}.wav'); sys.exit()
    name = a[0]; out = a[1] if len(a) > 1 else f'/tmp/claude-0/{name}.mp4'
    s = dress(library.LIB[name](), out)
    t0 = time.time(); wav = f'/tmp/claude-0/{name}.wav'; audio(s, wav); t1 = time.time()
    reel.render_video(s, wav, out); print(name, 'audio %.0fs video %.0fs dur %.1f' % (t1 - t0, time.time() - t1, s['duration']), out)
