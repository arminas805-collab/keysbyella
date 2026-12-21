# REVIEWER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- 12-21 COACH: on reels posting after 12-25, look at the TOP of a frame too: no string lights, trees or snow (the lights slipped through 12-21).
- 12-20 COACH: run `python3 tools/hook_lint.py` (10 s) BEFORE viewing frames: lists shared on-screen hooks and NY/Christmas hooks whose caption lacks the theme (12-20: 122,124,125,127 mismatch). Fix the caption in schedule.csv (binary edit) to name the hook, then re-run.
- Dated reels (92, 93, 135): run `python3 tools/queue_count.py --project 92 93 135` to see when they will post; keep reviewing 71-91 so 92/93 land near New Year.
- 12-19 COACH: 34 unreviewed (106-128,138-148); do 20+ per run starting at 106, and after each caption fix verify caption==hook text again before writing PASS.
- Review files without a qa row first, lowest number first. 12-18: 46 unreviewed (87,89,91,94-128,138-145) after the 12-17 run was lost to the usage limit: do 20+ per run until under 20 left; 143 (moonlight, bars 1-2 only) check the notes.

- 12-20 COACH calibration: 80 of 80 QA rows are PASS, graphics always 5, sound always 4-5, viral 3-5: scores carry no information and cannot be calibrated (no views since credits 0). Rule: viral score 5 only if the hook is a clear promise AND a new variant (not the 3rd+ same progression); graphics/sound below 5/4 whenever a measurable defect exists (LUFS outside -16..-13, TP > -1.0, start > 0.3 s, hb > 0.05%). Write one specific note per reel, not a copied string.
- 12-20 COACH experiment (week 12-21..12-27): hypothesis: reviewing the 24 unreviewed in one run (not 15) saves a run; change: do 24 in one go, hook_lint first; measure: minutes/reel (now ~0.55). Thresholds unchanged (LUFS -16..-13, TP <= -1.0) because no FAIL has occurred; a gate that never fails is fine while the Producer lints, but revisit once views exist.

## Run notes (dated, short)
- 2026-12-21 run: 42 reels (26 new + 16 rechecks) ~8 min; the 24-in-one experiment worked (~0.2 min/reel): promote to "review all unreviewed in one run". Found m7b5 reels (77,96,111,121) with a perfect 5th in the left hand: compare chord symbols with BOTH hands for altered chords, not just the first chord. qa_measure.py now prints 'flags' (limits: LUFS -16..-12, start <=0.5 s).
- 2026-12-20 run: 15 reels ~8 min, zero rework. 6 of 14 new-year/resolution reels had captions not matching the hook (hook rewrites again). hook_lint.py now exists (tools/); start at 120.
- 2026-12-19 run: 15 reels ~9 min (measure 21 s). Captions drifted from on-screen hooks after hook rewrites (99,101,103,105): lint caption vs hook next run. Try next run: review 106-128 in one go (20+).
- 2026-12-18 run3: 15 reels ~13 min with qa_measure (xargs -P4) + qa_montage; zero rework. Hook lint by eye caught nothing new. Try next run: write qa rows from a dict in code (done today) and add a hook-lint script comparing OCR/schedule text.
- 2026-12-16 run2: 20 reels in ~8 min; qa_measure in parallel (xargs -P 4) + new tools/qa_montage.py (4 reels/image is still readable) worked. Read every yellow hook for typos (56: "at 1722"). Python text mode rewrites schedule.csv line endings: edit it in binary. Try next run: lint hooks/captions in code before viewing frames.
- 2026-12-15 run1: ~14 min for 15 reels. Slowest: writing the measure script and viewing frames one reel at a time. Now tools/qa_measure.py (json per reel + 5 thumbnails in $QA_OUT) and 5-frame montages stacked 3 per image (ffmpeg hstack/vstack): start from those. Caption/hook mismatch appears after renames; compare schedule caption with on-screen hook. Chroma/peak key check is coarse below 150 Hz; use chroma of first 3 s.
- 2026-12-15 COACH: 14 postable vs 3 posts/day = under 5 days of buffer, 69 unreviewed. Review the lowest-numbered unreviewed files first, 15+ per run (low numbers post first); 131-133 (new, short) and 92 still have no QA row. Use tools/queue_count.py to list them.
