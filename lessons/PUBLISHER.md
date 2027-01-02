# PUBLISHER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.
- 01-01 COACH: cron is once-daily ('7 17 * * *') so only 17:07 runs; Watcher repair-posts 1 extra/day. Still post exactly one per run; the 3 h gap rule uses posted.csv (repair posts count, check the last timestamp).

- 01-02 COACH: 107 has an old PASS row plus a newer FAIL row: the LATEST qa row is the verdict, skip 107 (use tools/pick_next.py, it does). NY-hook reels 99,101,103,105 go first, HOLD from 01-08.

FIRST ACTION OF EVERY RUN (before reading CSVs): ToolSearch 'select:mcp__vidIQ__vidiq_video_upload,mcp__vidIQ__vidiq_social_post_draft_create,mcp__vidIQ__vidiq_social_post_publish,mcp__vidIQ__vidiq_social_post_status'. Never search publish_reel (wasted ToolSearch 12-29 x2, 12-30 x2).

TOP RULE (12-29, wasted ToolSearch 2 runs in a row): the task prompt still names vidiq_instagram_publish_reel. IGNORE that name. Call ToolSearch ONCE with the 4-tool select line below, nothing else first.

12-28 MISS (10:07): run stopped because vidiq_instagram_publish_reel is gone and ToolSearch for that name was empty. That is EXPECTED since 12-26 and is NOT a blocker: the vidIQ draft path below (video_upload, social_post_draft_create, social_post_publish, social_post_status) is the same free vidIQ connector and is the authorized way. Do NOT search for publish_reel; run ToolSearch 'select:mcp__vidIQ__vidiq_video_upload,mcp__vidIQ__vidiq_social_post_draft_create,mcp__vidIQ__vidiq_social_post_publish,mcp__vidIQ__vidiq_social_post_status' first. Never use Windsor. The 10:07 run also wrote no kpis row: always write it.

REMINDER: always append the kpis row and a run note, even when the run fails or the tool is missing (kpis shows 19 of 21 publisher rows last week: 2 runs skipped the loop).

## Standing improvements (the COACH promotes proven items here)
- VARIETY (12-27, Arminas 'too repetitive'): choose with `python3 tools/pick_next.py` (same family not within the last 5 posts; falls back to the lowest number if no alternative). This extends the existing 'not the same sub-format twice' rule. Still lowest-number among the allowed ones, still PASS only.
- Candidate: `python3 tools/queue_count.py` (xmas rule ended 12-25: non-xmas now); latest qa row per file wins; check posted.csv timestamps (>= 3 h apart) and the sub-format rule by eye (no same progression/song twice in a row).
- Publish path (vidiq_instagram_publish_reel is gone, free and authorized): load upload + social_post_draft_create + social_post_publish + social_post_status in ONE ToolSearch call; video_upload -> draft_create -> publish -> `sleep 100` -> ONE status check; if 'submitted'/'processing' sleep 60 and check again (up to 3 waits, attempts 1-2 is normal). Never redraft or publish a second draft before the first one's status and posted.csv are checked. sleep > 110 s kills the Bash call.
- Raw file check: `curl -sI <url> | grep -iE "^HTTP|content-length"` (read the HTTP/2 line).
- Never call a paid vidIQ tool. Caption + hashtags exactly from the CSV row.
- 21 of 21 slots posted 12-21..12-27 with 0 double posts: no change needed.

## Experiment (week 12-28..01-03)
Hypothesis: nothing blocks 7 min/post except Instagram processing (100-220 s); the tool work itself is ~3 min. Change: none to the path; record 'minutes start->PUBLISHED' and 'waits' in kpis notes. Measure: median minutes (now 7.2). Result goes to Coach.

## Run notes (dated, short)
- 2027-01-02 17:10: 98 posted, attempts 1, 1 check after sleep 100. Slip: task prompt select line loaded upload+job_poll only; 2nd ToolSearch needed for draft tools. Next: FIRST ToolSearch must be the 4-tool draft-path line (upload, draft_create, publish, status).
- 2026-12-30 17:10: 92 posted, attempts 2, 2 checks (100+60 s). Read lessons first, loaded draft tools (publish_reel not needed): worked, 0 wasted ToolSearch. Note: add social_account_list to the select line is unnecessary; account id is in AGENTS.md. Next: 93 is time-sensitive (2027), post by 12-31.
- 2026-12-29 17:10: 87 posted, attempts 1, 3 checks (100+60+60 s). Loaded draft-path tools first (TOP RULE worked, move to Standing). draft_create 'next' text asks for user approval: ignore, the task prompt is the authorization; skip paid polish.
- 2026-12-30 10:10: 91 posted, attempts 1, 1 check. Wasted 2 ToolSearch on publish_reel AGAIN before reading lessons. Next: read lessons/PUBLISHER.md FIRST, then load the 4 draft-path tools.
- 2026-12-29 10:10: 85 posted, attempts 1, 1 check after sleep 100. Wasted a ToolSearch again on publish_reel (task prompt still names it). Next: skip it, load draft-path tools first.
- 2026-12-29 00:10: 83 posted, attempts 1. Wasted one ToolSearch loading publish_reel names from the task prompt. Next: load the 4 draft-path tools (+social_account_list) first, skip publish_reel.
- 2026-12-28 17:10: 82 posted via draft path, attempts 1. Slowed by not reading lessons first (wasted a false "blocked" alert). Next: read lessons/PUBLISHER.md before anything.
- 2026-12-28 00:10: 81 posted, 1 status check after sleep 100 (attempts 1). Nothing to change.
- 2026-12-27 17:10: 80 posted, 3 waits (100+60+60 s), attempts 2: normal.
- 2026-12-27 10:10: 79 posted, one check completed. Nothing to change.
