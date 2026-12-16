# PRODUCER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- FIRST fix every open Reviewer FAIL (12-16: 56, hook in tools/library.py line ~232), then render new reels. Read each hook string aloud for typos before rendering.
- tools/briefs.py: add a @song with make()/steps() (sections = caption, RH, LH, bpm), add a row to ENTRIES, run `python3 tools/briefs.py` then `python3 tools/briefs.py schedule`. ~25 s per 20-28 s reel with 2 cores, loudnorm gives -13..-16 LUFS.

## Run notes (dated, short)
- 2026-12-16: 4 short reels, ~26-34 s render each, no retries. Check all with tools/qa_measure.py + one frame sheet before commit.
- 2026-12-16: all numbers 1-138 are used: for a dated reel, rename an unreviewed later file (no QA row) to the next free number and reuse its number (93 -> 138).
- 2026-12-16: static hook fix works. Open: title decor (trees, snowman, lights) is Christmas on every reel; try next run: a non-xmas theme flag in tools/reel.py for renders posting after 26 Dec.
