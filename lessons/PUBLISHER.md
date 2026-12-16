# PUBLISHER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- Publish path: video_upload -> social_post_draft_create -> social_post_publish -> social_post_status (vidiq_instagram_publish_reel is gone). Never publish a second draft before checking the first one's status and posted.csv.

## Run notes (dated, short)
- 2026-12-16 run 17:10: publish sat in "submitted" for several minutes, then completed; poll post_status every 2 min, do not republish. ffmpeg -ss needs 0.5 not .5.
- 2026-12-15 COACH: replace the inline snippet with 'python3 tools/queue_count.py' (next 5 candidates by the xmas rule + hours since last post). Still check the sub-format rule (christmas-jazz never twice in a row) by eye.
- 2026-12-15 run 17:10: posted 59 in ~3 min, 0 retries; queue_count.py worked. Try next run: use 'curl -sI | grep -iE "^HTTP|content-length"' (first line shows proxy 200, not the file status).
