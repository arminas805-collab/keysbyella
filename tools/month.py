"""Month supply: files 57-128 (14 Dec 2026 - 6 Jan 2027). Registers songs into library.LIB, builds PLAN + schedule rows."""
import csv, os, datetime
import library, variants, tunes, chords

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = ["real pianist behind this page. dm me for lessons.", 'i teach 1-on-1 live. dm "lessons"', "piano performance degree, 5 yrs teaching. real lessons, dm me."]
XM = "cozy christmas chords.\nplay this by the tree"
XM2 = ["christmas eve chords.\nplay this by the tree", "every christmas jazz song\nstarts with these chords"]
NY = ["new year, new skill.\n4 chords to start 2027", "learn piano in 2027.\nstart with this loop", "resolution: play piano.\nday 1: these chords"]
NY_PROGS = {'axis', 'campfire', 'fifties', 'rock', 'dreamy', 'royal'}

# melodies: lib name -> (slug, caption, tags, xmas)
MEL = {
 'jingle_g': ('jingle-bells-in-g', "jingle bells in a new key, both hands. save it and play it tonight 🎄 ", "#jinglebells #christmaspiano #pianotutorial #learnpiano #pianotok", 1),
 'silent_g': ('silent-night-in-g', "silent night in g, with a left hand. save it for christmas eve 🎄 ", "#silentnight #christmaspiano #pianotutorial #learnpiano #pianotok", 1),
 'deck_g': ('deck-the-halls-in-g', "deck the halls in g. right hand first, then both. save it 🎄 ", "#deckthehalls #christmaspiano #pianotutorial #learnpiano #pianotok", 1),
 'joy_g': ('joy-to-the-world-in-g', "joy to the world is just a scale going down. now in g. save it 🎄 ", "#joytotheworld #christmaspiano #pianotutorial #learnpiano #pianotok", 1),
 'jingle_f': ('jingle-bells-in-f', "jingle bells in f, both hands. save it and play it tonight 🎄 ", "#jinglebells #christmaspiano #pianotutorial #learnpiano #pianotok", 1),
 'silent_f': ('silent-night-in-f', "silent night in f. slow, pretty, and easy to save for later 🎄 ", "#silentnight #christmaspiano #pianotutorial #learnpiano #pianotok", 1),
 'ode_c': ('ode-to-joy', "ode to joy, right hand first and then the left. save it 🎹 ", "#odetojoy #beethoven #pianotutorial #learnpiano #pianotok", 0),
 'ode_g': ('ode-to-joy-in-g', "ode to joy in g. right hand first, then both. save it 🎹 ", "#odetojoy #beethoven #pianotutorial #learnpiano #pianotok", 0),
 'twinkle': ('twinkle-twinkle-left-hand', "twinkle twinkle with a left hand. just 3 chords, c f g. save it 🎹 ", "#twinkletwinkle #pianotutorial #learnpiano #pianochords #pianotok", 0),
 'twinkle_f': ('twinkle-twinkle-in-f', "twinkle twinkle in f, with a left hand. save it 🎹 ", "#twinkletwinkle #pianotutorial #learnpiano #pianochords #pianotok", 0),
 'mary_lamb': ('mary-had-a-little-lamb', "mary had a little lamb, now with a left hand. save it 🎹 ", "#pianotutorial #easypiano #learnpiano #pianotok #pianolesson", 0),
 'london_bridge': ('london-bridge', "london bridge, right hand then both. save it 🎹 ", "#pianotutorial #easypiano #learnpiano #pianotok #pianolesson", 0),
 'birthday': ('happy-birthday', "happy birthday on piano. play it for someone tonight, save it 🎂 ", "#happybirthday #pianotutorial #learnpiano #pianotok #pianolesson", 0),
 'frere_jacques': ('frere-jacques', "frère jacques with a left hand drone. save it 🎹 ", "#frerejacques #pianotutorial #learnpiano #pianotok #pianolesson", 0),
 'beethoven5': ('beethoven-5th', "the 4 most famous notes in classical music. save it 🎹 ", "#beethoven #classicalpiano #pianotutorial #learnpiano #pianotok", 0),
 'toccata': ('toccata-in-d-minor', "bach's scariest 6 notes. save it 🎹 ", "#bach #toccata #classicalpiano #learnpiano #pianotok", 0),
}
LINE = {'axis': "the 4 chords behind half of pop", 'sad': "the saddest 4 chords in pop", 'fifties': "the 50s loop, play it tonight",
        'royal': "the anime chord loop", 'andalus': "the drama loop", 'canon': "the pachelbel loop", 'campfire': "3 chords, every folk song",
        'jazz251': "the jazz chord trick", 'jazzmin': "moody minor jazz", 'dreamy': "the dreamy lofi loop", 'rock': "the classic rock chords",
        'jazz1625': "christmas jazz in 4 chords", 'blues': "the 12-bar blues"}
SLUG = {'axis': 'pop-loop-in', 'sad': 'saddest-4-chords-in', 'fifties': '50s-loop-in', 'royal': 'royal-road-in', 'andalus': 'andalusian-in',
        'canon': 'canon-chords-in', 'campfire': '3-chords-in', 'jazz251': 'jazz-251-in', 'jazzmin': 'minor-jazz-in', 'dreamy': 'dreamy-loop-in',
        'rock': 'rock-chords-in', 'jazz1625': 'christmas-jazz-in', 'blues': '12-bar-blues-in'}
TAGS = {'blues': '#bluespiano #pianochords', 'jazz1625': '#jazzpiano #christmaspiano'}

POOL = {'axis': ['G', 'D', 'A', 'F', 'E', 'C', 'Bb'], 'sad': ['Bm', 'Gm', 'Cm'], 'fifties': ['C', 'G', 'F', 'D', 'Bb', 'A'],
        'royal': ['D', 'F', 'A'], 'andalus': ['Em', 'Bm', 'Gm'], 'canon': ['A', 'Bb', 'E', 'D'], 'campfire': ['F', 'A', 'E'],
        'jazz251': ['C', 'F', 'Bb', 'Eb', 'G'], 'jazzmin': ['Am', 'Dm', 'Gm', 'Em'], 'dreamy': ['D', 'F', 'A'],
        'rock': ['D', 'A', 'G', 'E', 'C'], 'blues': ['C', 'G', 'F', 'A', 'Bb']}


def _round_robin(n):
    out = []; i = 0
    keys = list(POOL)
    while len(out) < n:
        for p in keys:
            if i < len(POOL[p]):
                out.append((p, POOL[p][i]))
        i += 1
        if i > 10: break
    return out[:n]


def build_entries():
    xmas = [('m', 'jingle_g'), ('c', ('jazz1625', 'C', None)), ('m', 'silent_g'), ('m', 'deck_g'), ('m', 'joy_g'), ('c', ('jazz1625', 'F', None)),
            ('m', 'jingle_f'), ('m', 'silent_f'), ('c', ('jazz1625', 'G', None)), ('c', ('jazz1625', 'Bb', None))]
    mels = ['ode_c', 'twinkle', 'mary_lamb', 'birthday', 'london_bridge', 'frere_jacques', 'ode_g', 'twinkle_f', 'beethoven5', 'toccata']
    chs = _round_robin(48)
    themed = {27: ('c', ('jazz1625', 'Eb', XM2[1])), 29: ('c', ('dreamy', 'C', XM)), 31: ('c', ('jazz1625', 'A', XM2[0])), 33: ('c', ('dreamy', 'G', XM))}
    rest = [None] * (72 - 10)
    # melody positions evenly spread over the non-xmas part
    mpos = [3 + round(i * 5.6) for i in range(10)]
    ci = 0; mi = 0; seq = []
    for i in range(10, 72):
        if i in themed: seq.append(themed[i]); continue
        if (i - 10) in mpos and mi < len(mels): seq.append(('m', mels[mi])); mi += 1; continue
        p, k = chs[ci]; ci += 1; seq.append(('c', (p, k, None)))
    seq = xmas + seq
    ents = []
    for i, (kind, v) in enumerate(seq):
        num = 57 + i
        flagged = i < 10
        if kind == 'm':
            slug, cap, tags, isx = MEL[v]
            ents.append(dict(num=num, lib=v, slug=slug, cap=cap, tags=tags, xmas=flagged))
        else:
            p, k, hook = v
            if hook is None and p not in ('jazz1625', 'blues') and 42 <= i <= 71 and p in NY_PROGS:
                hook = NY[i % 3]
            name = f"m{num}"
            if p == 'blues':
                library.LIB[name] = (lambda k=k: chords.blues(k, i % 3))
                names = [f"{k} blues"]
                cap = f"the 12-bar blues in {k.lower()}. i7 iv7 v7, every jam starts here. save it 🎹 "
            else:
                library.LIB[name] = (lambda p=p, k=k, h=hook, i=i: chords.chord_loop(p, k, i % 3, hook=h))
                nm = [c['name'] for c in chords.voicings(p, k)][:4]
                if p == 'canon':
                    cap = f"the pachelbel loop in {k.lower()}. 8 chords, play it tonight. save it 🎹 "
                else:
                    cap = f"{' '.join(nm).lower()}. {LINE[p]}. save it " + ("🎄 " if (p == 'jazz1625' or hook in XM2 + [XM]) else "🎹 ")
            tags = (TAGS.get(p) or chords.PROGS[p]['tag']) + ' #learnpiano #pianotutorial #pianotok'
            tags = ' '.join(dict.fromkeys(tags.split()))[:200]
            xm = flagged and p == 'jazz1625'
            ents.append(dict(num=num, lib=name, slug=f"{SLUG[p]}-{k.lower().replace('#', 's')}", cap=cap, tags=tags, xmas=flagged or num in (84, 86, 88, 90)))
    return ents


ENTRIES = build_entries()
for _e in ENTRIES:
    if _e['num'] == 92: _e['num'] = 134   # slot 92 now holds Auld Lang Syne (tools/briefs.py)
SKIP_SCHEDULE = {'63_xmas_tut_jingle-bells-in-f.mp4'}  # pulled from queue: variety rule
PLAN = [(e['lib'], f"{e['num']}_{'xmas_' if e['xmas'] else ''}tut_{e['slug']}.mp4") for e in ENTRIES]


def add_schedule():
    path = os.path.join(ROOT, 'schedule.csv')
    existing = open(path, newline='').read()
    have = {r[3] for r in csv.reader(existing.splitlines()) if len(r) > 3}
    day = datetime.date(2026, 12, 7); slots = ["02:07", "12:07", "19:07"]
    out = []
    for e, (_, fn) in zip(ENTRIES, PLAN):
        i = e['num'] - 35
        if fn in have or fn in SKIP_SCHEDULE or not os.path.exists(os.path.join(ROOT, fn)):
            continue
        d = day + datetime.timedelta(days=i // 3)
        out.append([e['num'], d.isoformat(), slots[i % 3], fn, e['cap'] + E[i % 3], e['tags']])
    with open(path, 'a', newline='') as fh:
        if not existing.endswith('\n'): fh.write('\r\n')
        csv.writer(fh, lineterminator='\r\n').writerows(out)
    print('added', len(out))


if __name__ == '__main__':
    for e, (l, fn) in zip(ENTRIES, PLAN):
        print(fn, '|', e['cap'][:60])
    if len(os.sys.argv) > 1 and os.sys.argv[1] == 'schedule': add_schedule()
