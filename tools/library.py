"""Song library for Keys by Ella. Only tunes / progressions in the public domain or generic harmony.
Each entry: name -> function returning a song dict (see songs.build). Edit the strings to fix or add notes."""
from songs import build, parse

def _caps_from(bars, bpm, lead, beats_per_bar, labels, start_bar=0):
    spb = 60.0 / bpm
    out = []
    for i, tx in enumerate(labels):
        a = lead + (start_bar + i) * beats_per_bar * spb
        out.append((a, a + beats_per_bar * spb, tx))
    return out

def _pedal(bpm, lead, beats_per_bar, nbars, start_bar=0, every=1):
    spb = 60.0 / bpm
    return [(lead + (start_bar + i) * beats_per_bar * spb + 0.03, lead + (start_bar + i + every) * beats_per_bar * spb - 0.02) for i in range(0, nbars, every)]

LIB = {}
def song(fn):
    LIB[fn.__name__] = fn
    return fn

@song
def joy_scale():
    bpm = 92
    asc = "C4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 C5:2"
    carol = "C5:1 B4:.75 A4:.25 G4:1.5 F4:.5 E4:1 D4:1 C4:2"
    rh = asc + " R:1 " + carol + " R:1 " + carol
    lh = "R:19 C3+G3+E3:3 G2+D3+F3:1 C3+G3+E3:4"
    s = build("Joy to the World", "joy to the world\nis just a scale", "christmas piano · right hand",
              [(rh, 'R', 0.60), (lh, 'L', 0.50)], bpm=bpm, tail=2.6)
    spb = 60 / bpm; lead = s['lead']
    s['caps'] = [(lead, lead + 9 * spb, "the scale"), (lead + 10 * spb, lead + 18 * spb, "the carol"), (lead + 19 * spb, lead + 27 * spb, "add the left hand")]
    s['pedal'] = [(lead + 19 * spb + 0.03, lead + 29 * spb)]
    return s

@song
def jingle_jazz():
    bpm = 104
    mel = ("E4:1 E4:1 E4:2 E4:1 E4:1 E4:2 E4:1 G4:1 C4:1.5 D4:.5 E4:4 "
           "F4:1 F4:1 F4:1.5 F4:.5 F4:1 E4:1 E4:1 E4:.5 E4:.5 E4:1 D4:1 D4:1 E4:1 D4:2 G4:2 "
           "E5:1 D5:1 B4:1 G4:1 E4:4")
    lh = ("C3+G3+B3:8 D3+A3+C4:2 G2+F3+B3:2 C3+G3+B3:4 F2+C3+E3+A3:4 E3+B3+D4:2 A2+G3+C#4:2 D3+A3+C4:4 G2+F3+B3:4 "
          "D3+A3+C4:4 G2+F3+B3:4 C3+G3+B3:4")
    s = build("Jingle Bells", "jingle bells\nbut make it jazz", "christmas · jazz chords",
              [(mel, 'R', 0.62, dict(legato=0.03)), (lh, 'L', 0.46)], bpm=bpm, tail=2.8)
    spb = 60 / bpm; lead = s['lead']
    chords = [(0, 8, "Cmaj7"), (8, 10, "Dm7"), (10, 12, "G7"), (12, 16, "Cmaj7"), (16, 20, "Fmaj7"), (20, 22, "Em7"), (22, 24, "A7"),
              (24, 28, "Dm7"), (28, 32, "G7"), (32, 34, "Dm7"), (34, 36, "G7"), (36, 42, "Cmaj7")]
    s['caps'] = [(lead + a * spb, lead + b * spb, c) for a, b, c in chords]
    s['pedal'] = [(lead + a * spb + 0.03, lead + b * spb - 0.03) for a, b, c in chords]
    return s

@song
def canon_left_hand():
    bpm = 84
    ch = [("D", "D4+F#4+A4"), ("A", "C#4+E4+A4"), ("Bm", "D4+F#4+B4"), ("F#m", "C#4+F#4+A4"),
          ("G", "D4+G4+B4"), ("D", "D4+F#4+A4"), ("G", "D4+G4+B4"), ("A", "C#4+E4+A4")]
    names = [c[0] for c in ch]
    p1 = " ".join(f"{c[1]}:2" for c in ch)             # pass 1: blocks, 2 beats each
    arp = lambda t: " ".join(f"{n}:.5" for n in [t[0], t[1], t[2], t[1], t[0], t[1], t[2], t[1]])
    p2 = " ".join(arp(c[1].split('+')) for c in ch)     # pass 2: arpeggios, 4 beats each
    lhv = ["D3:2 A3:2", "A2:2 E3:2", "B2:2 F#3:2", "F#2:2 C#3:2", "G2:2 D3:2", "D3:2 A3:2", "G2:2 D3:2", "A2:2 E3:2"]
    rh = p1 + " " + p2
    lh = "R:16 " + " ".join(lhv)
    s = build("Canon in D", "canon in d.\nnow add the left hand", "pop chords · the 8-chord loop",
              [(rh, 'R', 0.56), (lh, 'L', 0.5)], bpm=bpm, tail=2.6)
    spb = 60 / bpm; lead = s['lead']
    caps = [(lead + i * 2 * spb, lead + (i + 1) * 2 * spb, n) for i, n in enumerate(names)]
    caps += [(lead + 16 * spb + i * 4 * spb, lead + 16 * spb + (i + 1) * 4 * spb, n) for i, n in enumerate(names)]
    s['caps'] = caps
    s['pedal'] = [(lead + 16 * spb + i * 4 * spb + 0.03, lead + 16 * spb + (i + 1) * 4 * spb - 0.02) for i in range(8)]
    return s

@song
def deck_halls():
    bpm = 112
    a = "G4:1.5 F4:.5 E4:1 D4:1 C4:1 D4:1 E4:1 C4:1 D4:.5 E4:.5 F4:.5 D4:.5 E4:1.5 C4:.5 D4:1 B3:1 C4:2"
    rh = a + " R:0 " + a
    lhA = "C3+G3+E3:4 C3+G3+E3:4 G2+D3+F3:2 C3+G3+E3:2 G2+D3+F3:2 C3+G3+E3:2"
    lh = "R:16 " + lhA
    s = build("Deck the Halls", "deck the halls\nin 4 bars", "christmas piano · right hand", [(rh, 'R', 0.62), (lh, 'L', 0.5)], bpm=bpm, tail=2.6)
    spb = 60 / bpm; lead = s['lead']
    s['caps'] = [(lead, lead + 16 * spb, "right hand"), (lead + 16 * spb, lead + 32 * spb, "now both hands")]
    s['pedal'] = [(lead + (16 + i * 4) * spb + 0.03, lead + (20 + i * 4) * spb - 0.02) for i in range(4)]
    return s

@song
def silent_night():
    bpm = 100
    m = ("G4:1.5 A4:.5 G4:1 E4:3 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 B4:3 C5:2 C5:1 G4:3 "
         "A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 "
         "D5:2 D5:1 F5:1.5 D5:.5 B4:1 C5:3 E5:3 C5:1 G4:1 E4:1 G4:1.5 F4:.5 D4:1 C4:3")
    C = "C3:1 E3+G3:2 "
    F = "F2:1 A2+C3:2 "
    G = "G2:1 D3+F3:2 "
    bars = [C, C, C, C, G, G, C, C, F, F, C, C, F, F, C, C, G, G, C, C, C, G, C]
    lh = "".join(bars)
    s = build("Silent Night", "silent night.\nplay it tonight", "christmas piano · full melody",
              [(m, 'R', 0.58), (lh, 'L', 0.44)], bpm=bpm, tail=2.8)
    spb = 60 / bpm; lead = s['lead']
    s['pedal'] = [(lead + i * 3 * spb + 0.03, lead + (i + 1) * 3 * spb - 0.03) for i in range(23)]
    return s

@song
def rising_sun():
    bpm = 108
    pats = {"Am": "A2 E3 A3 C4 A3 E3", "C": "C3 G3 C4 E4 C4 G3", "D": "D3 A3 D4 F#4 D4 A3", "F": "F2 C3 F3 A3 F3 C3", "E": "E2 B2 E3 G#3 E3 B2"}
    prog = ["Am", "C", "D", "F", "Am", "C", "E", "E"]
    seq = lambda: " ".join(f"{n}:.5" for c in prog for n in pats[c].split())
    rh = seq() + " " + seq() + " Am"
    s = build("House of the Rising Sun", "the animals' hit.\nyou already know it", "chord pattern · a minor",
              [(seq() + " " + seq() + " A2+E3+A3+C4:4", 'R', 0.56)], bpm=bpm, tail=2.8)
    spb = 60 / bpm; lead = s['lead']
    s['caps'] = [(lead + i * 3 * spb, lead + (i + 1) * 3 * spb, prog[i % 8]) for i in range(16)]
    s['pedal'] = [(lead + i * 3 * spb + 0.03, lead + (i + 1) * 3 * spb - 0.02) for i in range(16)]
    return s

@song
def campfire():
    bpm = 100
    ch = [("C", "C4+E4+G4", "C3+G3"), ("F", "C4+F4+A4", "F2+C3"), ("G", "B3+D4+G4", "G2+D3"), ("C", "C4+E4+G4", "C3+G3")]
    p1 = " ".join(f"{c[1]}:4" for c in ch)
    comp = lambda c: f"{c}:1 {c}:.5 {c}:.5 R:.5 {c}:.5 {c}:1"
    p2 = " ".join(comp(c[1]) for c in ch)
    arp = lambda c: " ".join(f"{n}:.5" for n in [c[0], c[1], c[2], c[1], c[0], c[1], c[2], c[1]])
    p3 = " ".join(arp(c[1].split('+')) for c in ch)
    rh = p1 + " " + p2 + " " + p3 + " C4+E4+G4+C5:4"
    lh = " ".join(f"{c[2]}:4" for c in ch) + " " + " ".join(f"{c[2].split('+')[0]}:2 {c[2].split('+')[1]}:2" for c in ch) + " " + " ".join(f"{c[2].split('+')[0]}:2 {c[2].split('+')[1]}:2" for c in ch) + " C3+G3:4"
    s = build("3 Chords", "3 chords.\nevery campfire song", "c · f · g", [(rh, 'R', 0.55), (lh, 'L', 0.46)], bpm=bpm, tail=2.6)
    spb = 60 / bpm; lead = s['lead']
    names = ["C", "F", "G", "C"]
    s['caps'] = [(lead + (j * 16 + i * 4) * spb, lead + (j * 16 + (i + 1) * 4) * spb, names[i]) for j in range(3) for i in range(4)] + [(lead + 48 * spb, lead + 52 * spb, "C")]
    s['pedal'] = [(a + 0.03, b - 0.02) for a, b, _ in s['caps']]
    return s

@song
def sad_pop():
    bpm = 80
    ch = [("Am", "C4+E4+A4", "A2", "E3", "A3"), ("F", "C4+F4+A4", "F2", "C3", "F3"), ("C", "C4+E4+G4", "C3", "G3", "C4"), ("G", "B3+D4+G4", "G2", "D3", "G3")]
    p1 = " ".join(f"{c[1]}:4" for c in ch)
    lhp = lambda c: " ".join(f"{n}:.5" for n in [c[2], c[3], c[4], c[3], c[2], c[3], c[4], c[3]])
    rh = p1 + " " + p1 + " " + " ".join(f"{c[1]}:2 {c[1]}:2" for c in ch)
    lh = "R:16 " + " ".join(lhp(c) for c in ch) + " " + " ".join(lhp(c) for c in ch)
    s = build("The Saddest 4 Chords", "the saddest 4 chords\nin pop", "a minor · the vi-IV-I-V loop", [(rh, 'R', 0.54), (lh, 'L', 0.46)], bpm=bpm, tail=2.8)
    spb = 60 / bpm; lead = s['lead']
    nm = ["Am", "F", "C", "G"]
    s['caps'] = [(lead + (j * 16 + i * 4) * spb, lead + (j * 16 + (i + 1) * 4) * spb, nm[i]) for j in range(3) for i in range(4)]
    s['pedal'] = [(a + 0.03, b - 0.02) for a, b, _ in s['caps']]
    return s

@song
def fur_elise_rh():
    bpm = 60
    a = ("E5:.25 D#5:.25 E5:.25 D#5:.25 E5:.25 B4:.25 D5:.25 C5:.25 A4:.5 R:.25 C4:.25 E4:.25 A4:.25 B4:.5 R:.25 E4:.25 G#4:.25 B4:.25 "
         "C5:.5 R:.25 E4:.25 E5:.25 D#5:.25 E5:.25 D#5:.25 E5:.25 B4:.25 D5:.25 C5:.25 A4:.5 R:.25 C4:.25 E4:.25 A4:.25 B4:.5 R:.25 E4:.25 C5:.25 B4:.25 A4:1.5")
    s = build("Für Elise", "für elise.\nright hand first", "classical · the famous 20 seconds", [(a + " R:.5 " + a, 'R', 0.58)], bpm=bpm, tail=3.0)
    spb = 60 / bpm; lead = s['lead']
    s['caps'] = [(lead, lead + 12.5 * spb, "slow"), (lead + 13 * spb, lead + 25.5 * spb, "again")]
    s['pedal'] = []
    return s


def _chord_loop(title, hook, sub, ch, bpm, tail=2.8):
    """ch: list of (name, rh_triad 'A+B+C', lh_root, lh_fifth). 3 passes: blocks, rhythm comp, arpeggios + final chord."""
    p1 = " ".join(f"{c[1]}:4" for c in ch)
    comp = lambda c: f"{c}:1 {c}:.5 {c}:.5 R:.5 {c}:.5 {c}:1"
    p2 = " ".join(comp(c[1]) for c in ch)
    arp = lambda c: " ".join(f"{n}:.5" for n in [c[0], c[1], c[2], c[1], c[0], c[1], c[2], c[1]])
    p3 = " ".join(arp(c[1].split('+')) for c in ch)
    last = ch[0][1]
    n = len(ch)
    lh1 = " ".join(f"{c[2]}+{c[3]}:4" for c in ch)
    lh2 = " ".join(f"{c[2]}:2 {c[3]}:2" for c in ch)
    if n > 4:   # 8-chord loops: blocks + arpeggios only (keeps the reel under ~45 s)
        rh = p1 + " " + p3 + f" {last}:4"
        lh = lh1 + " " + lh2 + f" {ch[0][2]}+{ch[0][3]}:4"
        npass = 2
    else:
        rh = p1 + " " + p2 + " " + p3 + f" {last}:4"
        lh = lh1 + " " + lh2 + " " + lh2 + f" {ch[0][2]}+{ch[0][3]}:4"
        npass = 3
    s = build(title, hook, sub, [(rh, 'R', 0.55), (lh, 'L', 0.46)], bpm=bpm, tail=tail)
    spb = 60 / bpm; lead = s['lead']
    s['caps'] = [(lead + (j * 4 * n + i * 4) * spb, lead + (j * 4 * n + (i + 1) * 4) * spb, ch[i][0]) for j in range(npass) for i in range(n)] + [(lead + npass * 4 * n * spb, lead + (npass * 4 * n + 4) * spb, ch[0][0])]
    s['pedal'] = [(a + 0.03, b - 0.02) for a, b, _ in s['caps']]
    return s

@song
def andalusian():
    return _chord_loop("Am \u00b7 G \u00b7 F \u00b7 E", "am g f e.\nthe most dramatic 4 chords", "a minor \u00b7 spanish drama",
                       [("Am", "C4+E4+A4", "A2", "E3"), ("G", "B3+D4+G4", "G2", "D3"), ("F", "A3+C4+F4", "F2", "C3"), ("E", "G#3+B3+E4", "E2", "B2")], 92)

@song
def royal_road():
    return _chord_loop("F \u00b7 G \u00b7 Em \u00b7 Am", "the anime chord loop.\nyou've heard it 1000 times", "royal road progression",
                       [("F", "C4+F4+A4", "F2", "C3"), ("G", "B3+D4+G4", "G2", "D3"), ("Em", "B3+E4+G4", "E2", "B2"), ("Am", "C4+E4+A4", "A2", "E3")], 96)

@song
def canon_in_c():
    ch = [("C", "C4+E4+G4", "C3", "G3"), ("G", "B3+D4+G4", "G2", "D3"), ("Am", "C4+E4+A4", "A2", "E3"), ("Em", "B3+E4+G4", "E2", "B2"),
          ("F", "C4+F4+A4", "F2", "C3"), ("C", "C4+E4+G4", "C3", "G3"), ("F", "C4+F4+A4", "F2", "C3"), ("G", "B3+D4+G4", "G2", "D3")]
    return _chord_loop("Canon in C", "the pachelbel loop.\nwhite keys only", "8 chords \u00b7 key of c", ch, 100)

@song
def jingle_both():
    bpm = 116
    ch1 = ("E4:1 E4:1 E4:2 E4:1 E4:1 E4:2 E4:1 G4:1 C4:1.5 D4:.5 E4:4 "
           "F4:1 F4:1 F4:1.5 F4:.5 F4:1 E4:1 E4:1 E4:.5 E4:.5 ")
    end1 = "E4:1 D4:1 D4:1 E4:1 D4:2 G4:2"
    end2 = "E4:1 D4:1 D4:1 E4:1 G4:1 G4:1 F4:1 D4:1 C4:4"
    rh = ch1 + end1 + " " + ch1 + end2
    lh = ("R:32 C3+G3+E3:4 C3+G3+E3:4 C3+G3+E3:4 C3+G3+E3:4 F2+C3+A3:4 F2+C3+A3:2 C3+G3+E3:2 G2+D3+F3:4 G2+D3+F3:2 G2+D3+F3:2 "
          "C3+G3+E3:4 C3+G3+E3:4 C3+G3+E3:4 C3+G3+E3:4 F2+C3+A3:4 F2+C3+A3:2 C3+G3+E3:2 G2+D3+F3:4 G2+D3+F3:2 C3+G3+E3:6")
    s = build("Jingle Bells", "jingle bells.\nplay it tonight", "christmas piano \u00b7 now with both hands",
              [(rh, 'R', 0.62, dict(legato=0.03)), (lh, 'L', 0.46)], bpm=bpm, tail=2.8)
    spb = 60 / bpm; lead = s['lead']
    s['caps'] = [(lead, lead + 32 * spb, "right hand"), (lead + 32 * spb, lead + 64 * spb, "add the left hand")]
    s['pedal'] = [(lead + (32 + i * 4) * spb + 0.03, lead + (36 + i * 4) * spb - 0.03) for i in range(8)]
    return s


@song
def bach_prelude():
    bpm = 74
    def bar(a, b, c, d, e):  # Bach WTC I prelude pattern: a b c d e | c d e (x2 per bar), 16ths
        grp = [a, b, c, d, e, c, d, e]
        return " ".join(f"{n}:.25" for n in grp * 2)
    bars = [bar("C4", "E4", "G4", "C5", "E5"), bar("C4", "D4", "A4", "D5", "F5"), bar("B3", "D4", "G4", "D5", "F5"), bar("C4", "E4", "G4", "C5", "E5")]
    rh = " ".join(bars) + " " + " ".join(bars) + " C4+E4+G4+C5+E5:4"
    bass = ["C3", "C3", "B2", "C3"]
    lh = " ".join(f"{b}:4" for b in bass) + " " + " ".join(f"{b}:4" for b in bass) + " C2+C3:4"
    s = build("Prelude in C", "bach wrote this in 1722.\nplay the first 4 bars", "bach \u00b7 well-tempered clavier", [(rh, 'R', 0.50), (lh, 'L', 0.46)], bpm=bpm, tail=3.0)
    s['theme'] = 'plain'
    spb = 60 / bpm; lead = s['lead']
    names = ["C", "Dm7/C", "G7/B", "C"]
    s['caps'] = [(lead + i * 4 * spb, lead + (i + 1) * 4 * spb, names[i % 4]) for i in range(8)] + [(lead + 32 * spb, lead + 36 * spb, "C")]
    s['pedal'] = [(a + 0.03, b - 0.02) for a, b, _ in s['caps']]
    return s
