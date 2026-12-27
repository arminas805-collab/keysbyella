"""Generic chord-loop engine: any progression in any key, smooth voice leading, 3 passes (blocks, rhythm, arpeggio)."""
import copy
from songs import build
import library

SHARP = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
FLAT = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
TONIC = {'C': 0, 'G': 7, 'D': 2, 'A': 9, 'E': 4, 'B': 11, 'F': 5, 'Bb': 10, 'Eb': 3, 'Ab': 8, 'F#': 6,
         'Am': 9, 'Em': 4, 'Bm': 11, 'F#m': 6, 'Dm': 2, 'Gm': 7, 'Cm': 0, 'Fm': 5}
FLAT_KEYS = {'F', 'Bb', 'Eb', 'Ab', 'Dm', 'Gm', 'Cm', 'Fm'}
TYPES = {'maj': ([0, 4, 7], ''), 'min': ([0, 3, 7], 'm'), 'dom7': ([0, 4, 7, 10], '7'), 'maj7': ([0, 4, 7, 11], 'maj7'),
         'min7': ([0, 3, 7, 10], 'm7'), 'm7b5': ([0, 3, 6, 10], 'm7b5')}

# degrees are semitone offsets from the key tonic (minor keys: from the minor tonic)
PROGS = {
    'axis':    dict(ch=[(0, 'maj'), (7, 'maj'), (9, 'min'), (5, 'maj')], bpm=96, tag='#pianochords #chordprogression',
                    hooks=["4 chords.\nhalf the songs you know", "the pop loop.\n4 chords, endless hits", "the 4 chords\nbehind 100 songs"], sub="I - V - vi - IV"),
    'sad':     dict(ch=[(0, 'min'), (8, 'maj'), (3, 'maj'), (10, 'maj')], bpm=80, tag='#pianochords #sadsongs',
                    hooks=["the saddest 4 chords\nin pop", "same 4 chords,\nsadder key", "4 chords that\nmake everyone cry"], sub="vi - IV - I - V"),
    'fifties': dict(ch=[(0, 'maj'), (9, 'min'), (5, 'maj'), (7, 'maj')], bpm=92, tag='#pianochords #oldies',
                    hooks=["the 50s loop.\nheart and soul chords", "doo-wop chords.\nI vi IV V", "the oldest 4-chord trick\nin pop"], sub="I - vi - IV - V"),
    'royal':   dict(ch=[(5, 'maj'), (7, 'maj'), (4, 'min'), (9, 'min')], bpm=96, tag='#pianochords #animepiano',
                    hooks=["the anime chord loop.\nyou've heard it 1000 times", "the j-pop loop.\nIV V iii vi", "royal road.\nthe most emotional loop"], sub="IV - V - iii - vi"),
    'andalus': dict(ch=[(0, 'min'), (10, 'maj'), (8, 'maj'), (7, 'maj')], bpm=92, tag='#pianochords #andalusiancadence',
                    hooks=["the most dramatic\n4 chords", "the drama loop.\ni VII VI V", "spanish-style chords.\nso dramatic"], sub="i - VII - VI - V"),
    'canon':   dict(ch=[(0, 'maj'), (7, 'maj'), (9, 'min'), (4, 'min'), (5, 'maj'), (0, 'maj'), (5, 'maj'), (7, 'maj')], bpm=100, tag='#canonind #pianochords',
                    hooks=["the pachelbel loop.\nnow in this key", "canon chords\nyou already know", "pachelbel's 8 chords.\nplay them tonight"], sub="the 8-chord loop"),
    'campfire': dict(ch=[(0, 'maj'), (5, 'maj'), (7, 'maj'), (0, 'maj')], bpm=100, tag='#pianochords #folkpiano',
                    hooks=["3 chords.\nevery campfire song", "3 chords.\nevery folk song", "I IV V.\nplay along with anything"], sub="I - IV - V"),
    'jazz251': dict(ch=[(2, 'min7'), (7, 'dom7'), (0, 'maj7'), (9, 'dom7')], bpm=88, tag='#jazzpiano #pianochords',
                    hooks=["ii - V - I.\nthe jazz chord trick", "the jazz loop.\n4 chords, endless tunes", "this is how jazz\nsounds so smooth"], sub="ii7 - V7 - Imaj7 - VI7"),
    'jazz1625': dict(ch=[(0, 'maj7'), (9, 'min7'), (2, 'min7'), (7, 'dom7')], bpm=88, tag='#jazzpiano #christmaspiano',
                     hooks=["every christmas jazz song\nstarts with these chords", "the christmas jazz loop.\nI vi ii V", "cozy christmas jazz\nin 4 chords"], sub="Imaj7 - vi7 - ii7 - V7"),
    'jazzmin': dict(ch=[(2, 'm7b5'), (7, 'dom7'), (0, 'min7'), (8, 'maj7')], bpm=84, tag='#jazzpiano #pianochords',
                    hooks=["the autumn leaves chords.\nminor ii V i", "moody jazz in\n4 chords", "the minor jazz loop"], sub="iim7b5 - V7 - im7 - VImaj7"),
    'dreamy':  dict(ch=[(0, 'maj7'), (4, 'min7'), (5, 'maj7'), (7, 'dom7')], bpm=80, tag='#pianochords #dreamypiano',
                    hooks=["the dreamy chord loop.\nso soft", "chill chords\nfor a rainy day", "lofi piano chords.\njust 4"], sub="Imaj7 - iii7 - IVmaj7 - V7"),
    'rock':    dict(ch=[(0, 'maj'), (10, 'maj'), (5, 'maj'), (0, 'maj')], bpm=104, tag='#pianochords #rockpiano',
                    hooks=["I - bVII - IV.\nthe classic rock chords", "the rock loop.\n3 chords, huge sound", "the sound of every\nstadium singalong"], sub="I - bVII - IV - I"),
}

SWING_PROGS = ('jazz251', 'jazz1625', 'jazzmin', 'blues')

def swing(song, ratio=0.64):
    """Triplet-feel swing (COACH 12-27, viewer comment 'not even swinging it'): offbeat eighths move from 0.50 to `ratio` of the
    beat, the on-beat eighth before it is lengthened to match. Chord-level caps/pedal are unaffected."""
    spb = 60.0 / song['bpm']; lead = song['lead']; sh = (ratio - 0.5) * spb
    for n in song['notes']:
        b = (n['t'] - lead) / spb; f = b - int(b + 1e-6)
        if abs(f - 0.5) < 0.06:
            n['t'] += sh; n['dur'] = max(0.05, n['dur'] - sh)
        elif f < 0.06 and abs(n['dur'] - 0.5 * spb) < 0.1 * spb:
            n['dur'] += sh
    song['swing'] = ratio
    return song

def note_name(pc, flats):
    return (FLAT if flats else SHARP)[pc % 12]

def _place(pcs, prev, lo=57, hi=77):
    """Choose octave placement/inversion of pitch classes nearest to the previous voicing."""
    best = None
    cands = []
    n = len(pcs)
    for inv in range(n):
        order = pcs[inv:] + pcs[:inv]
        for base in range(52, 70):
            notes = []
            cur = base
            for pc in order:
                m = cur + ((pc - cur) % 12)
                notes.append(m); cur = m
            notes.sort()
            if notes[0] < lo - 2 or notes[-1] > hi: continue
            cands.append(notes)
    if prev is None:
        # root position, root near C4..B4
        for c in cands:
            if c[0] % 12 == pcs[0] and 60 <= c[0] <= 71:
                return c
        return cands[0]
    def cost(c):
        a = sorted(prev); b = sorted(c)
        return sum(abs(x - y) for x, y in zip(a, b)) + (4 * abs(len(a) - len(b)))
    return min(cands, key=cost)

def voicings(prog, key):
    tonic = TONIC[key]; flats = key in FLAT_KEYS or (prog == 'rock' and key == 'C')
    out = []; prev = None
    for off, typ in PROGS[prog]['ch']:
        ivs, suf = TYPES[typ]
        root = (tonic + off) % 12
        pcs = [(root + i) % 12 for i in ivs]
        v = _place(pcs, prev); prev = v
        lr = 38 + ((root - 38) % 12)
        out.append(dict(name=note_name(root, flats) + suf, rh=v, lh=[lr, lr + (6 if typ == 'm7b5' else 7)], root=lr))
    return out

def nn(m):
    return f"{SHARP[m % 12]}{m // 12 - 1}"

def chord_loop(prog, key, variant=0, title=None, hook=None, sub=None, extra_tag=None):
    P = PROGS[prog]; V = voicings(prog, key); n = len(V); bpm = P['bpm']
    blocks = lambda c: "+".join(nn(m) for m in c['rh'])
    comp = lambda c: f"{blocks(c)}:1 {blocks(c)}:.5 {blocks(c)}:.5 R:.5 {blocks(c)}:.5 {blocks(c)}:1"
    def arp(c):
        r = c['rh']
        pat = [0, 1, 2, 1, 0, 1, 2, 1] if len(r) == 3 else [0, 1, 2, 3, 2, 1, 2, 1]
        return " ".join(f"{nn(r[i])}:.5" for i in pat)
    p1 = " ".join(f"{blocks(c)}:4" for c in V)
    p2 = " ".join(comp(c) for c in V)
    p3 = " ".join(arp(c) for c in V)
    last = blocks(V[0])
    lh1 = " ".join(f"{nn(c['lh'][0])}+{nn(c['lh'][1])}:4" for c in V)
    lh2 = " ".join(f"{nn(c['lh'][0])}:2 {nn(c['lh'][1])}:2" for c in V)
    if n > 4:
        rh = p1 + " " + p3 + f" {last}:4"; lh = lh1 + " " + lh2 + f" {nn(V[0]['lh'][0])}+{nn(V[0]['lh'][1])}:4"; npass = 2
    else:
        rh = p1 + " " + p2 + " " + p3 + f" {last}:4"; lh = lh1 + " " + lh2 + " " + lh2 + f" {nn(V[0]['lh'][0])}+{nn(V[0]['lh'][1])}:4"; npass = 3
    names = " · ".join(c['name'] for c in V[:4])
    hk = hook or P['hooks'][variant % len(P['hooks'])]
    s = build(title or (names if n <= 4 else "Canon loop in " + key), hk, sub or f"{P['sub']} · key of {key}", [(rh, 'R', 0.55), (lh, 'L', 0.46)], bpm=bpm, tail=2.8)
    spb = 60 / bpm; lead = s['lead']
    s['caps'] = [(lead + (j * 4 * n + i * 4) * spb, lead + (j * 4 * n + (i + 1) * 4) * spb, V[i]['name']) for j in range(npass) for i in range(n)] + [(lead + npass * 4 * n * spb, lead + (npass * 4 * n + 4) * spb, V[0]['name'])]
    s['pedal'] = [(a + 0.03, b - 0.02) for a, b, _ in s['caps']]
    s['chord_names'] = [c['name'] for c in V]
    return swing(s) if prog in SWING_PROGS else s

def blues(key, variant=0):
    tonic = TONIC[key]; flats = key in FLAT_KEYS; bpm = 108
    seq = [0, 0, 0, 0, 5, 5, 0, 0, 7, 5, 0, 7]
    rh = []; lh = []; caps = []
    for i, off in enumerate(seq):
        root = (tonic + off) % 12
        lr = 36 + ((root - 36) % 12)
        # RH stab: 3rd + b7 + root(top) shell, comping rhythm
        r3 = 60 + ((root + 4 - 60) % 12); r7 = 60 + ((root + 10 - 60) % 12)
        if r7 < r3: r7 += 12
        stab = f"{nn(r3)}+{nn(r7)}+{nn(r3 + 7 if (r3 + 7) < 79 else r3 - 5)}"
        rh.append(f"{stab}:1.5 {stab}:.5 R:.5 {stab}:.5 {stab}:1")
        walk = [lr, lr + 4, lr + 7, lr + 9, lr + 10, lr + 9, lr + 7, lr + 4]
        lh.append(" ".join(f"{nn(m)}:.5" for m in walk))
        caps.append(note_name(root, flats) + "7")
    s = build(f"12-Bar Blues in {key}", ["the 12-bar blues.\nevery jam starts here", "12 bars.\nthe blues in " + key, "the blues in 3 chords.\nI7 IV7 V7"][variant % 3],
              f"I7 - IV7 - V7 · key of {key}", [(" ".join(rh), 'R', 0.55), (" ".join(lh), 'L', 0.5)], bpm=bpm, tail=2.8)
    spb = 60 / bpm; lead = s['lead']
    s['caps'] = [(lead + i * 4 * spb, lead + (i + 1) * 4 * spb, c) for i, c in enumerate(caps)]
    s['pedal'] = []
    s['chord_names'] = [caps[0], caps[4], caps[8]]
    return swing(s)

def register(prog, key, variant=0):
    name = f"{prog}_{key.replace('#', 's')}"
    if prog == 'blues':
        library.LIB[name] = lambda k=key, v=variant: blues(k, v)
    else:
        library.LIB[name] = lambda p=prog, k=key, v=variant: chord_loop(p, k, v)
    return name
