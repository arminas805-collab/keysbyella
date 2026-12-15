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


# (queue number, lib name, file name, caption, hashtags)
ENTRIES = [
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
