# PUBLISHER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- Publish path: video_upload -> social_post_draft_create -> social_post_publish -> social_post_status (vidiq_instagram_publish_reel is gone). Never publish a second draft before checking the first one's status and posted.csv.

- Wait path (4 runs in a row worked): after social_post_publish `sleep 100`, then ONE social_post_status; only poll again if still 'submitted'. Never redraft.
- Check the raw file with: curl -sI <url> | grep -iE "^HTTP|content-length" (first line is the proxy's 200; read the HTTP/2 line).

- 12-20 COACH: 18 of 18 expected posts since 12-18 went out (12-17 lost slot 10:07 to the usage limit). After 12-25 xmas files are skipped automatically: the next candidates are 50-54 then NY reels; 92/93 should post ~12-30 (queue_count.py). No change needed.
- 12-20 COACH experiment (week 12-21..12-27): hypothesis: starting the status check after sleep 100 is already optimal; change: none, only record 'minutes start->PUBLISHED' in kpis notes; measure: minutes (now 5-7).

## Run notes (dated, short)
- 2026-12-20 run 17:10: 49 posted (no xmas PASS left, 5 xmas reels were all used); sleep 100 + one status check completed (attempts 1). vidIQ draft tool says wait for approval; task-prompt authorization covers publish.
- 2026-12-20 run 10:10: 135 posted; completed on first status check after sleep 100 (attempts 1). Keep sleep 100 + one check (4th time, promote to standing).
- 2026-12-20 run 00:10: 130 posted; completed within ~2 min of publish (attempts 1). sleep 100 + one status check worked (3rd time, keep).
- 2026-12-19 run 00:10: 84 posted; completed within ~1 min of publish (attempts 1). One 60s sleep + one status check was enough.
- 2026-12-18 run 17:10: 90 posted; submitted ~5 min then completed (attempts 1). Poll with sleep 60-110 x3. Skipped jazz 84/88 for sub-format rule.
- 2026-12-18 run 10:10: 66 posted; submitted->completed in ~5 min (attempts 2), normal. Poll status with sleep 60 x N (sleep 120 hits the tool timeout); 3 runs in a row took 5-9 min to complete, do not redraft.
- 2026-12-18 run 00:10: 86 went inProgress -> 'submitted: Instagram still processing' -> completed after ~9 min (attempts 2). That state is normal; wait up to 15 min, never redraft.
- 2026-12-17 run 17:10: 65 stuck 'submitted' 17+ min (attempts 0). Recorded UNCONFIRMED in posted.csv to block a repost. Next run: check post d7d7fc04 status first.
- 2026-12-17 run 00:10: posted 64 cleanly; publish took ~4 min. social_post_list (free) confirms no duplicate before drafting. draft_create says to wait for approval; Arminas's standing authorization in the task prompt covers publish.
- 2026-12-15 COACH: replace the inline snippet with 'python3 tools/queue_count.py' (next 5 candidates by the xmas rule + hours since last post). Still check the sub-format rule (christmas-jazz never twice in a row) by eye.
