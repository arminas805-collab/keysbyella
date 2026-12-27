# Keys by Ella: agent team (cloud scheduled tasks, all times UTC)

Account: Instagram @keysbyella, vidIQ platformAccountId 29319780804322748. Audience US first, then UK/W. Europe, 13-34. English only. Faceless piano tutorials only (no explainers 01-17).
Source of truth lives in this repo (public). Always `git pull --rebase origin main` before writing and `git push origin main` after. Commit messages end with the two attribution lines given in the session. Missing metric is not zero.

## Files
- schedule.csv: queue (#,date,time (UTC+2),file,caption,hashtags). Dates are targets only; the Publisher posts by order, not by date.
- posted.csv: file,posted_utc,permalink,note. A file listed here is NEVER posted again. Only the Publisher appends.
- qa.csv: file,qa_utc,verdict(PASS/FAIL/HOLD),score_viral,score_graphics,score_sound,notes. Only the Reviewer writes. A file with no PASS row is not postable.
- qa_fails.csv: file,fail_utc,cause,fixed_by. Reviewer appends one row per FAIL (a fixed file's qa rows get deleted, so this keeps the FAIL history; backfilled by Coach 12-27). tools/slot_check.py = Watcher slot check, tools/calibrate.py = Coach score-vs-views check.
- feedback.md: audience comments and Arminas' notes (append-only). Every agent reads it at START (after lessons) and acts on lines whose owner is its role; ANALYST turns new lines into briefs. Learn from it: a comment like "not even swinging it" is a rule, not noise. tools/pick_next.py = next candidates with the variety rule.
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

## Learning loop (every agent, every run)
1. START: read lessons/<YOUR ROLE>.md and the last 15 rows of kpis.csv. Apply them.
2. WORK: note how long each step took, what failed, what you had to redo, what was unclear.
3. END (before the final commit): (a) append ONE row to kpis.csv: date,role,run_utc,items_done,minutes,defects_or_retries,notes. Keep it honest and numeric. (b) update lessons/<ROLE>.md: add at most 3 dated run notes (what slowed you down, what broke, one concrete change to try next run), and delete or merge notes that are obsolete. If an earlier "try next run" worked, move it to Standing improvements; if it did not, delete it. (c) automate anything you did by hand twice: write a small script into tools/ (for example batch render, qa measurements, queue counters) and note it in the lessons file so the next run starts from it, not from scratch.
4. One experiment per week per role, written as "hypothesis / change / how to measure / result". Results go in lessons.
4b. FEEDBACK: after reading lessons, read the new lines of feedback.md; if a viewer comment or Arminas note touches your role, apply it this run and note the result in the status column or ops_log.md.
5. COACH (weekly, Sunday) audits kpis.csv, qa.csv vs real performance, ops_log.md and rewrites the lessons files. Agents never edit each other's lessons file; they leave a note in ops_log.md.

## KPIs per role (what "better" means)
- PRODUCER: minutes per finished reel (down), Reviewer FAIL rate (down), share of new reels from winning formats (up).
- REVIEWER: minutes per reel (down), calibration: do PASS reels with high scores really get above-median views? (up), false PASS found later by humans or low retention (down).
- PUBLISHER: posts on time with permalink (100%), minutes from start to PUBLISHED (down), zero double posts.
- WATCHER: repairs needed per week (down), problems found before Arminas notices (up).
- ANALYST: share of briefs whose reels beat the account median (up), forecasts of best slot/type that held up (up).
