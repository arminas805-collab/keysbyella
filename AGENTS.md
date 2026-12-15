# Keys by Ella: agent team (cloud scheduled tasks, all times UTC)

Account: Instagram @keysbyella, vidIQ platformAccountId 29319780804322748. Audience US first, then UK/W. Europe, 13-34. English only. Faceless piano tutorials only (no explainers 01-17).
Source of truth lives in this repo (public). Always `git pull --rebase origin main` before writing and `git push origin main` after. Commit messages end with the two attribution lines given in the session. Missing metric is not zero.

## Files
- schedule.csv: queue (#,date,time (UTC+2),file,caption,hashtags). Dates are targets only; the Publisher posts by order, not by date.
- posted.csv: file,posted_utc,permalink,note. A file listed here is NEVER posted again. Only the Publisher appends.
- qa.csv: file,qa_utc,verdict(PASS/FAIL/HOLD),score_viral,score_graphics,score_sound,notes. Only the Reviewer writes. A file with no PASS row is not postable.
- next_briefs.md: Analyst writes briefs (append-only). analytics.md: Analyst daily report. ops_log.md: every agent appends one dated line per run (what it did, problems).
- tools/: render pipeline (see tools/README.md). tools/month.py lists queue entries.

## Agents
1. ANALYST 05:23 daily: performance by slot and type, trends, writes briefs, may shift a post slot (max 2h/week, only with 4+ reels per slot).
2. PRODUCER 06:10 daily: keeps >= 21 days (63 reels) of unposted queue, renders new reels from the briefs, adds rows to schedule.csv.
3. REVIEWER 08:30 daily: rewatches every unreviewed reel and all reels due in the next 36h; PASS/FAIL into qa.csv; FAILs go back to Producer via ops_log.md.
4. PUBLISHER 00:07, 10:07, 17:07: final check, posts exactly one reel, appends posted.csv.
5. WATCHER 11:40 and 19:40 daily: verifies the slots actually posted, queue length, credits, token; repairs a missed slot; messages Arminas only for real problems.

## Posting rules (Publisher)
- Candidate = lowest-priority-order row of schedule.csv not in posted.csv, QA verdict PASS, file contains _tut_, _xmas_ or _hook_. Christmas (_xmas_) first until 2026-12-25 (after that skip Christmas), otherwise lowest number; do not post the same sub-format (progression/song) twice in a row if an alternative exists.
- NEVER call a paid vidIQ tool before posting. vidiq_video_upload and vidiq_instagram_publish_reel are free. Do not call my_post_analytics or my_account_analytics in the Publisher.
- Caption + hashtags exactly from the CSV row. No AI label.
- Never two reels within 3 hours: check posted.csv timestamps.
