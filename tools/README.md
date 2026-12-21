# Keys by Ella render tools

Renders the cute Christmas falling-note reels (1080x1920, 30 fps, h264 + aac) with a synthesised piano. Needs only python3 with numpy, scipy, Pillow, opencv and ffmpeg.

```
python3 tools/make.py <song>            # renders /tmp/claude-0/<song>.mp4
python3 tools/make.py --frame <song> 5.0 out.png   # one still frame
python3 tools/batch.py                  # renders every song in PLAN that has no file yet
python3 tools/batch.py <song> ...       # force re-render of named songs
python3 tools/remux.py <song> ...       # re-render only the audio and mux it onto the existing video
python3 tools/add_schedule.py           # append rendered files to schedule.csv with captions
```

## Files
- `piano.py` physical-model piano: inharmonic partials, 1-3 detuned strings, two decay stages, hammer thump, soundboard impulse response, sympathetic resonance under the sustain pedal, small room. 5 velocity layers, pedal events.
- `reel.py` the look: night sky, snow, fairy-light garland, candy-colour falling notes with note letters, key glow and sparks, snowman and gift mascots, yellow pop-in hook text, "save for later" end card.
- `library.py` song definitions. `variants.py` transposed chord-loop variants. `songs.py` the notation parser.
- `hook_lint.py` (Reviewer/Producer): shared on-screen hooks + New Year/Christmas hook vs caption mismatches for unposted month.py reels.
- `sf2.py` unused SF2 reader (the installed GM soundfont has only 8 short 22 kHz piano samples, so it was not used).

## Notation
`E4:1 G4:.5 R:1 C4+E4+G4:2` means note name, octave (C4 = middle C), then length in beats. `R` is a rest, `+` joins a chord. Accents on beats 1 and 3, tiny timing and velocity humanisation are added automatically.

## Add a song
Write a function in `library.py` decorated with `@song` that returns `build(title, hook, sub, [(right_hand_seq, 'R', velocity), (left_hand_seq, 'L', velocity)], bpm=...)`, set `caps` (on-screen chord names) and `pedal` (down, up) lists, then add it to `PLAN` in `batch.py`.

## Month supply (files 57-128)
`tools/chords.py` renders any progression in any key (`PROGS`, `register`, `blues`); `tools/tunes.py` holds the short public-domain melodies and transposed carols; `tools/month.py` lists the 72 entries in queue order, builds file names and captions, and `python3 tools/month.py schedule` appends the rows to `schedule.csv`. `python3 tools/batch.py` renders whatever is missing (about 75 s per reel).
- `make.py` renders any queue file without `_xmas_` in its name in the plain theme and applies `hooks.py` (unique hooks). `replain.py [minutes]` re-renders video only (audio copied), commits every 3.
