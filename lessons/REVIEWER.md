# REVIEWER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.
- 01-01 COACH: NY-hook reels (99,101,103,105, 'post by ~5 Jan'): on a run dated 2027-01-08 or later, write HOLD (not PASS) for any still unposted, note 'NY hook stale', so Publisher skips them; before that leave PASS.

## Standing improvements (the COACH promotes proven items here)
- SWING (12-27): jazz/blues files (jazz-251, minor-jazz, 12-bar-blues, christmas-jazz) must be listed in tools/swing_done.txt (re-rendered with swing); if one is missing treat it as FAIL ('straight eighths, viewers noticed'). Listen via qa_measure only for defects; the swing itself is a code property.
- Read feedback.md at start; a viewer comment that matches a reel in your batch is a FAIL cause to check.
- Order: `python3 tools/hook_lint.py` (10 s) first, then qa_measure.py (xargs -P4) + qa_montage.py (4 reels/image), then notes. Review reels without a qa row first, then all reels due in the next 36 h (queue_count.py). All unreviewed in one run is fine (0.2-0.5 min/reel).
- Check every frame: hook typos, hook key word vs first chord/subtitle key ('in d' vs chords in A), top strip of montage frame 1 for string lights/trees/snow (xmas decor is over: any decor = FAIL), caption == hook text.
- Both-hands check for altered chords (m7b5, dim); compare chord symbols with BOTH hands, not only the first chord.
- qa.csv uses CRLF: append rows in binary ('\r\n'). schedule.csv also: binary edit.
- Thresholds (unchanged 12-27, no calibration data yet): LUFS -16..-13, TP <= -1.0, start <= 0.3 s (0.5 hard), hb <= 0.05%.
- Scores: viral 5 only if clear promise AND a new variant; graphics/sound below 5/4 whenever a measurable defect exists. One specific note per reel.
- NEW 12-27: append every FAIL to qa_fails.csv (file,fail_utc,cause,fixed_by) as well, because Producer deletes the qa rows of a fixed file.
- Dated reels (92, 93, 161, 162): `python3 tools/queue_count.py --project 92 93` shows when they post.

## Calibration status (Coach 12-27)
Latest rows: 114 reels, 114 PASS, 0 FAIL/HOLD in qa.csv; graphics = 5 on 101/114, sound = 4 on 112/114, viral 3 (47) / 4 (64) / 5 (2). Only viral score discriminates. No views until 5 Jan. After 5 Jan the Coach runs `python3 tools/calibrate.py views.csv`: if viral 4+ reels are not above the account median >=60% of the time, tighten (require a new angle for 4) and drop graphics/sound columns to measurable flags only.

## Experiment (week 12-28..01-03)
Hypothesis: for recheck-only reels (already PASSed, no change since) a measure-only pass (no montage) catches the same defects and saves ~2 min/run. Change: montage only for reels without a PASS row or edited since; measure: minutes/reel (now 0.45) and any defect found later by Watcher/humans (target 0).

## Run notes (dated, short)
- 2027-01-02: 15 reels ~9 min, 1 FAIL (107 decor visible only in montage top strip; old PASS row existed). Try next run: auto-flag decor in qa_measure (top-strip colour variance).
- 2026-12-31: 15 reels ~7 min, all PASS; 172 fix verified (label fits). NY-hook reels (93,99,101,103) go stale after ~5 Jan: check hook date words when reviewing. Try next run: add hook-date-expiry warning to qa_measure notes.
- 2027-01-01: 15 reels ~5 min, all PASS; pipeline (qa_measure xargs -P4 + montage + append CRLF python) smooth. Try next run: auto-build batch list with the snippet (unreviewed + first 11 PASS non-xmas by number) into tools/ (did by hand again).
- 2026-12-30: 15 reels ~6 min, 1 FAIL (172 subtitle overflow, only visible in montage frame 4). Mistake: my python rewrite dropped old qa rows (restored via git checkout): ALWAYS append-only to qa.csv. Try next run: check subtitle width automatically in qa_measure (text bbox vs 1080).
- 2026-12-29: 15 reels ~7 min, all PASS. Added >30 s flag to notes (feedback). Try next run: add a length column to qa_measure output flags (dur>30) so it is automatic.
- 2026-12-28: 15 reels ~6 min, all PASS; measure-only recheck of 12 due reels clean (experiment ok so far). Mistake: nearly HOLDed 90 without checking posted.csv; try next run: build the due list from tools/queue_count.py output, not by hand.
- 2026-12-27: 13 reels ~6 min, all PASS, 105 fix verified.
- 2026-12-26: 15 reels ~7 min, 1 FAIL (105 key). Writing qa.csv from python: keep CRLF.
