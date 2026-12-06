import csv, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E1 = "real pianist behind this page. dm me for lessons."
E2 = 'i teach 1-on-1 live. dm "lessons"'
E3 = "piano performance degree, 5 yrs teaching. real lessons, dm me."
ROWS = [
 (35, "35_xmas_tut_joy-to-the-world-scale.mp4", "the carol you know is just a scale going down. save it and play it tonight 🎄 ", E1, "#joytotheworld #christmaspiano #pianotutorial #learnpiano #pianotok"),
 (36, "36_tut_canon-in-d-left-hand.mp4", "same chords, now add the left hand and it sounds like a real song. save it 🎹 ", E2, "#canonind #pianochords #chordprogression #learnpiano #pianotok"),
 (37, "37_xmas_tut_deck-the-halls.mp4", "deck the halls in 4 bars. right hand first, then both hands 🎄 save it ", E3, "#deckthehalls #christmaspiano #pianotutorial #learnpiano #pianotok"),
 (38, "38_xmas_tut_jingle-bells-jazz.mp4", "3 chords turn jingle bells into jazz. save it for christmas eve 🎄 ", E1, "#jazzpiano #jinglebells #christmaspiano #pianochords #pianotok"),
 (39, "39_xmas_tut_silent-night-full.mp4", "silent night, the whole melody with a left hand. play it tonight 🎄 save it ", E2, "#silentnight #christmaspiano #pianotutorial #learnpiano #pianotok"),
 (40, "40_tut_rising-sun-chords.mp4", "am c d f am c e e. you will recognise it in 2 seconds. save it 🎹 ", E3, "#pianochords #risingsun #chordprogression #learnpiano #pianotok"),
 (41, "41_tut_campfire-3-chords.mp4", "c f g. once you know these 3 chords you can play along with almost anything. save it 🎹 ", E1, "#pianochords #chordprogression #learnpiano #pianotutorial #pianotok"),
 (42, "42_tut_saddest-4-chords.mp4", "am f c g. the saddest 4 chords in pop. save it and try it tonight 🎹 ", E2, "#pianochords #sadsongs #chordprogression #learnpiano #pianotok"),
 (43, "43_tut_fur-elise-right-hand.mp4", "the famous 20 seconds, slowed down. right hand only, save it 🎹 ", E3, "#furelise #beethoven #pianotutorial #learnpiano #pianotok"),
 (44, "44_xmas_tut_jingle-bells-both-hands.mp4", "jingle bells with both hands now. save it and play it tonight 🎄 ", E1, "#jinglebells #christmaspiano #pianotutorial #learnpiano #pianotok"),
 (45, "45_tut_andalusian-chords.mp4", "am g f e. the most dramatic 4 chords. save it 🎹 ", E2, "#pianochords #andalusiancadence #chordprogression #learnpiano #pianotok"),
 (46, "46_tut_royal-road-chords.mp4", "f g em am. the anime chord loop, you have heard it a thousand times. save it 🎹 ", E3, "#pianochords #animepiano #chordprogression #learnpiano #pianotok"),
 (47, "47_tut_canon-in-c-white-keys.mp4", "the pachelbel loop on white keys only. save it 🎹 ", E1, "#canonind #pianochords #chordprogression #learnpiano #pianotok"),
 (48, "48_tut_saddest-4-chords-d-minor.mp4", "same saddest 4 chords, now in d minor. dm bb f c. save it 🎹 ", E2, "#pianochords #sadsongs #chordprogression #learnpiano #pianotok"),
 (49, "49_tut_canon-in-g.mp4", "the pachelbel loop, now in g. save it and try it tonight 🎹 ", E3, "#canonind #pianochords #chordprogression #learnpiano #pianotok"),
 (50, "50_tut_andalusian-d-minor.mp4", "dm c bb a. the drama loop in d minor. save it 🎹 ", E1, "#pianochords #andalusiancadence #chordprogression #learnpiano #pianotok"),
 (51, "51_tut_royal-road-in-g.mp4", "the anime chord loop in g: c d bm em. save it 🎹 ", E2, "#pianochords #animepiano #chordprogression #learnpiano #pianotok"),
 (52, "52_tut_campfire-3-chords-in-g.mp4", "g c d. the same 3 chords in a new key. save it 🎹 ", E3, "#pianochords #chordprogression #learnpiano #pianotutorial #pianotok"),
 (53, "53_tut_saddest-4-chords-e-minor.mp4", "em c g d. the saddest 4 chords in e minor. save it 🎹 ", E1, "#pianochords #sadsongs #chordprogression #learnpiano #pianotok"),
 (54, "54_tut_canon-in-f.mp4", "the pachelbel loop in f. save it 🎹 ", E2, "#canonind #pianochords #chordprogression #learnpiano #pianotok"),
 (55, "55_tut_folk-3-chords-in-d.mp4", "d g a. every folk song starts here. save it 🎹 ", E3, "#pianochords #chordprogression #learnpiano #pianotutorial #pianotok"),
 (56, "56_tut_bach-prelude-in-c.mp4", "bach wrote this in 1722. it is just 4 bars looping. save it 🎹 ", E1, "#bach #pianotutorial #classicalpiano #learnpiano #pianotok"),
]
path = os.path.join(ROOT, 'schedule.csv')
existing = open(path, newline='').read()
have = {r[3] for r in csv.reader(existing.splitlines()) if len(r) > 3}
day = datetime.date(2026, 12, 7); slots = ["02:07", "12:07", "19:07"]
out = []
for i, (n, fn, cap, end, tags) in enumerate(ROWS):
    if fn in have or not os.path.exists(os.path.join(ROOT, fn)):
        continue
    d = day + datetime.timedelta(days=i // 3)
    out.append([n, d.isoformat(), slots[i % 3], fn, cap + end, tags])
with open(path, 'a', newline='') as fh:
    if not existing.endswith('\n'):
        fh.write('\r\n')
    csv.writer(fh, lineterminator='\r\n').writerows(out)
print('added', len(out))
