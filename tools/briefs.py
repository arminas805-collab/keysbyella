"""Short (19-30 s) reels from Analyst briefs. Registers songs into library.LIB; ENTRIES = queue rows.
`python3 tools/briefs.py` renders missing files, `... schedule` appends their schedule.csv rows."""
import os, sys, csv, subprocess, time
import library
from library import song
from songs import build, parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = ["real pianist behind this page. dm me for lessons.", 'i teach 1-on-1 live. dm "lessons"',
     "piano performance degree, 5 yrs teaching. real lessons, dm me."]


def make(title, hook, sub, sections, bar, lead=0.05, tail=1.8, pedal=True):
    """sections: list of (caption, right_hand or '', left_hand or '', bpm). Sections play back to back."""
    notes, caps, ped, t = [], [], [], lead
    for i, (cap, rh, lh, bpm) in enumerate(sections):
        spb = 60.0 / bpm; end = 0
        for seq, hand, vel in ((rh, 'R', 0.60), (lh, 'L', 0.46)):
            if seq:
                ns, eb = parse(seq, bpm, t0=t, hand=hand, vel=vel, bar=bar, humanize=0.005, seed=i * 2 + (hand == 'L'))
                notes += ns; end = max(end, eb)
        caps.append((t, t + end * spb, cap))
        if pedal:
            ped += [(t + k * bar * spb + 0.03, t + min(end, (k + 1) * bar) * spb - 0.03) for k in range(int(-(-end // bar)))]
        t += end * spb
    for n in notes:
        n['t'] = max(0.0, n['t'])
    dur = max(n['t'] + n['dur'] for n in notes) + tail
    return dict(title=title, hook=hook, sub=sub, notes=notes, duration=round(dur, 2), caps=caps, pedal=ped,
                bpm=sections[0][3], lead=lead, static_hook=True)


def steps(title, hook, sub, rh, lh, bpm, bar, order='RL'):
    s = {'R': ("right hand", rh, '', bpm), 'L': ("left hand", '', lh, bpm)}
    a, b = s[order[0]], s[order[1]]
    return make(title, hook, sub, [("1. " + a[0],) + a[1:], ("2. " + b[0],) + b[1:], ("3. together", rh, lh, bpm)], bar)


@song
def auld_3steps():
    rh = "G3:1 C4:1.5 C4:.5 C4:1 E4:1 D4:1.5 C4:.5 D4:1 E4:1 C4:1.5 C4:.5 E4:1 G4:1 A4:3"
    lh = "R:1 C3+G3:4 G2+D3:4 C3+G3:4 F2+C3:3"
    return steps("Auld Lang Syne", "play this at midnight\non new year's", "3 steps · scottish traditional", rh, lh, 108, 4)


@song
def gymnopedie_3steps():
    lh2 = "G2:1 B2+D3+F#3:2 D2:1 A2+C#3+F#3:2"
    rh = "R:1 F#4:1 A4:1 G4:1 F#4:1 C#4:1 B3:1 C#4:1 D4:1 A3:3"
    return make("Gymnopedie No.1", "the snowy day song,\nin 3 steps", "3 steps · erik satie",
                [("1. left hand", '', lh2, 84), ("2. right hand", rh, '', 84), ("3. together", rh, lh2 + " " + lh2, 84)], 3)


@song
def mountain_king():
    rh = ("A3:.5 B3:.5 C4:.5 D4:.5 E4:.5 C4:.5 E4:1 D#4:.5 B3:.5 D#4:1 D4:.5 A#3:.5 D4:1 "
          "A3:.5 B3:.5 C4:.5 D4:.5 E4:.5 C4:.5 E4:.5 A4:.5 G4:.5 E4:.5 C4:.5 E4:.5 G4:2")
    lh = "A2 E3 A2 E3 B2:2 A#2:2 A2 E3 A2 E3 C3 G3 C3:2"
    return make("Mountain King", "sounds like a boss fight.\nplay it", "grieg · a minor",
                [("slow", rh, lh, 92), ("faster", rh, lh, 132), ("full speed", rh, lh + " ", 168)], 4, pedal=False)


@song
def two_carols():
    jingle = "E4 E4 E4:2 E4 E4 E4:2 E4 G4 C4:1.5 D4:.5 E4:4"
    jl = "C3+G3:4 C3+G3:4 C3+G3:4 C3+G3:4"
    joy = "C5:1 B4:.75 A4:.25 G4:1.5 F4:.5 E4:1 D4:1 C4:3"
    yl = "C3+G3:4 G2+D3:2 C3+G3:3"
    return make("2 Christmas Songs", "1 left hand.\n2 christmas songs", "learn it once · c major",
                [("the left hand", '', "C3+G3:2 G2+D3:2 C3+G3:2", 104), ("song 1: jingle bells", jingle, jl, 112),
                 ("song 2: joy to the world", joy, yl, 92)], 4)


@song
def three_kings():
    rh = "B4:2 A4:1 G4:2 E4:1 F#4:1 G4:1 F#4:1 E4:3"
    lh = "E3+B3:3 E3+B3:3 B2+F#3:3 E2+B2:3"
    return make("We Three Kings", "the spookiest christmas\ncarol in 4 bars", "right hand, then both · e minor",
                [("right hand", rh, '', 108), ("add the left hand", rh, lh, 108), ("once more, slower", rh, lh, 96)], 3)


@song
def minuet_3steps():
    rh = "D4:1 G3:.5 A3:.5 B3:.5 C4:.5 D4:1 G3:1 G3:1 E4:1 C4:.5 D4:.5 E4:.5 F#4:.5 G4:1 G3:1 G3:1"
    lh = "G2:3 B2:3 C3:3 B2:3"
    return steps("Minuet in G", "that music box tune\nin 3 steps", "3 steps · petzold", rh, lh, 112, 3)


@song
def carol_bells():
    m = "Bb4:1 A4:.5 Bb4:.5 G4:1 "
    lh = "G2+D3:6 Eb2+Eb3:6"
    return make("Carol of the Bells", "carol of the bells\nis just 4 notes", "slow, then full speed · g minor",
                [("right hand, slow", (m * 4).strip(), '', 100), ("add the left hand", (m * 4).strip(), lh, 124),
                 ("full speed", (m * 6).strip(), lh + " G2+D3:6", 168)], 3, pedal=False)


@song
def four_2027():
    rh = "C4+E4+G4:4 B3+D4+G4:4 C4+E4+A4:4 C4+F4+A4:4"
    bass = "C3:4 G2:4 A2:4 F2:4"
    return make("4 Chords for 2027", "new year, new skill.\n4 chords", "c · g · am · f",
                [("C   G   Am   F", rh, '', 96), ("now add the bass", rh, bass, 96)], 4)


@song
def entertainer_3steps():
    rh = ("D4:.5 D#4:.5 E4:.5 C5:1 E4:.5 C5:1 E4:.5 C5:3 "
          "C5:.5 D5:.5 D#5:.5 E5:.5 C5:.5 D5:.5 E5:1 B4:.5 D5:1 C5:3")
    lh = "R:1 C3+G3:2 C3+G3:2 F2+C3:2 C3+G3:2 C3+G3:2 G2+D3:2 C3+G3:3"
    return steps("The Entertainer", "the old movie piano song,\nin 3 steps", "3 steps · scott joplin", rh, lh, 112, 4)


@song
def morning_mood():
    p = "G4:.5 E4:.5 D4:.5 C4:.5 D4:.5 E4:.5 "
    rh = (p * 3 + "G4:.5 E4:.5 D4:.5 C4:2").strip()
    lh = "C3+G3:3 C3+G3:3 C3+G3:3 C3+G3:3.5"
    return make("Morning Mood", "this sounds like\na sunrise", "grieg · c major",
                [("right hand", rh, '', 80), ("now both hands", rh, lh, 76)], 3)


def plain(s):
    s['theme'] = 'plain'
    return s


@song
def elise_next():
    # unit = one 16th note, 6 per bar
    rh = ("A4:2 R:1 C4:1 E4:1 A4:1 B4:2 R:1 E4:1 G#4:1 B4:1 C5:2 R:1 E4:1 E5:1 D#5:1 "
          "E5:1 D#5:1 E5:1 B4:1 D5:1 C5:1 A4:4")
    lh = "A2:1 E3:1 A3:1 R:3 E2:1 E3:1 G#3:1 R:3 A2:1 E3:1 A3:1 R:3 R:6 A2:1 E3:1 A3:1 R:1"
    return plain(steps("Fur Elise, part 2", "you know the start.\nplay the next bit", "3 steps \u00b7 beethoven", rh, lh, 224, 6))


@song
def movie_chords():
    blocks = "A3+C4+E4:4 A3+C4+F4:4 G3+C4+E4:4 G3+B3+D4:4"
    arp = " ".join(f"{n}:.5" for c in ("A3 C4 E4 A4", "A3 C4 F4 A4", "G3 C4 E4 G4", "G3 B3 D4 G4")
                   for n in (c.split() + c.split()[::-1]))
    bass = "A2:4 F2:4 C3:4 G2:4"
    return plain(make("Movie Chords", "4 chords that sound\nlike a movie", "am \u00b7 f \u00b7 c \u00b7 g",
                      [("Am  F  C  G", blocks, bass, 94), ("now one note at a time", arp, bass, 94)], 4))


@song
def chopin_e_minor():
    lh = " ".join(f"{c}:.5 " * 4 for c in ("G3+B3+E4", "G3+B3+E4", "F#3+A3+E4", "F3+A3+E4", "F3+A3+Eb4", "F3+Ab3+Eb4"))
    lh = " ".join(lh.split())
    rh = "B4:3 C5:1 B4:3 C5:1 B4:3 C5:1"
    return plain(make("Prelude in E minor", "the right hand is\nmostly 2 notes", "chopin \u00b7 the opening",
                      [("1. left hand slides down", '', lh, 66), ("2. add the right hand", rh, lh, 62)], 2))


@song
def swan_theme():
    rh = "E5:2 A4:.5 B4:.5 C5:.5 D5:.5 E5:1.5 C5:.5 E5:1.5 C5:.5 E5:1.5 A4:.5 C5:.5 A4:.5 F4:.5 C5:.5 A4:4"
    lh = "A2+E3:4 A2+E3:4 A2+E3:2 D3+F3+A3:2 A2+C3+E3:4"
    return plain(make("Winter Ballet", "you know this.\ncan you name it?", "right hand, then both",
                      [("right hand", rh, '', 92), ("now both hands", rh, lh, 88)], 4))


@song
def moonlight_pattern():
    # unit = one triplet eighth, 12 per bar; bars 1-2 of the opening (C#m, then C#m over B)
    tri = " ".join(["G#3:1 C#4:1 E4:1"] * 4)
    rh = tri + " " + tri
    lh = "C#2+C#3:12 B1+B2:12"
    return plain(steps("Moonlight Sonata", "the most famous piano piece.\none repeating pattern", "3 steps \u00b7 beethoven \u00b7 c# minor", rh, lh, 170, 12, order='LR'))


@song
def octave_bass_loop():
    ch = "C4+E4+G4:4 B3+D4+G4:4 A3+C4+E4:4 A3+C4+F4:4"
    bass = "C2+C3:4 G1+G2:4 A1+A2:4 F1+F2:4"
    return plain(make("Pro Chord Loop", "one trick makes any\nchord loop sound pro", "c \u00b7 g \u00b7 am \u00b7 f",
                      [("1. bass in octaves", '', bass, 100), ("2. chords on top", ch, bass, 100)], 4))


@song
def loop_20s():
    ch = "G3+B3+E4:4 G3+C4+E4:4 G3+B3+D4:4 F#3+A3+D4:4"
    bass = "E2:4 C3:4 G2:4 D3:4"
    arp = " ".join(f"{n}:.5" for c in ("G3 B3 E4 G4", "G3 C4 E4 G4", "G3 B3 D4 G4", "F#3 A3 D4 F#4")
                   for n in (c.split() + c.split()[::-1]))
    return plain(make("20 Second Loop", "learn this loop\nin 20 seconds", "em \u00b7 c \u00b7 g \u00b7 d",
                      [("Em  C  G  D", ch, bass, 102), ("now one note at a time", arp, bass, 102)], 4, tail=0.6))


@song
def canon_d_steps():
    chs = ["D4+F#4+A4", "C#4+E4+A4", "D4+F#4+B4", "C#4+F#4+A4", "B3+D4+G4", "D4+F#4+A4", "B3+D4+G4", "C#4+E4+A4"]
    bs = ["D2", "A1", "B1", "F#1", "G1", "D2", "G1", "A1"]
    ch = " ".join(c + ":2" for c in chs)
    bass = " ".join(f"{b}+{b[:-1]}{int(b[-1])+1}:2" for b in bs)
    return plain(make("Canon in D", "8 chords. every\nwedding song", "3 steps \u00b7 pachelbel \u00b7 d major",
                      [("1. bass first", '', bass, 112), ("2. chords on top", ch, '', 112), ("3. both hands", ch, bass, 112)], 4))


@song
def winter_loop():
    ch = "D4+F4+A4:4 Bb3+D4+F4:4 A3+C4+F4:4 G3+C4+E4:4"
    bass = "D2:4 Bb1:4 F2:4 C2:4"
    arp = " ".join(f"{n}:.5" for c in ("D4 F4 A4 D5", "Bb3 D4 F4 Bb4", "A3 C4 F4 A4", "G3 C4 E4 G4")
                   for n in (c.split() + c.split()[::-1]))
    return plain(make("Winter Loop", "4 chords for a\nsnowy evening", "dm \u00b7 bb \u00b7 f \u00b7 c",
                      [("Dm  Bb  F  C", ch, bass, 96), ("now one note at a time", arp, bass, 96),
                       ("save this for later", "D4+F4+A4+D5:4", "D2+D3:4", 96)], 4, tail=0.8))


@song
def gymnopedie_2chords():
    lh2 = "G2:1 B2+D3+F#3:2 D2:1 A2+C#3+F#3:2"
    rh = "R:1 F#4:1 A4:1 G4:1 F#4:1 C#4:1 B3:1 C#4:1 D4:1 A3:3"
    return plain(make("Gymnopedie No.1", "the calmest piano piece.\n2 chords", "satie \u00b7 the opening",
                      [("1. just 2 chords", '', lh2 + " " + lh2, 84), ("2. add the melody", rh, lh2 + " " + lh2, 84)], 3))


@song
def canon_melody_c():
    chs = ["C3+G3+E4", "G2+D3+B3", "A2+E3+C4", "E2+B2+G3", "F2+C3+A3", "C3+G3+E4", "F2+C3+A3", "G2+D3+B3"]
    ch = " ".join(c + ":2" for c in chs)
    mel = "E5:2 D5:2 C5:2 B4:2 A4:2 G4:2 A4:2 B4:2"
    return plain(make("Canon in C", "same 8 chords,\nnow with a melody", "3 steps \u00b7 pachelbel \u00b7 c major",
                      [("1. chords", '', ch, 124), ("2. melody", mel, '', 124), ("3. both hands", mel, ch, 124)], 4))


@song
def ode_left_hand():
    rh = "E4 E4 F4 G4 G4 F4 E4 D4 C4 C4 D4 E4 E4:1.5 D4:.5 D4:2"
    lh = "C3:4 G2:4 C3:4 G2:4"
    return plain(steps("Ode to Joy", "add a left hand\nto ode to joy", "3 steps \u00b7 beethoven \u00b7 c major", rh, lh, 128, 4))


@song
def jazz_lobby():
    shells = "D3+F3+C4:4 G2+F3+B3:4 C3+E3+B3:4"
    nines = "D3+F3+C4+E4:4 G2+F3+A3+B3:4 C3+E3+B3+D4:4"
    loop = "D3+F3+C4+E4:4 G2+F3+A3+B3:4 C3+E3+B3+D4:8"
    return plain(make("Jazz ii-V-I", "3 chords that sound\nlike a hotel lobby", "3 steps \u00b7 dm7 \u00b7 g7 \u00b7 cmaj7",
                      [("1. the 3 chords", shells, '', 96), ("2. add the 9ths", nines, '', 96), ("3. now loop it", loop, '', 96)], 4))


@song
def two_loops_em():
    ch = "G3+B3+E4:4 G3+C4+E4:4 G3+B3+D4:4 F#3+A3+D4:4"
    bass = "E2:4 C3:4 G2:4 D3:4"
    return plain(make("2 Loops", "2 loops.\nthat's the whole song", "em \u00b7 c \u00b7 g \u00b7 d",
                      [("Em  C  G  D", ch, bass, 112), ("again", ch, bass, 112), ("again from the top", "G3+B3+E4:4", "E2:4", 112)], 4, tail=0.8))


@song
def flowing_four():
    blk = "C4+E4+G4:4 B3+D4+G4:4 C4+E4+A4:4 C4+F4+A4:4"
    brk = "C4 E4 G4 E4 B3 D4 G4 D4 C4 E4 A4 E4 C4 F4 A4 F4"
    bass = "C3:4 G2:4 A2:4 F2:4"
    return plain(make("Flowing Chords", "same 4 chords,\nbut they flow now", "3 steps \u00b7 c \u00b7 g \u00b7 am \u00b7 f",
                      [("1. block chords", blk, '', 120), ("2. one note at a time", brk, '', 120), ("3. both hands", brk, bass, 120)], 4))


@song
def listen_first():
    ch = "A3+C4+E4:4 A3+D4+F4:4 B3+D4+G4:4 C4+E4+G4:4"
    bass = "A2:4 D3:4 G2:4 C3:4"
    return plain(make("A Minor Loop", "you'll play this in 20\nseconds. listen first", "am \u00b7 dm \u00b7 g \u00b7 c",
                      [("listen", "A3+C4+E4:2 A3+D4+F4:2 B3+D4+G4:2 C4+E4+G4:2", "A2:2 D3:2 G2:2 C3:2", 150),
                       ("1. right hand", ch, '', 132), ("2. left hand", '', bass, 132), ("3. together", ch, bass, 132)], 4))


@song
def royal_left_first():
    ch = "C4+F4+A4:4 B3+D4+G4:4 B3+E4+G4:4 C4+E4+A4:4"
    bass = "F2+F3:4 G2+G3:4 E2+E3:4 A1+A2:4"
    return plain(make("Royal Road Loop", "start with the left hand.\nthen it's easy", "3 steps \u00b7 c major \u00b7 f g em am",
                      [("1. left hand octaves", '', bass, 120), ("2. chords on top", ch, '', 120), ("3. both hands", ch, bass, 120)], 4))


@song
def one_chord_swap():
    a = "C4+E4+G4:4 B3+D4+G4:4 C4+E4+A4:4 C4+F4+A4:4"
    b = "C4+E4+G4:4 B3+D4+G4:4 C4+E4+A4:4 C4+F4+Ab4:4"
    bass = "C3:4 G2:4 A2:4 F2:4"
    bass2 = "C3:4 G2:4 A2:4 F2:4"
    return plain(make("1 Chord Swap", "change 1 chord.\nthat's all", "c \u00b7 g \u00b7 am \u00b7 f",
                      [("the usual loop", a, bass, 120), ("f becomes fm", b, bass2, 120), ("now it sounds like a movie", "C4+F4+Ab4:4", "F2:4", 120)], 4, tail=0.8))


@song
def pop_rhythm_steps():
    ch = ["A3+C4+E4", "A3+C4+F4", "G3+C4+E4", "G3+B3+D4"]
    lo = ["A2+A3", "F2+F3", "C3+C4", "G2+G3"]
    blk = " ".join(c + ":4" for c in ch)
    rh2 = " ".join((c + ":2 ") * 2 for c in ch)
    lh2 = " ".join((c + ":2 ") * 2 for c in lo)
    rh3 = " ".join((c + ":.5 ") * 8 for c in ch)
    return plain(make("Pop Loop Rhythm", "same chords.\nnow it sounds like a song", "3 steps \u00b7 am \u00b7 f \u00b7 c \u00b7 g",
                      [("1. block chords", blk, '', 120), ("2. octave + chord on 1 and 3", rh2, lh2, 120), ("3. add the pulse", rh3, lh2, 120)], 4, tail=0.8))


@song
def last_bar_fill():
    ch = ["A3+D4+F4", "Bb3+D4+F4", "A3+C4+F4", "G3+C4+E4"]
    bs = ["D3", "Bb2", "F2", "C3"]
    loop = " ".join(c + ":4" for c in ch)
    bass = " ".join(b + ":4" for b in bs)
    fill = " ".join(c + ":4" for c in ch[:3]) + " C4:.5 D4:.5 E4:.5 F4:.5 G4:.5 A4:.5 G4:.5 E4:.5"
    return plain(make("Last Bar Fill", "the last bar is\nwhere it gets good", "dm \u00b7 bb \u00b7 f \u00b7 c",
                      [("the loop", loop, bass, 120), ("same loop, new last bar", fill, bass, 120), ("now fill the last bar", "A3+D4+F4:4", "D3:4", 120)], 4, tail=0.8))


@song
def bass_fifth_steps():
    ch = ["B3+E4+G4", "C4+E4+G4", "B3+D4+G4", "A3+D4+F#4"]
    bs = ["E2", "C3", "G2", "D3"]
    fi = ["E2+B2", "C3+G3", "G2+D3", "D3+A3"]
    one = " ".join(b + ":4" for b in bs)
    two = " ".join(b + ":4" for b in fi)
    tri = " ".join(c + ":4" for c in ch)
    return plain(make("Bass + Fifth", "give your left hand 2 notes.\nnot 1", "3 steps \u00b7 em \u00b7 c \u00b7 g \u00b7 d",
                      [("1. bass note only", '', one, 120), ("2. bass + fifth", '', two, 120), ("3. add the chords", tri, two, 120)], 4, tail=0.8))


@song
def slow_then_fast():
    ch = ["C4+E4+G4", "C4+F4+A4", "B3+D4+G4", "C4+E4+A4"]
    bs = ["C3", "F2", "G2", "A2"]
    rh = " ".join(c + ":4" for c in ch)
    lh = " ".join(b + ":4" for b in bs)
    return plain(make("Slow Then Fast", "slow first.\nthen like this", "c \u00b7 f \u00b7 g \u00b7 am",
                      [("slow", rh, lh, 70), ("now at full speed", rh, lh, 140)], 4, tail=0.8))


@song
def new_year_loop_steps():
    one = "A4:4 Bb4:4 G4:4 A4:4"
    two = "F4+A4:4 G4+Bb4:4 E4+G4:4 F4+A4:4"
    tri = "D4+F4+A4:4 D4+G4+Bb4:4 C4+E4+G4:4 C4+F4+A4:4"
    lh = "D2+A2:4 G2+D3:4 C3+G3:4 F2+C3:4"
    return plain(make("New Year Loop", "a new year loop\nin 3 steps", "3 steps \u00b7 dm \u00b7 gm \u00b7 c \u00b7 f",
                      [("1. one note", one, lh, 120), ("2. add the third", two, lh, 120), ("3. full chords", tri, lh, 120)], 4, tail=0.8))


@song
def swap_hands():
    mel = "B4:2 D5:2 A4:2 F#4:2 G4:2 B4:2 E4:2 G4:2"
    mel_lo = "B2:2 D3:2 A2:2 F#2:2 G2:2 B2:2 E2:2 G2:2"
    ch_lo = "G2+D3+G3:4 D2+A2+D3:4 E2+B2+E3:4 C3+G3+C4:4"
    ch_hi = "B3+D4+G4:4 A3+D4+F#4:4 G3+B3+E4:4 G3+C4+E4:4"
    return plain(make("Swap Hands", "swap your hands\nhalfway", "g \u00b7 d \u00b7 em \u00b7 c",
                      [("chords left, melody right", mel, ch_lo, 100), ("now swap hands", ch_hi, mel_lo, 100)], 4, tail=0.8))



# ---- 2026-12-28 PRODUCER: briefs 92, 93, 88, 89 (files 163-166) ----
def _bar_pedal(s, pickup, bar):
    """pedal changes on bar lines for sections that start with a pickup of `pickup` beats."""
    ped = []
    for (a, b, _c) in s['caps']:
        spb = 60.0 / s['bpm']; t = a + pickup * spb
        while t + 0.2 < b:
            ped.append((t + 0.03, min(b, t + bar * spb) - 0.03)); t += bar * spb
    s['pedal'] = ped
    return s


@song
def amazing_grace_steps():
    four = "D4:1 G4:2 B4:.5 G4:.5 B4:3"
    ph = "D4:1 G4:2 B4:.5 G4:.5 B4:2 A4:1 G4:2 E4:1 D4:3"
    lh = "R:1 G2+D3:3 G2+D3:3 C3+G3:3 G2+D3:3"
    s = make("Amazing Grace", "amazing grace\nin 3 steps", "3 steps \u00b7 g major \u00b7 3/4",
             [("1. the first 4 notes", four, '', 96), ("2. the full phrase", ph, '', 96), ("3. add the left hand", ph, lh, 96)], 3, tail=1.2, pedal=False)
    return plain(_bar_pedal(s, 1, 3))


@song
def walking_bass():
    import chords
    comp = "E4+G4+C5:1.5 E4+G4+C5:.5 R:.5 E4+G4+C5:.5 E4+G4+C5:1"
    root = "C2:1 C2:1 C2:1 C2:1"
    walk = "C2:1 E2:1 G2:1 A2:1 G2:1 E2:1 D2:1 B1:1 C2:1 E2:1 G2:1 A2:1 G2:1 E2:1 D2:1 B1:1"
    s = make("Walking Bass", "make your left hand\nwalk", "root note, then walking \u00b7 c major",
             [("1. just the root", comp + " " + comp, root + " " + root, 100),
              ("2. now walk it", " ".join([comp] * 4), walk, 100),
              ("3. land on the root", "E4+G4+C5:4", "C2+C3:4", 100)], 4, tail=1.0, pedal=False)
    s['pedal'] = []
    return plain(chords.swing(s))


@song
def block_to_broken():
    blk = "A3+C4+E4:4 A3+C4+F4:4 G3+C4+E4:4 G3+B3+D4:4"
    spl = "A3:2 C4+E4:2 F3:2 A3+C4:2 C4:2 G3+E4:2 G3:2 B3+D4:2"
    brk = "A3 C4 E4 A4 E4 C4 E4 C4 F3 A3 C4 F4 C4 A3 C4 A3 C4 E4 G4 C5 G4 E4 G4 E4 G3 B3 D4 G4 D4 B3 D4 B3"
    bass = "A2:4 F2:4 C3:4 G2:4"
    brk = " ".join(f"{n}:.5" for n in brk.split())
    return plain(make("Block to Broken", "block chords to\nbroken chords in 3 steps", "3 steps \u00b7 am \u00b7 f \u00b7 c \u00b7 g",
                      [("1. block chords", blk, bass, 120), ("2. low, then high", spl, bass, 120), ("3. broken chords", brk, bass, 120)], 4, tail=0.8))


@song
def name_that_chord():
    blk = "Bb3+D4+F4:4 A3+C4+F4:4 G3+Bb3+D4:4 G3+Bb3+Eb4:4"
    arp = " ".join(f"{n}:.5" for n in ("Bb3 D4 F4 Bb4 F4 D4 F4 D4 A3 C4 F4 A4 F4 C4 F4 C4 "
                                      "G3 Bb3 D4 G4 D4 Bb3 D4 Bb3 G3 Bb3 Eb4 G4 Eb4 Bb3 Eb4 Bb3").split())
    bass = "Bb1:4 F2:4 G2:4 Eb2:4"
    s = make("Name That Chord", "4 chords.\ncan you name them", "2 loops \u00b7 bb major",
             [("loop 1", blk, bass, 112), ("loop 2", arp, bass, 112), ("end", "Bb3+D4+F4+Bb4:4", "Bb1+Bb2:4", 112)], 4, tail=1.0)
    t0 = s['caps'][0][0]; spb = 60.0 / 112; names = ["Bb", "F", "Gm", "Eb"]
    caps = [(t0 + (k + 4 * l) * 4 * spb, t0 + (k + 1 + 4 * l) * 4 * spb, names[k] if l == 0 else "?") for l in range(2) for k in range(4)]
    caps.append((t0 + 32 * spb, s['caps'][2][1], "now name them yourself"))
    s['caps'] = caps
    return plain(s)



# ---- 2026-12-29 PRODUCER: briefs 94-97 (files 167-170) ----
@song
def saints_4notes():
    four = "C4:1 E4:1 F4:1 G4:3"
    full = "C4:1 E4:1 F4:1 G4:3 C4:1 E4:1 F4:1 G4:3 C4:1 E4:1 F4:1 G4:1 E4:1 C4:1 E4:1 D4:3"
    lh = "C3+G3:4 C3+G3:4 C3+G3:4 G2+D3:4"
    return plain(make("Saints 4 Notes", "4 notes.\nthat's the whole song", "c major \u00b7 when the saints go marching in",
                      [("the 4 notes", four + " " + four, '', 120), ("now the whole phrase", full, lh, 120)], 4, tail=1.0))


@song
def one_left_two_songs():
    lh = "C2+G2:4 F2+C3:4 C2+G2:4 G2+D3:4"
    tw = "C4:1 C4:1 G4:1 G4:1 A4:1 A4:1 G4:2 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1 C4:2"
    od = "E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:1 C4:1 C4:1 D4:1 E4:1 E4:1.5 D4:.5 D4:2"
    return plain(make("One Left Hand", "one left hand,\ntwo songs", "c \u00b7 f \u00b7 c \u00b7 g",
                      [("twinkle twinkle", tw, lh, 120), ("ode to joy, same left hand", od, lh, 120)], 4, tail=1.2))


@song
def maj7_upgrade():
    import chords
    def comp(c): return f"{c}:1.5 {c}:.5 R:.5 {c}:.5 {c}:1"
    pl = ["C4+E4+G4", "A3+C4+E4", "F3+A3+C4", "G3+B3+D4"]
    jz = ["C4+E4+G4+B4", "A3+C4+E4+G4", "F3+A3+C4+E4", "G3+B3+D4+F4"]
    bs = ["C2:4", "A1:4", "F1:4", "G1:4"]
    lh = " ".join(bs)
    s = make("Maj7 Upgrade", "add one note\nto every chord", "c \u00b7 am \u00b7 f \u00b7 g",
             [("plain chords", " ".join(comp(c) for c in pl), lh, 100), ("add one note to each", " ".join(comp(c) for c in jz), lh, 100)], 4, tail=1.0, pedal=False)
    s['pedal'] = []
    return plain(chords.swing(s))


@song
def dreamy_14s():
    ch = ["A3+C#4+F#4", "A3+C#4+E4", "B3+D4+F#4", "C#4+E4+G4"]
    bs = ["D2+D3", "F#2+F#3", "G2+G3", "A2+A3"]
    rh = " ".join(c + ":4" for c in ch)
    lh = " ".join(b + ":4" for b in bs)
    return plain(make("Dreamy 14s", "the dreamy loop\nin 14 seconds", "d \u00b7 f#m7 \u00b7 g \u00b7 a7",
                      [("dmaj7 \u00b7 f#m7 \u00b7 gmaj7 \u00b7 a7", rh, lh, 84), ("again?", "A3+C#4+F#4:2", "D2+D3:2", 84)], 4, tail=0.9))



# ---- 2026-12-30 PRODUCER: briefs 98-101 (files 171-174) ----
@song
def brahms_4notes():
    four = "E4:.5 E4:.5 G4:3"
    ph = ("E4:.5 E4:.5 G4:2 E4:.5 E4:.5 G4:2 E4:.5 G4:.5 C5:2 B4:.5 A4:.5 A4:3 G4:3")
    lh = "R:1 C3:1 E3+G3:2 C3:1 E3+G3:2 F2:1 A2+C3:2 F2:1 A2+C3:2 C3:1 E3+G3:2"
    s = make("Brahms Lullaby", "the lullaby everyone knows.\n4 notes first", "c major \u00b7 brahms' lullaby \u00b7 3/4",
             [("the first 4 notes", four + " " + four, '', 112), ("the whole phrase", ph, '', 112), ("add the left hand", ph, lh, 112)], 3, tail=1.2, pedal=False)
    return plain(_bar_pedal(s, 1, 3))


@song
def two_chords_two_songs():
    lh1 = "C2+G2:4 C2+G2:4 C2+G2:2 G2+D3:2 C2+G2:4"
    hcb = "E4:1 D4:1 C4:2 E4:1 D4:1 C4:2 C4:.5 C4:.5 C4:.5 C4:.5 D4:.5 D4:.5 D4:.5 D4:.5 E4:1 D4:1 C4:2"
    lh2 = " ".join(["C2+G2:6"] * 6 + ["G2+D3:6", "C2+G2:6"])
    row = ("C4:3 C4:3 C4:2 D4:1 E4:3 E4:2 D4:1 E4:2 F4:1 G4:6 "
           "C5:1 C5:1 C5:1 G4:1 G4:1 G4:1 E4:1 E4:1 E4:1 C4:1 C4:1 C4:1 G4:2 F4:1 E4:2 D4:1 C4:6")
    s = make("Two Chords", "2 chords.\n2 songs", "c \u00b7 g",
             [("hot cross buns", hcb, lh1, 120), ("row your boat", row, lh2, 240)], 4, tail=1.2, pedal=False)
    ped = []
    for (a0, b0, _c), bar_s in zip(s['caps'], (2.0, 1.5)):
        t = a0
        while t + 0.2 < b0:
            ped.append((t + 0.03, min(b0, t + bar_s) - 0.03)); t += bar_s
    s['pedal'] = ped
    return plain(s)


@song
def sus_movie():
    import chords
    def comp(a, b): return f"{a}:1.5 {a}:.5 R:.5 {b}:.5 {b}:1"
    C, F, G = "C4+E4+G4", "F3+A3+C4", "G3+B3+D4"
    Cs, Fs, Gs = "C4+F4+G4", "F3+G3+C4", "G3+C4+D4"
    bs = "C2:4 F2:4 G2:4 C2:4"
    plainc = " ".join(comp(c, c) for c in (C, F, G, C))
    susc = " ".join(comp(a, b) for a, b in ((Cs, C), (Fs, F), (Gs, G), (Cs, C)))
    s = make("Sus Movie", "make plain chords\nsound like a movie", "c \u00b7 f \u00b7 g \u00b7 c",
             [("plain chords", plainc, bs, 100), ("sus, then resolve", susc, bs, 100)], 4, tail=1.0, pedal=False)
    s['pedal'] = []
    return plain(chords.swing(s))


@song
def pedal_ab():
    ch = ["A3+C4+E4", "A3+C4+F4", "G3+C4+E4", "G3+B3+D4"]
    bs = ["A2", "F2", "C3", "G2"]
    rh = " ".join(c + ":3 R:1" for c in ch)
    lh = " ".join(b + ":3 R:1" for b in bs)
    s = make("Pedal AB", "same chords.\npedal or no pedal?", "am \u00b7 f \u00b7 c \u00b7 g",
             [("no pedal", rh, lh, 100), ("pedal down after the chord", rh, lh, 100), ("hear the difference", "A3+C4+E4+A4:4", "A2+A3:4", 100)], 4, tail=1.0, pedal=False)
    spb = 60.0 / 100; a, b, _ = s['caps'][1]
    s['pedal'] = [(a + k * 4 * spb + 0.12, a + (k + 1) * 4 * spb - 0.03) for k in range(4)] + [(s['caps'][2][0] + 0.1, s['caps'][2][1])]
    return plain(s)


# ---- 2026-12-31 PRODUCER: briefs 103,104 + au clair (substitute for 102, melody verifiable) (files 175-177) ----
@song
def inversions_smooth():
    root = " ".join(c + ":4" for c in ["C4+E4+G4", "G3+B3+D4", "A3+C4+E4", "F3+A3+C4"])
    inv = " ".join(c + ":4" for c in ["C4+E4+G4", "B3+D4+G4", "C4+E4+A4", "C4+F4+A4"])
    bs = "C2:4 G1:4 A1:4 F1:4"
    return plain(make("Smooth Chords", "stop jumping\naround the piano", "c \u00b7 g \u00b7 am \u00b7 f",
                      [("big jumps", root, bs, 120), ("inversions, no jumps", inv, bs, 120)], 4, tail=1.2))


@song
def alberti_3steps():
    one = "C4+E4+G4:4 C4+E4+G4:4"
    pat = " ".join(["C3:.5 G3:.5 E3:.5 G3:.5"] * 2)
    lh3 = pat + " " + " ".join(["F2:.5 C3:.5 A2:.5 C3:.5"] * 2)
    lh2 = pat * 1 + " " + pat + " " + pat
    rh3 = "C4:1 C4:1 G4:1 G4:1 A4:1 A4:1 G4:2"
    return plain(make("Alberti Bass", "the left hand pattern\nbehind classical piano", "3 steps \u00b7 c major",
                      [("1. one chord", one, "C2:8", 88), ("2. low high mid high", '', lh2, 88), ("3. add the melody", rh3, lh3, 88)], 4, tail=1.2))


@song
def au_clair_lh():
    mel = "C4:1 C4:1 C4:1 D4:1 E4:2 D4:2 C4:1 E4:1 D4:1 D4:1 C4:4"
    lh = "C3+G3:4 G2+D3:4 C3+G3:2 G2+D3:2 C3+G3:4"
    return plain(make("Au Clair", "au clair de la lune\nwith a left hand", "c major \u00b7 french folk song",
                      [("melody first", mel, '', 100), ("add the left hand", mel, lh, 100)], 4, tail=1.2))


# ---- 2027-01-01 PRODUCER: briefs 106-109 (files 178-181) ----
@song
def susanna_lh():
    mel = "C4:.5 D4:.5 E4:1 G4:1 G4:.5 A4:.5 G4:1 E4:1 C4:.5 D4:.5 E4:1 E4:1 D4:1 C4:1 D4:1"
    lh = "C3:2 C3:2 C3:4 F2:2 G2:2"
    return plain(make("Oh Susanna", "oh susanna\nwith a left hand", "c major \u00b7 stephen foster",
                      [("melody first", mel, '', 84), ("add the left hand", mel, lh, 84)], 4, tail=1.2))


@song
def octave_pump():
    ch = [("D4+F#4+A4", "D2+D3"), ("C4+E4+G4", "C2+C3"), ("B3+D4+G4", "G1+G2"), ("D4+F#4+A4", "D2+D3")]
    plainc = " ".join(c + ":4" for c, _ in ch)
    pump = " ".join(" ".join([c + ":1"] * 4) for c, _ in ch)
    lh = " ".join(" ".join([b + ":.5"] * 8) for _, b in ch)
    s = make("Octave Pump", "make plain chords\nhit like a rock band", "d \u00b7 c \u00b7 g \u00b7 d",
             [("plain chords", plainc, '', 112), ("octave pump left hand", pump, lh, 112)], 4, tail=1.0, pedal=False)
    s['pedal'] = []
    return plain(s)


@song
def hcb_3notes():
    three = "E4:1 D4:1 C4:2"
    hcb = "E4:1 D4:1 C4:2 E4:1 D4:1 C4:2 C4:.5 C4:.5 C4:.5 C4:.5 D4:.5 D4:.5 D4:.5 D4:.5 E4:1 D4:1 C4:2"
    lh = "C2+G2:4 C2+G2:4 C2+G2:2 G2+D3:2 C2+G2:4"
    return plain(make("3 Notes", "3 notes.\nthe first song everyone learns", "c major \u00b7 hot cross buns",
                      [("the first 3 notes", three + " " + three, '', 120), ("the whole song", hcb, '', 120), ("add c and g", hcb, lh, 120)], 4, tail=1.2))


@song
def three_moods():
    bs = "C2:3 F2:3 G2:3 C2:3"
    hp = ["C4+E4+G4", "F3+A3+C4", "G3+B3+D4", "C4+E4+G4"]
    sd = ["C4+Eb4+G4", "F3+Ab3+C4", "G3+Bb3+D4", "C4+Eb4+G4"]
    dr = ["C4+D4+G4", "F3+G3+C4", "G3+C4+D4", "C4+E4+G4"]
    f = lambda L: " ".join(c + ":3" for c in L)
    return plain(make("3 Moods", "same 4 chords.\n3 moods", "c \u00b7 f \u00b7 g \u00b7 c",
                      [("happy", f(hp), bs, 104), ("sad", f(sd), bs, 104), ("dreamy", f(dr), bs, 104)], 3, tail=1.2))


# ---- 2027-01-02 PRODUCER: briefs 110-113 (files 182-185) ----
@song
def yankee_lh():
    mel = "C4:1 C4:1 D4:1 E4:1 C4:1 E4:1 D4:1 G3:2"
    lh = "C3+G3:4 C3+G3:2 G2+D3:3"
    return plain(make("Yankee Doodle", "yankee doodle\nwith a left hand", "c major \u00b7 american folk tune",
                      [("melody first", mel, '', 108), ("add the left hand", mel, lh, 108), ("both hands again", mel, lh, 108)], 4, tail=1.2))


@song
def lofi_3steps():
    bs = "C2:3 A1:3 F1:3 G1:3"
    t1 = ["C4+E4+G4", "A3+C4+E4", "F3+A3+C4", "G3+B3+D4"]
    t2 = ["C4+E4+G4+B4", "A3+C4+E4+G4", "F3+A3+C4+E4", "G3+B3+D4+F4"]
    t3 = ["E4+G4+B4+D5", "C4+E4+G4+B4", "A3+C4+E4+G4", "B3+D4+F4+A4"]
    f = lambda L: " ".join(c + ":3" for c in L)
    return plain(make("Lofi Chords", "plain chords\nto lofi in 3 steps", "c \u00b7 am \u00b7 f \u00b7 g",
                      [("1. plain triads", f(t1), bs, 108), ("2. add the 7th", f(t2), bs, 108), ("3. add the 9th", f(t3), bs, 108)], 3, tail=1.2))


@song
def desc_bass():
    rh = "C4+E4+G4:2 B3+D4+G4:2 A3+C4+E4:2 A3+C4+E4:2 A3+C4+F4:2"
    lh = "C3:2 B2:2 A2:2 G2:2 F2:2"
    return plain(make("Walking Bass", "the left hand trick\nbehind every ballad", "c \u00b7 g/b \u00b7 am \u00b7 am/g \u00b7 f",
                      [("1. bass walks down", '', lh, 96), ("2. chords stay put", rh, '', 96), ("3. together", rh, lh, 96)], 2, tail=1.2))


@song
def major_4_3():
    def ch(a, b, c, root):
        return (a + ":1 " + b + ":1 " + c + ":1 " + a + "+" + b + "+" + c + ":3", root + ":6")
    secs = []
    for lab, a, b, c, r in [("c: 4 keys, then 3", "C4", "E4", "G4", "C3"), ("f: 4 keys, then 3", "F4", "A4", "C5", "F2"),
                            ("g: 4 keys, then 3", "G3", "B3", "D4", "G2"), ("d: 4 keys, then 3", "D4", "F#4", "A4", "D3")]:
        m, l = ch(a, b, c, r)
        secs.append((lab, m, l, 100))
    return plain(make("Any Major Chord", "play any major chord\ncount 4 then 3", "root \u00b7 +4 \u00b7 +3", secs, 6, tail=1.2))


# (queue number, lib name, file name, caption, hashtags)
ENTRIES = [
    (139, 'elise_next', '139_tut_fur-elise-next-part.mp4', "3 steps past the part everyone knows. save this and try it tonight \U0001F3B9 ",
     "#furelise #beethoven #pianotutorial #learnpiano #pianotok"),
    (140, 'movie_chords', '140_tut_movie-chords.mp4', "play them slow and it's a whole scene. save this and try it tonight \U0001F3AC ",
     "#pianochords #cinematicpiano #learnpiano #pianotutorial #pianotok"),
    (141, 'chopin_e_minor', '141_tut_chopin-prelude-e-minor.mp4', "sad, slow and easier than it looks. save this and try it tonight \U0001F327\uFE0F ",
     "#chopin #classicalpiano #pianotutorial #learnpiano #pianotok"),
    (142, 'swan_theme', '142_tut_swan-lake-theme.mp4', "winter ballet, one hand first. save this and try it tonight \U0001F9A2 ",
     "#swanlake #tchaikovsky #pianotutorial #easypiano #pianotok"),
    (92, 'auld_3steps', '92_tut_auld-lang-syne-3-steps.mp4', "3 steps before new year's eve. save this and try it tonight 🎆 ",
     "#auldlangsyne #newyear #pianotutorial #easypiano #pianotok"),
    (129, 'two_carols', '129_xmas_tut_2-carols-1-left-hand.mp4', "learn it once, get two carols. save this and try it tonight 🎄 ",
     "#christmaspiano #easypiano #pianotutorial #learnpiano #pianotok"),
    (130, 'three_kings', '130_xmas_tut_we-three-kings.mp4', "minor key christmas hits different. 4 bars, save it 🎄 ",
     "#christmaspiano #wethreekings #easypiano #pianotutorial #pianotok"),
    (131, 'mountain_king', '131_tut_mountain-king.mp4', "start slow, then speed up. save this and try it tonight 🎹 ",
     "#grieg #gamemusic #pianotutorial #learnpiano #pianotok"),
    (132, 'gymnopedie_3steps', '132_tut_gymnopedie-3-steps.mp4', "slow, soft, easier than it sounds. save this and try it tonight ❄️ ",
     "#gymnopedie #satie #pianotutorial #learnpiano #pianotok"),
    (133, 'minuet_3steps', '133_tut_minuet-in-g-3-steps.mp4', "you've heard this one. now play it. save this and try it tonight 🎹 ",
     "#minueting #classicalpiano #pianotutorial #learnpiano #pianotok"),
    (135, 'carol_bells', '135_xmas_tut_carol-of-the-bells.mp4', "4 notes on repeat. save this and try it tonight 🎄 ",
     "#carolofthebells #christmaspiano #easypiano #pianotutorial #pianotok"),
    (93, 'four_2027', '93_tut_4-chords-for-2027.mp4', "start before 2027 does. save this and try it tonight 🎹 ",
     "#newyear #pianochords #learnpiano #pianotutorial #pianotok"),
    (136, 'entertainer_3steps', '136_tut_entertainer-3-steps.mp4', "you know it after 3 notes. save this and try it tonight 🎹 ",
     "#theentertainer #ragtime #pianotutorial #learnpiano #pianotok"),
    (137, 'morning_mood', '137_tut_morning-mood.mp4', "slow and soft. save this and try it tonight ☀️ ",
     "#grieg #morningmood #pianotutorial #easypiano #pianotok"),
]


ENTRIES += [
    (143, 'moonlight_pattern', '143_tut_moonlight-sonata-pattern.mp4', "same 3 notes, over and over. save this and try it tonight \U0001F319 ",
     "#moonlightsonata #beethoven #pianotutorial #learnpiano #pianotok"),
    (144, 'octave_bass_loop', '144_tut_octave-bass-chord-loop.mp4', "bass note first, chords second. save this and try it tonight \U0001F3B9 ",
     "#pianochords #pianotricks #learnpiano #pianotutorial #pianotok"),
    (145, 'loop_20s', '145_tut_em-loop-in-20-seconds.mp4', "pause and copy. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
]

ENTRIES += [
    (146, 'canon_d_steps', '146_tut_canon-in-d-3-steps.mp4', "bass first, chords second. save this and try it tonight \U0001F3B9 ",
     "#pachelbel #pianochords #learnpiano #pianotutorial #pianotok"),
    (147, 'winter_loop', '147_tut_winter-loop-in-dm.mp4', "pause and copy. save this and try it tonight \u2744\ufe0f ",
     "#pianochords #winterpiano #learnpiano #pianotutorial #pianotok"),
    (148, 'gymnopedie_2chords', '148_tut_gymnopedie-2-chords.mp4', "slow, soft, easy. save this and try it tonight \U0001F319 ",
     "#satie #gymnopedie #pianotutorial #easypiano #pianotok"),
]


ENTRIES += [
    (149, 'canon_melody_c', '149_tut_canon-melody-in-c.mp4', "chords first, melody second. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
    (150, 'ode_left_hand', '150_tut_ode-to-joy-left-hand.mp4', "one note per bar is enough. save this and try it tonight \U0001F3B9 ",
     "#odetojoy #beethoven #pianotutorial #learnpiano #pianotok"),
    (151, 'jazz_lobby', '151_tut_jazz-hotel-lobby-chords.mp4', "pause and copy. save this and try it tonight \U0001F3B9 ",
     "#jazzpiano #pianochords #learnpiano #pianotutorial #pianotok"),
    (152, 'two_loops_em', '152_tut_2-loops-in-em.mp4', "play it twice. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
]


ENTRIES += [
    (153, 'flowing_four', '153_tut_4-chords-broken.mp4', "blocks first, then one note at a time. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
    (154, 'listen_first', '154_tut_am-loop-listen-first.mp4', "listen once, then copy. save this for tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #minorchords #pianotok"),
]


ENTRIES += [
    (155, 'royal_left_first', '155_tut_royal-road-left-hand-first.mp4', "bass first, chords second. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
    (156, 'one_chord_swap', '156_tut_1-chord-swap-movie-sound.mp4', "one note moves, everything changes. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #musictheory #pianotok"),
]


ENTRIES += [
    (157, 'pop_rhythm_steps', '157_tut_pop-loop-rhythm-3-steps.mp4', "block chords first, rhythm second. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
    (158, 'last_bar_fill', '158_tut_last-bar-fill.mp4', "2 loops, then a fill. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianofill #pianotok"),
]


ENTRIES += [
    (159, 'bass_fifth_steps', '159_tut_bass-plus-fifth-3-steps.mp4', "bass first, then the fifth. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
    (160, 'slow_then_fast', '160_tut_slow-then-fast-loop.mp4', "slow, then fast. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianopractice #pianotok"),
]


ENTRIES += [
    (161, 'new_year_loop_steps', '161_tut_new-year-loop-3-steps.mp4', "one note, then two, then chords. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
    (162, 'swap_hands', '162_tut_swap-hands-halfway.mp4', "same loop, hands swapped. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianopractice #pianotok"),
]


ENTRIES += [
    (163, 'amazing_grace_steps', '163_tut_amazing-grace-3-steps.mp4', "one phrase, three steps. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #pianosongs"),
    (164, 'walking_bass', '164_tut_walking-bass-left-hand.mp4', "root note vs walking bass. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #jazzpiano #pianotok"),
    (165, 'block_to_broken', '165_tut_block-to-broken-chords-3-steps.mp4', "block, split, broken. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #easypiano #pianotok"),
    (166, 'name_that_chord', '166_tut_name-the-chord-bb-loop.mp4', "name the chords as you play. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianotheory #pianotok"),
]


ENTRIES += [
    (167, 'saints_4notes', '167_tut_saints-first-4-notes.mp4', "4 notes, then the whole phrase. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #pianosongs"),
    (168, 'one_left_two_songs', '168_tut_one-left-hand-two-songs.mp4', "learn the left hand once, play two songs. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #lefthandpiano"),
    (169, 'maj7_upgrade', '169_tut_add-one-note-jazz-upgrade.mp4', "plain chords, then the jazz upgrade. save this and try it tonight \U0001F3B9 ",
     "#jazzpiano #pianochords #learnpiano #pianotutorial #pianotok"),
    (170, 'dreamy_14s', '170_tut_dreamy-loop-in-14-seconds.mp4', "the whole loop, one pass. save this and try it tonight \U0001F3B9 ",
     "#pianochords #dreamypiano #learnpiano #pianotutorial #pianotok"),
]


ENTRIES += [
    (171, 'brahms_4notes', '171_tut_brahms-lullaby-4-notes.mp4', "4 notes, then the whole lullaby. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #pianosongs"),
    (172, 'two_chords_two_songs', '172_tut_2-chords-2-songs.mp4', "only c and g under both songs. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #lefthandpiano"),
    (173, 'sus_movie', '173_tut_sus-chords-movie-sound.mp4', "plain, then sus. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianotheory #pianotok"),
    (174, 'pedal_ab', '174_tut_pedal-or-no-pedal.mp4', "pedal down after the chord, up on the change. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianotechnique #pianotok"),
]

ENTRIES += [
    (175, 'inversions_smooth', '175_tut_smooth-chord-changes-inversions.mp4', "same 4 chords, hand barely moves. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianotechnique #pianotok"),
    (176, 'alberti_3steps', '176_tut_alberti-bass-3-steps.mp4', "3 steps, one pattern. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #classicalpiano #pianotechnique #pianotok"),
    (177, 'au_clair_lh', '177_tut_au-clair-de-la-lune-left-hand.mp4', "melody first, then a simple left hand. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #lefthandpiano"),
]

ENTRIES += [
    (178, 'susanna_lh', '178_tut_oh-susanna-left-hand.mp4', "melody first, then a simple left hand. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #lefthandpiano"),
    (179, 'octave_pump', '179_tut_octave-pump-rock-chords.mp4', "same chords, left hand octaves. save this and try it tonight \U0001F3B8 ",
     "#pianochords #learnpiano #rockpiano #pianotutorial #pianotok"),
    (180, 'hcb_3notes', '180_tut_hot-cross-buns-3-notes.mp4', "3 notes first, then the whole song. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #beginnerpiano"),
    (181, 'three_moods', '181_tut_same-chords-3-moods.mp4', "happy, sad, dreamy: one loop. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianotheory #pianotok"),
]

ENTRIES += [
    (182, 'yankee_lh', '182_tut_yankee-doodle-left-hand.mp4', "same song, one hand then two. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #easypiano #pianotok #lefthandpiano"),
    (183, 'lofi_3steps', '183_tut_lofi-chords-3-steps.mp4', "same 4 chords, one note added each step. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #lofipiano #pianotutorial #pianotok"),
    (184, 'desc_bass', '184_tut_descending-bass-ballad-trick.mp4', "bass walks down, chords stay put. save this and try it tonight \U0001F3B9 ",
     "#pianochords #learnpiano #pianotutorial #pianotechnique #pianotok"),
    (185, 'major_4_3', '185_tut_any-major-chord-4-then-3.mp4', "works on every key. save this and try it tonight \U0001F3B9 ",
     "#pianotutorial #learnpiano #pianotheory #beginnerpiano #pianotok"),
]


def add_schedule():
    path = os.path.join(ROOT, 'schedule.csv')
    rows = list(csv.reader(open(path, newline='')))
    head, body = rows[0], rows[1:]
    have = {r[3] for r in body}
    n = 0
    for num, lib, fn, cap, tags in ENTRIES:
        if fn in have or not os.path.exists(os.path.join(ROOT, fn)):
            continue
        ref = next((r for r in body if int(r[0]) >= num), body[-1])   # dates are targets only
        body.append([str(num), ref[1], ref[2], fn, cap + E[num % 3], tags]); n += 1
    body.sort(key=lambda r: int(r[0]))
    with open(path, 'w', newline='') as fh:
        csv.writer(fh, lineterminator='\r\n').writerows([head] + body)
    print('added', n)


if __name__ == '__main__':
    if sys.argv[1:] == ['schedule']:
        add_schedule(); sys.exit()
    for num, lib, fn, cap, tags in ENTRIES:
        out = os.path.join(ROOT, fn)
        if (sys.argv[1:] and lib not in sys.argv[1:]) or (not sys.argv[1:] and os.path.exists(out)):
            continue
        t = time.time()
        subprocess.check_call([sys.executable, os.path.join(ROOT, 'tools', 'make.py'), lib, out])
        print(fn, round(time.time() - t), 's', flush=True)
