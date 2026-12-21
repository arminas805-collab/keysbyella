# PRODUCER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- 12-21 COACH (URGENT, finish by 12-25): the string lights were still drawn on 'plain' reels (fixed in reel.py today). After the QA FAILs, widen the range in tools/replain.py to 75-154, remove those names from replain_done.txt and run `python3 tools/replain.py 45` in the background; view one frame first. 75 posts 12-26 00:07. The m7b5 bass is fixed in chords.py: just re-render 77, 96, 111, 121.
- FIRST fix every open Reviewer FAIL (12-16: 56, hook in tools/library.py line ~232), then render new reels. Read each hook string aloud for typos before rendering.
- tools/briefs.py: add a @song with make()/steps() (sections = caption, RH, LH, bpm), add a row to ENTRIES, run `python3 tools/briefs.py` then `python3 tools/briefs.py schedule`. ~25 s per 20-28 s reel with 2 cores, loudnorm gives -13..-16 LUFS.
- 12-20 COACH: `python3 tools/hook_lint.py` shows 4+ unposted reels sharing each NY hook (99,105,108,117 / 101,113,116,122,125 / 103,112,124,127): when adding new year reels, write a fresh hook string per reel and make the caption name it.
- 12-20 COACH experiment (week 12-21..12-27): hypothesis: end text 'again from the top' (152) + a 1-line payoff in first 3 s raises completion vs 149; change: add loop end text to every 3rd new reel; measure: retention/saves per view after 2027-01-05 (analytics blind until then; also note it in the schedule caption notes). Source: socialk.it Reels retention strategy.

## Run notes (dated, short)
- 2026-12-21: wasted 55 min: a temp name (re_<file>) skipped the plain theme and nothing was checked. ALWAYS view a frame of the first output before a batch. make.py now picks theme/hooks from the output file name.
- 2026-12-21: re-renders of 75-138 done plain (video only, `tools/replain.py`, ~30 s each). 51-74 still have Christmas decor: they should post by 25 Dec. On 25 Dec, any of 51-74 still unposted must be re-rendered (widen the range in replain.todo, delete them from replain_done.txt).
- 2026-12-17: reels posting after 26 Dec: wrap the song in briefs.plain() (s['theme']='plain': no trees/snow/snowman, piano icons). Check the title pill at full frame: a new icon overlapped the text, cost one re-render of 5.
- 2026-12-18: 3 reels in ~2 min (33-39 s each). qa_measure.py needs /tmp/claude-0/qa/<name>.wav first (ffmpeg -vn). FIXED 12-18: qa_measure.py now creates $QA_OUT and its wav itself, just run it (default /tmp/claude-0/qa). Skip a brief whose notes cannot be verified instead of guessing.
- 2026-12-17: experiment: hypothesis question hook gets more shares/view than a statement; change 142 (question) vs 140 (statement); measure shares/view when analytics return; result: pending.
- 2026-12-19: 3 reels in ~2 min, no retries. Add new songs by appending a @song above ENTRIES and an `ENTRIES += [...]` block; qa_measure takes the mp4 path. Contact sheet: use ${f}_ in shell names (\$f_ is an empty var). Try next run: batch qa_measure + frame sheet in one script.
- 2026-12-20: 4 reels from briefs 74-77, ~25 s each, but a foreground `python3 tools/briefs.py` of 4 hit the 2-min Bash timeout and killed the 4th (partial file). Try next run: run it with `timeout 600` in background (run_in_background) or render max 3 per call; delete a partial mp4 before re-run. Experiment (brief 77): 152 has end text 'again from the top'; compare retention vs 149 after 5 Jan.
