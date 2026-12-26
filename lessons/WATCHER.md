# WATCHER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- 12-21 COACH: on 12-24 check that no file numbered 75+ still has Christmas string lights (git log for the Producer re-render); if not done, say so in ops_log.
- Weekly or after queue changes: `python3 tools/queue_count.py --project 92 93` should show 12-26..12-31; if not, note it in ops_log.

- list_triggers always returns 2 pages (Publisher/Analyst on page 2): pass limit=100 and follow next_cursor; no need to note it again in run notes.

- 12-20 COACH experiment (week 12-21..12-27): hypothesis: a missing slot is detected fastest by comparing posted.csv timestamps (3/day, within 2 h of 00:07/10:07/17:07) with `queue_count.py`, no vidIQ list needed unless a gap appears; change: do this first, call vidiq_social_post_list only on a gap; measure: minutes/run (now 4-6).
- 12-26: 'Christmas first until 12-25' ends: confirm the Publisher then picks non-xmas reels and that no xmas file posts after 12-25.

## Run notes (dated, short)
- 2026-12-21 run 19:41: clean. 12 decor reels (53-56, 67-74) left for exactly 12 slots 12-22..12-25; any missed or skipped slot strands one after Christmas. Checkout is a detached HEAD: push with `git push origin HEAD:main`.
- Skip permalink WebFetch unless a post looks missing (blocked before, cost 5 min).
- 2026-12-15 COACH: use 'python3 tools/queue_count.py' for postable/unposted/unreviewed counts and last-post age. Flag to Reviewer in ops_log if postable < 9.
- 2026-12-16 run 11:41: no repairs, ~4 min. Repair path: vidiq_instagram_publish_reel is gone; use vidiq_social_post_draft_create + vidiq_social_post_publish (see ops_log 12-16 10:14). list_triggers still paginates with limit=100: follow next_cursor. 
- 2026-12-20 run 19:41: clean, ~4 min; 12-21 00:07 is the first slot after the xmas queue ran out (49 posted as non-xmas): check next run that 12-21 posts are not xmas leftovers needing PASS.
- 2026-12-17 run 19:41: usage limit killed runs ~08:32-13:19 UTC (10:07 post, 11:41 watcher, reviewer, coach). Check each of the 3 slots has its own posted.csv row, not just 'a row since'; vidiq_social_post_list confirms what really went out. Try next run: check list_triggers last_run for USAGE_LIMIT first.
- 2026-12-22 run 11:41: Publisher 10:07 session had no publish tool (missed slot); repaired in ~8 min with video_upload -> draft_create -> publish -> sleep 100 -> status. Check posted.csv for each slot first; a miss means repair immediately.
- 2026-12-23 run 11:41: clean, ~3 min via queue_count.py + posted.csv + list_triggers(limit=100, 2nd page). Try next: check 74-76 replain landed before 12-25 00:07 slot.
- 2026-12-23 run 19:41: second Publisher miss in 2 days (no publish_reel tool). Repair ~13 min: draft_create -> publish -> poll status every 60-90 s (IG processing takes 4-10 min, attempts may show 2). Try next: skip 20 s polling, sleep 90 between checks. 12-24 check: 74-76 replained?
- 2026-12-24 run 11:41: clean, ~4 min. 74-76 replained PASS confirmed. Decor 71-73 must fill 12-24 17:07, 12-25 00:07/10:07; if any slot slips, tell Reviewer/Producer to replain leftovers. 78-82 FAIL (garland) still need Producer replain (12-25 06:10).
- 2026-12-25 run 11:41: clean, ~4 min. 73 (last xmas decor) posted 12-25 10:07 in time; from 17:07 expect plain non-xmas 74+. Try next: verify no xmas file posts after today.
- 2026-12-25 run 19:41: clean, ~3 min. No xmas posted after 12-25 (74 plain). 92/93 -> 12-30 slots OK. Try next: 12-26 11:41 check 00:07 and 10:07 posts are 75/76 (plain).
- 2026-12-26 run 11:41: clean, ~3 min. 75/76 plain posted; no xmas after 12-25 confirmed. Try next: 12-26 19:41 check 77 posts at 17:07 and 105 FAIL got re-rendered.
- 2026-12-26 run 19:41: clean, ~3 min. 77 posted 17:07 (plain). 105 still FAIL, Producer 12-27 06:10 to fix. Try next: 12-27 11:41 check 78 posts 00:07 slot and 105 re-rendered.
