"""Key variants of chord-loop songs (genuinely different sound + chord names). Registered into library.LIB."""
import re, library, copy

SHARP = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
FLAT = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def shift_name(txt, semis, flats):
    out = []
    for part in re.split(r'(\s*·\s*)', txt):
        m = re.fullmatch(r'([A-G])([#b]?)(.*)', part)
        if m and part.strip():
            pc = (PC[m.group(1)] + (1 if m.group(2) == '#' else -1 if m.group(2) == 'b' else 0) + semis) % 12
            out.append((FLAT if flats else SHARP)[pc] + m.group(3))
        else:
            out.append(part)
    return ''.join(out)

def make_variant(base, semis, title, hook, sub, flats=False):
    def fn():
        s = copy.deepcopy(library.LIB[base]())
        for n in s['notes']:
            n['m'] += semis
        s['caps'] = [(a, b, shift_name(t, semis, flats)) for a, b, t in s['caps']]
        s['title'] = title; s['hook'] = hook; s['sub'] = sub
        return s
    return fn

V = {
 'sad_pop_dm':   ('sad_pop', 5, "Saddest 4 Chords", "same saddest 4 chords.\nnow in d minor", "d minor · the vi-IV-I-V loop", True),
 'sad_pop_em':   ('sad_pop', 7, "Saddest 4 Chords", "the saddest 4 chords\nin e minor", "e minor · guitar-key sadness", False),
 'canon_in_g':   ('canon_in_c', 7, "Canon in G", "the pachelbel loop.\nnow in g", "8 chords · key of g", False),
 'canon_in_f':   ('canon_in_c', 5, "Canon in F", "the pachelbel loop.\nnow in f", "8 chords · key of f", True),
 'royal_road_g': ('royal_road', 7, "C · D · Bm · Em", "the anime chord loop,\nnow in g", "royal road in g", False),
 'andalusian_dm': ('andalusian', 5, "Dm · C · Bb · A", "dm c bb a.\nthe drama loop in d minor", "d minor · spanish drama", True),
 'campfire_g':   ('campfire', 7, "3 Chords in G", "3 chords.\nevery campfire song, in g", "g · c · d", False),
 'campfire_d':   ('campfire', 2, "3 Chords in D", "3 chords.\nevery folk song, in d", "d · g · a", False),
}
for k, (base, semis, title, hook, sub, fl) in V.items():
    library.LIB[k] = make_variant(base, semis, title, hook, sub, fl)
