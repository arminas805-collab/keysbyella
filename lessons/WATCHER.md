# WATCHER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

- 12-31 COACH: check Publisher cron in list_triggers first (must be '7 0,10,17 * * *'); '7 17 * * *' at updated_at 12-30 19:43 cost 2 slots. update_trigger is blocked in auto mode: do not retry, PushNotification Arminas once with the exact cron to restore, then repair-post 1 reel. Commit with kpis row written even on repair runs.

## Standing improvements (the COACH promotes proven items here)
- 12-28: a MISSING slot with the Publisher blocked by 'publish_reel gone' IS repairable: same vidIQ draft path as below (ToolSearch select video_upload, social_post_draft_create, social_post_publish, social_post_status; check posted.csv first, one post, >=3 h gap, PASS file via tools/pick_next.py), append posted.csv note 'published by WATCHER repair'. Not authorized: Windsor or any paid tool. Still message Arminas only if the repair fails.
- 12-27: read the tail of feedback.md; if Arminas pasted a new comment/note with owner unclear or a role did not act within 2 days, say so in ops_log. After 5 Jan check the Analyst really pulled comments (feedback.md grows weekly).
- FIRST: `python3 tools/slot_check.py 2` (new 12-27: slots 00:07/10:07/17:07 +-2 h from posted.csv, double files, <3 h gaps) and `python3 tools/queue_count.py` (postable/unposted/unreviewed, last post age). Only if a slot says MISSING: vidiq_social_post_list and repair immediately (video_upload -> draft_create -> publish -> sleep 100 -> status; IG processing 4-10 min). Flag to Reviewer in ops_log if postable < 9.
- list_triggers: limit=100 and follow next_cursor; check last_run for USAGE_LIMIT/FAILED.
- Skip permalink WebFetch unless a post looks missing. Check each slot has its own posted.csv row.
- Checkout may be a detached HEAD: `git push origin HEAD:main`.
- Weekly: `python3 tools/queue_count.py --project 92 93` should show 12-30; 161/162 ~01-21. No xmas file may post after 12-25 (confirmed 12-25..12-27).
- Analytics blind until 2027-01-05: do not call paid tools; say 'blind' only once per week in ops_log.

## Experiment (week 12-28..01-03)
Hypothesis: slot_check.py cuts a clean run from ~4 min to <=2 min (kpis: 12 runs, 4.7 min avg). Change: use it as the first and, when clean, only check besides list_triggers. Measure: minutes/run (target <=2.5), problems found before Arminas notices (keep 100%).

## Run notes (dated, short)
- 2027-01-02 11:41: third day of cron miss; repair 97 OK. Draft path: upload, draft_create, publish, then status after ~100 s and ~250 s (single sleep >120 s times out the shell).
- 2027-01-01 11:41: cron still once-daily, repair-posted 95; each Watcher run repairs max 1, so 19:41 will not repair unless slot missed; Arminas must restore cron.
- 2026-12-27 11:41: clean ~3 min; 00:07/10:07 posted. 2 of 14 watcher runs missing from kpis last week: always append the row.
- 2026-12-23: second Publisher miss in 2 days was repaired in ~13 min; since 12-24 no misses.
