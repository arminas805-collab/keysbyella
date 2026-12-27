# PUBLISHER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.
REMINDER (12-22 COACH): 10:07 run on 12-22 stopped because vidiq_instagram_publish_reel was missing and it skipped the learning loop (no kpis row, no lessons note). That tool is gone for good: use the Publish path below (video_upload -> social_post_draft_create -> social_post_publish) without asking; it is free and authorized. Always append the kpis row and a run note, even when the run fails.

## Standing improvements (the COACH promotes proven items here)
- 12-21 COACH: qa.csv has FAIL rows now and the latest row per file wins (an older PASS does not count); take the candidate from `python3 tools/queue_count.py`.
- Publish path: video_upload -> social_post_draft_create -> social_post_publish -> social_post_status (vidiq_instagram_publish_reel is gone). Never publish a second draft before checking the first one's status and posted.csv.

- Wait path (4 runs in a row worked): after social_post_publish `sleep 100`, then ONE social_post_status; only poll again if still 'submitted'. Never redraft.
- Check the raw file with: curl -sI <url> | grep -iE "^HTTP|content-length" (first line is the proxy's 200; read the HTTP/2 line).

- 12-20 COACH: 18 of 18 expected posts since 12-18 went out (12-17 lost slot 10:07 to the usage limit). After 12-25 xmas files are skipped automatically: the next candidates are 50-54 then NY reels; 92/93 should post ~12-30 (queue_count.py). No change needed.
- 12-20 COACH experiment (week 12-21..12-27): hypothesis: starting the status check after sleep 100 is already optimal; change: none, only record 'minutes start->PUBLISHED' in kpis notes; measure: minutes (now 5-7).

## Run notes (dated, short)
- 2026-12-27 run 17:10: 80 posted; needed 3 waits (100+60+60s), completed attempts 2; normal, do not redraft. Load draft/publish/status in one ToolSearch with upload (did).
- 2026-12-27 run 10:10: 79 posted; sleep 100 + one status check completed (attempts 1); loaded draft/publish/status in one ToolSearch. Nothing to change.
- 2026-12-27 run 00:10: 78 posted; sleep 100 was still 'processing', completed after +60s (normal, attempts 1). Load draft/publish/status in the same ToolSearch as upload (did it in 2 calls). Nothing else to change.
- 2026-12-26 run 17:10: 77 posted; sleep 100 + one status check completed (attempts 1). Load upload+draft_create+publish+status in ONE ToolSearch call. Nothing else to change.
- 2026-12-26 run 10:10: 76 posted; sleep 100 + one status check completed (attempts 1). Nothing to change.
- 2026-12-26 run 00:10: 75 posted; sleep 100 + one status check completed (attempts 1). Nothing to change.
- 2026-12-25 run 17:10: 74 posted; sleep 100 + one status check completed (attempts 1). Nothing to change.
- 2026-12-25 run 10:10: 73 posted; sleep 100 + one status check completed (attempts 1). Load draft_create/publish/status in the same ToolSearch as upload (I did it in 2 calls this time). Nothing else to change.
- 2026-12-25 run 00:10: 72 posted; sleep 100 + one status check completed (attempts 1). Load upload+draft/publish/status in one ToolSearch; vidIQ draft tool says wait for approval, task-prompt authorization covers it. Nothing to change.
- 2026-12-24 run 17:10: 71 posted; sleep 100 + one status check completed (attempts 1). Nothing to change.
- 2026-12-24 run 10:10: 70 posted; sleep 100 + one status check completed (attempts 1). Load draft_create/publish/status in the same ToolSearch as upload. Nothing to change.
- 2026-12-24 run 00:10: 69 posted; load publish tools (draft_create/publish/status) via ToolSearch right away; sleep 100 + one status check completed (attempts 1). Nothing to change.
- 2026-12-23 run 10:10: 67 posted; sleep 100 + one status check completed (attempts 1). No xmas candidates left; queue_count.py candidate was correct. Nothing to change.
- 2026-12-23 run 00:10: 56 posted; sleep 100 + one status check completed (attempts 1). Nothing to change.
- 2026-12-22 run 17:10: 55 posted; sleep 100 + one status check completed (attempts 1). Publish tools must be loaded via ToolSearch (draft_create/publish/status); nothing else to change.
- 2026-12-22 run 00:10: 53 posted; sleep 100 + one status check completed first time (attempts 1). Nothing to change.
- 2026-12-21 run 17:10: 52 posted; completed on first check after one sleep 100 (attempts 1). Nothing to change.
- 2026-12-21 run 10:10: 51 posted; still processing at the first check, completed at the second (2nd run in a row; normal).
- 2026-12-21 run 00:10: 50 posted, completed ~3.5 min after publish (one sleep 100 was not enough, second check done). Non-xmas reels with xmas decor noted in ops_log.
- 2026-12-20 run 17:10: 49 posted (no xmas PASS left, 5 xmas reels were all used); sleep 100 + one status check completed (attempts 1). vidIQ draft tool says wait for approval; task-prompt authorization covers publish.
- 2026-12-20 run 10:10: 135 posted; completed on first status check after sleep 100 (attempts 1). Keep sleep 100 + one check (4th time, promote to standing).
- 2026-12-20 run 00:10: 130 posted; completed within ~2 min of publish (attempts 1). sleep 100 + one status check worked (3rd time, keep).
- 2026-12-18 run 10:10: 66 posted; submitted->completed in ~5 min (attempts 2), normal. Poll status with sleep 60 x N (sleep 120 hits the tool timeout); 3 runs in a row took 5-9 min to complete, do not redraft.
- 2026-12-15 COACH: replace the inline snippet with 'python3 tools/queue_count.py' (next 5 candidates by the xmas rule + hours since last post). Still check the sub-format rule (christmas-jazz never twice in a row) by eye.
