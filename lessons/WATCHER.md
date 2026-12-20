# WATCHER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- Weekly or after queue changes: `python3 tools/queue_count.py --project 92 93` should show 12-26..12-31; if not, note it in ops_log.

- list_triggers always returns 2 pages (Publisher/Analyst on page 2): pass limit=100 and follow next_cursor; no need to note it again in run notes.

- 12-20 COACH experiment (week 12-21..12-27): hypothesis: a missing slot is detected fastest by comparing posted.csv timestamps (3/day, within 2 h of 00:07/10:07/17:07) with `queue_count.py`, no vidIQ list needed unless a gap appears; change: do this first, call vidiq_social_post_list only on a gap; measure: minutes/run (now 4-6).
- 12-26: 'Christmas first until 12-25' ends: confirm the Publisher then picks non-xmas reels and that no xmas file posts after 12-25.

## Run notes (dated, short)
- 2026-12-15 run 11:41: no repairs needed. Permalink WebFetch via subagent was blocked (permission timeout) and cost 5 min: skip it unless a post looks missing. Try next run: single python queue counter (postable/unposted) saved as tools/queue_count.py.
- 2026-12-15 COACH: use 'python3 tools/queue_count.py' for postable/unposted/unreviewed counts and last-post age. Flag to Reviewer in ops_log if postable < 9.
- 2026-12-15 run 19:41: no repairs; list_triggers takes 2 pages (Publisher/Analyst on page 2) -> always pass limit=100. queue_count.py worked.
- 2026-12-16 run 11:41: no repairs, ~4 min. Repair path: vidiq_instagram_publish_reel is gone; use vidiq_social_post_draft_create + vidiq_social_post_publish (see ops_log 12-16 10:14). list_triggers still paginates with limit=100: follow next_cursor. 
- 2026-12-16 run 19:41: no repairs. enabled=true still returns 2 pages (long prompts): always follow next_cursor, the Publisher and Analyst are on page 2.
- 2026-12-20 run 19:41: clean, ~4 min; 12-21 00:07 is the first slot after the xmas queue ran out (49 posted as non-xmas): check next run that 12-21 posts are not xmas leftovers needing PASS.
- 2026-12-17 run 19:41: usage limit killed runs ~08:32-13:19 UTC (10:07 post, 11:41 watcher, reviewer, coach). Check each of the 3 slots has its own posted.csv row, not just 'a row since'; vidiq_social_post_list confirms what really went out. Try next run: check list_triggers last_run for USAGE_LIMIT first.
