"""Short public-domain tunes I am certain of (written as notation text). Registered into library.LIB."""
import library
from library import song
from songs import build

C_ = "C3+E3+G3"; F_ = "F2+A2+C3"; G_ = "G2+B2+D3"


def tune(title, hook, sub, mel, lh, beats, bpm, reps=2, lh_start=None, B=4, vel=0.6, tail=2.8):
    """mel: one pass (beats long). lh: left hand string starting at lh_start (default: second pass)."""
    lh_start = beats if lh_start is None else lh_start
    rh = " ".join([mel] * reps)
    left = f"R:{lh_start} " + lh if lh_start else lh
    s = build(title, hook, sub, [(rh, 'R', vel), (left, 'L', 0.46)], bpm=bpm, tail=tail)
    spb = 60 / bpm; lead = s['lead']; total = reps * beats
    s['caps'] = [(lead, lead + lh_start * spb, "right hand"), (lead + lh_start * spb, lead + total * spb, "now both hands")]
    s['pedal'] = [(lead + i * B * spb + 0.03, lead + (i + 1) * B * spb - 0.03) for i in range(int(total // B))]
    return s


def bars(*names, n=4):
    return " ".join(f"{c}:{n}" for c in names)


@song
def ode_c():
    mel = ("E4 E4 F4 G4 G4 F4 E4 D4 C4 C4 D4 E4 E4:1.5 D4:.5 D4:2 "
           "E4 E4 F4 G4 G4 F4 E4 D4 C4 C4 D4 E4 D4:1.5 C4:.5 C4:2 "
           "D4 D4 E4 C4 D4 E4:.5 F4:.5 E4 C4 D4 E4:.5 F4:.5 E4 D4 C4 D4 G3:2 "
           "E4 E4 F4 G4 G4 F4 E4 D4 C4 C4 D4 E4 D4:1.5 C4:.5 C4:2")
    lh = bars(C_, C_, G_, G_, C_, G_, C_) + f" G2+B2+D3:2 {C_}:2"
    return tune("Ode to Joy", "ode to joy.\nright hand, then both", "beethoven · c major", mel, lh, 64, 112, reps=1, lh_start=32)


@song
def twinkle():
    mel = ("C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2 G4 G4 F4 F4 E4 E4 D4:2 G4 G4 F4 F4 E4 E4 D4:2 "
           "C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2")
    L1 = f"{C_}:4 {F_}:2 {C_}:2"; L2 = f"{F_}:2 {C_}:2 {G_}:2 {C_}:2"; L3 = f"{C_}:4 {C_}:2 {G_}:2"
    return tune("Twinkle Twinkle", "twinkle twinkle,\nnow with a left hand", "3 chords · c f g", mel, " ".join([L3, L1, L2]), 48, 112, reps=1, lh_start=24)


@song
def mary_lamb():
    mel = "E4 D4 C4 D4 E4 E4 E4:2 D4 D4 D4:2 E4 G4 G4:2 E4 D4 C4 D4 E4 E4 E4 E4 D4 D4 E4 D4 C4:4"
    return tune("Mary Had a Little Lamb", "mary had a little lamb,\nnow with a left hand", "right hand then both", mel, bars(C_, C_, G_, C_, C_, C_, G_, C_), 32, 108)


@song
def london_bridge():
    mel = "G4:1.5 A4:.5 G4 F4 E4 F4 G4:2 D4 E4 F4:2 E4 F4 G4:2 G4:1.5 A4:.5 G4 F4 E4 F4 G4:2 D4:2 G4 E4 C4:4"
    return tune("London Bridge", "london bridge\nright hand, then both", "easy first tune", mel, bars(C_, C_, G_, C_, C_, C_, G_, C_), 32, 104)


@song
def birthday():
    mel = ("G4:.75 G4:.25 A4 G4 C5 B4:2 G4:.75 G4:.25 A4 G4 D5 C5:2 "
           "G4:.75 G4:.25 G5 E5 C5 B4 A4 F5:.75 F5:.25 E5 C5 D5 C5:2")
    lh = f"{C_}:3 {G_}:3 {G_}:3 {C_}:3 {C_}:3 {G_}:3 {F_}:3 G2+B2+D3:1 {C_}:2"
    return tune("Happy Birthday", "happy birthday.\nplay it for someone tonight", "right hand then both", mel, lh, 24, 96, B=3)


@song
def frere_jacques():
    mel = ("C4 D4 E4 C4 C4 D4 E4 C4 E4 F4 G4:2 E4 F4 G4:2 "
           "G4:.5 A4:.5 G4:.5 F4:.5 E4 C4 G4:.5 A4:.5 G4:.5 F4:.5 E4 C4 C4 G3 C4:2 C4 G3 C4:2")
    return tune("Frere Jacques", "frère jacques\nwith a left hand drone", "right hand then both", mel, " ".join(["C3+G3:4"] * 8), 32, 108)


@song
def beethoven5():
    a = "R:.1 G4:.5 G4:.5 G4:.5 Eb4:4 R:.5 F4:.5 F4:.5 F4:.5 D4:4"
    b = "R:.5 G3+G4:.5 G3+G4:.5 G3+G4:.5 Eb3+Eb4:4 R:.5 F3+F4:.5 F3+F4:.5 F3+F4:.5 D3+D4:4"
    s = build("Beethoven's 5th", "the 4 most famous notes\nin classical music", "beethoven · c minor",
              [(a + " " + b + " " + b, 'R', 0.7), ("R:23.6 C2+G2+C3:6 G1+D2+G2:6", 'L', 0.55)], bpm=84, tail=3.0)
    spb = 60 / 84; lead = s['lead']
    s['caps'] = [(lead, lead + 11.6 * spb, "the 4 notes"), (lead + 11.6 * spb, lead + 35.6 * spb, "doubled in octaves")]
    s['pedal'] = [(lead + 11.6 * spb, lead + 35.6 * spb)]
    return s


@song
def toccata():
    m = "A3+A4:.25 G3+G4:.25 A3+A4:3.5 R:1 G3+G4:.5 F3+F4:.5 E3+E4:.5 D3+D4:.5 C#3+C#4:1 D3+D4:4"
    s = build("Toccata in D minor", "the scariest 6 notes\nin classical music", "bach · toccata and fugue",
              [(m + " " + m, 'R', 0.7), ("R:12 D1+D2:12", 'L', 0.6)], bpm=72, tail=3.2)
    spb = 60 / 72; lead = s['lead']
    s['caps'] = [(lead, lead + 12 * spb, "right hand"), (lead + 12 * spb, lead + 24 * spb, "add the low D")]
    s['pedal'] = [(lead + 12 * spb, lead + 24 * spb)]
    return s


# transposed carols (new key = genuinely new sound)
import variants
for k, (base, semis, title, hook, sub, fl) in {
    'jingle_g': ('jingle_both', 7, "Jingle Bells in G", "jingle bells,\nnow in the key of g", "both hands · g major", False),
    'jingle_f': ('jingle_both', 5, "Jingle Bells in F", "jingle bells,\nnow in the key of f", "both hands · f major", True),
    'silent_g': ('silent_night', 7, "Silent Night in G", "silent night in g.\nplay it by the tree", "christmas piano · g major", False),
    'silent_f': ('silent_night', 5, "Silent Night in F", "silent night in f.\nplay it tonight", "christmas piano · f major", True),
    'deck_g': ('deck_halls', 7, "Deck the Halls in G", "deck the halls,\nnew key: g", "christmas piano · g major", False),
    'joy_g': ('joy_scale', 7, "Joy to the World in G", "joy to the world\nis just a scale (in g)", "christmas piano · g major", False),
    'ode_g': ('ode_c', 7, "Ode to Joy in G", "ode to joy in g.\nright hand, then both", "beethoven · g major", False),
    'twinkle_f': ('twinkle', 5, "Twinkle Twinkle in F", "twinkle twinkle\nin a new key: f", "3 chords · f bb c", True),
}.items():
    library.LIB[k] = variants.make_variant(base, semis, title, hook, sub, fl)
