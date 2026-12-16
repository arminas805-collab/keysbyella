# PUBLISHER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- (none yet)

## Run notes (dated, short)
- 2026-12-15 first version: no history yet. Start measuring time and defects from the first run.
- 2026-12-15 run 10:07: posted 58 in ~4 min, 0 retries. Try next run: one python snippet to list next candidate + QA (inline script worked; save as tools/next_candidate.py if repeated).
- 2026-12-15 COACH: replace the inline snippet with 'python3 tools/queue_count.py' (next 5 candidates by the xmas rule + hours since last post). Still check the sub-format rule (christmas-jazz never twice in a row) by eye.
- 2026-12-15 run 17:10: posted 59 in ~3 min, 0 retries; queue_count.py worked. Try next run: use 'curl -sI | grep -iE "^HTTP|content-length"' (first line shows proxy 200, not the file status).
- 2026-12-16 run 00:07: posted 60 in ~4 min, 0 retries; curl|grep worked. Try next run: none needed.
- 2026-12-16 run 10:07: posted 61. vidiq_instagram_publish_reel is gone. Use: video_upload -> social_post_draft_create (destinations=[{platform:INSTAGRAM,platformAccountId}], media=[{type:video,id:uploadId}], text=caption\nhashtags) -> social_post_publish(postId,revision) -> social_post_status until completed (~75 s). No AI label field.
