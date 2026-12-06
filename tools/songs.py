"""Song data + tiny notation parser. Notation: 'E4:1 G4:.5 R:1 C4+E4+G4:2'. Octave: C4 = middle C = midi 60."""
import re, numpy as np

_PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def midi(tok):
    m = re.fullmatch(r'([A-G])([#b]?)(-?\d)', tok)
    p = _PC[m.group(1)] + (1 if m.group(2) == '#' else -1 if m.group(2) == 'b' else 0)
    return 12 * (int(m.group(3)) + 1) + p


def parse(seq, bpm, t0=0.0, hand='R', vel=0.62, bar=4, accent=0.14, legato=0.0, humanize=0.0, seed=0, beat_off=0.0):
    """Returns (notes, end_beat). legato: seconds of overlap added to the note length."""
    rng = np.random.default_rng(seed)
    spb = 60.0 / bpm
    beat = beat_off
    out = []
    for tok in seq.split():
        name, _, d = tok.partition(':')
        dur = float(d) if d else 1.0
        if name != 'R':
            pos = beat % bar
            v = vel + (accent if pos == 0 else accent * 0.5 if pos == 2 else 0) + rng.uniform(-0.04, 0.04)
            for nm in name.split('+'):
                out.append(dict(t=t0 + beat * spb + (rng.normal(0, humanize) if humanize else 0), dur=max(0.12, dur * spb * 0.97 + legato),
                                m=midi(nm), v=float(np.clip(v, 0.2, 0.95)), hand=hand))
        beat += dur
    return out, beat


def build(title, hook, sub, tracks, bpm, lead=0.18, tail=2.4, caps=None, pedal=None, extra_dur=0.0, humanize=0.006, seed=1):
    """tracks: list of (seq, hand, vel, opts). Times shifted by lead so sound starts at ~0.18s."""
    notes = []
    end_beat = 0
    for tr in tracks:
        seq, hand, vel = tr[0], tr[1], tr[2]
        opts = tr[3] if len(tr) > 3 else {}
        ns, eb = parse(seq, bpm, t0=lead, hand=hand, vel=vel, humanize=humanize, seed=seed + len(notes), **opts)
        notes += ns; end_beat = max(end_beat, eb)
    last = max(n['t'] + n['dur'] for n in notes)
    dur = last + tail + extra_dur
    song = dict(title=title, hook=hook, sub=sub, notes=notes, duration=round(dur, 2), caps=caps or [], pedal=pedal or [], bpm=bpm, lead=lead)
    return song
