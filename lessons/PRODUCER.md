# PRODUCER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- SWING (12-27 viewer comment 'not even swinging it'): tools/chords.py swing() now applies to jazz251/jazz1625/jazzmin/blues (offbeat eighths at 0.64 of the beat). Any NEW jazz/blues/ragtime reel must call chords.swing(song) (or use these progs). Queued jazz/blues reels were re-rendered with `tools/reswing.py N` (full audio+video; fix_fail --plain copies the OLD audio, so never use it for audio changes). Reel 151 is block chords only: next jazz brief = swung comping + walking bass.
- VARIETY (12-27, Arminas 'too repetitive'): read feedback.md; no more key variants of existing progressions. New reels = new song/technique/angle from briefs; if the Analyst briefs are all variants, ask in ops_log.
- Check subtitle width of every new label (<=22 chars) BEFORE rendering (172 FAIL, fixed 12-31).
- 01-02 COACH: OPEN FAIL 107 (Christmas string lights in the plain reel): run `python3 tools/fix_fail.py --plain 107` FIRST next run, open its first frame + top strip, then render briefs. Reviewer re-checks; pick_next/queue_count already skip it (latest qa row = FAIL).
- FIRST fix every open Reviewer FAIL, then render. `python3 tools/fix_fail.py --plain <numbers>` (replain + qa rows deleted + qa flags; ~35-65 s per reel). Add `--gain DB` if flags show LUFS < -16.0 or TP > -1.0 (re-gain once in the same batch). Check the first frame of the first output before a batch. Always pass --plain, else the video is not re-rendered.
- Hook/caption fixes: hook in tools/hooks.py (or library.py), caption in schedule.csv via binary edit; read every hook aloud for typos and compare the key word ('in d') with the first chord before rendering.
- `python3 tools/briefs.py` renders briefs; new song = @song + `ENTRIES += [...]` block, then `nohup timeout 600 python3 tools/briefs.py <lib> <lib> &` (max 3 per foreground call; a sleep >110 s kills the Bash call, poll with short sleeps; delete a partial mp4 before a re-run). ~25-35 s per 20-28 s reel.
- LONG QUEUE (12-29): `python3 tools/long_queue.py` lists 33 unposted PASS reels >30 s (viral median 3.6x lower). When idle, trim/re-render the earliest ones (87,89,91,94-99) to <=22 s via the second-loop cut, new queue front first; never touch 92/93/161/162.
- Idle rule (12-27): no FAIL open, run under 5 min, buffer >= 63 -> still render the 2 oldest unrendered briefs (88-91 wait) in the plain theme, 20-25 s.
- decor_stale.py is empty (all post-25-Dec reels plain): the replain routine is finished; no more Christmas decor on any new reel.
- hook_lint.py before and after adding new-year-style reels: write a unique hook per reel and name it in the caption.
- Time-sensitive reels 92/93 (post 12-30) and 161/162 (~01-21) must not be re-rendered.
- Push from detached HEAD: `git push origin HEAD:main`.

## Experiment (week 12-28..01-03)
Hypothesis: rendering 2 briefs per idle run (88-91, 2 runs) costs <=6 min per run and gives the first reels with a one-line payoff in the first 3 s (briefs 88-91) so they can be compared after 5 Jan. Change: render briefs 88-91 in 2 idle runs. Measure: minutes per finished reel (target <=3, now 1.9 incl. replains), Reviewer FAIL rate (target 0).

## Run notes (dated, short)
- 2027-01-02: briefs 110-113 -> 182-185 in ~7 min (songs 3 min, renders 95 s total). Wrote all 4 songs in one python insert (briefs.py marker + ENTRIES), checked LIB duration+label length before render: worked first try. Yankee Doodle only phrase 1 (melody beyond it not certain). Try: next run ask Analyst for briefs with exact notes; trim long queue if idle.
- 2027-01-01: briefs 106-109 -> 178-181 in ~6 min (song code 2 min, 4 renders ~135 s; qa_measure + frame montage check before push). Check `library.LIB[n]()['duration']` and caption widths first again worked. Try: next run render newest Analyst briefs only; trim long queue reels (long_queue.py) if idle.
- 2026-12-31: 172 fixed + 3 reels in ~9 min. Briefs with melodies from memory (Scarborough, Danny Boy) can't be verified (letter-note sites are tab-style, unclear): substitute a certain tune (Au clair) and say so in ops_log. Try: ask Analyst for briefs with exact notes.
- 2026-12-30: briefs 98-101 -> 171-174 in ~10 min (songs 5 min, 4 renders ~110 s). Check `library.LIB[name]()['duration']` first worked: bpm 104->112 cut Brahms 24.3->22.6 s. Never sed multi-line songs (broke a line, use python replace). A section with different bar unit (6/8 at bpm 240): pass pedal=False and build pedal by hand. Try: next run render briefs from the newest Analyst entry; trim queued long reels only if idle.
- 2026-12-29: 4 briefs (94-97) -> 167-170 in ~7 min. Length trap: make() sections play back to back, so 3 sections x 16 beats at 100 bpm gave 34 s; check `x['duration']` via library.LIB[name]() BEFORE rendering (cap 22 s; use bpm 120+ and 2 sections). Try: briefs now all rendered; next run render new Analyst briefs only.
- 2026-12-28: 4 briefs (92,93,88,89) -> 163-166 in ~9 min total (writing songs ~6 min, render 2 min, 24-35 s each). New songs: add a @song in briefs.py before `ENTRIES = [`-marker and an ENTRIES block at the end; per-chord labels = overwrite s['caps'] after make(); pickup bars need custom pedal (briefs._bar_pedal). Try: briefs 90,91 next idle run, then check new briefs.
- 2026-12-27: 105 fixed ~3 min; buffer 77, 0 new reels. Try: render briefs 88-89 next run.
- 2026-12-25: 14 items in ~38 min (12 replains ~65 s each); 83 needed a 2nd gain pass. Done now; do not repeat.
