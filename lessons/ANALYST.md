# ANALYST lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- CREDITS (12-29): FIRST call vidiq_daily_credits_claim (free, +20/day, resets 00:00 UTC), then vidiq_balance. >=10 -> the two paid calls (10 cr/day cap). So analytics is NOT blind: ignore "blind until 5 Jan" text. Saved JSON: use tool-results path with jq/python; reels have views, saves, shares, skipRate, durationSeconds, avgWatchedPct.
- LENGTH (12-29): <=30 s reels median 1,258 vs 353 (n=5 vs 23). Every brief must demand 14-22 s measured by ffprobe. Re-test after 5 Jan with more short reels.
- SLOTS (12-29): A 885, C 472, B 240 (n=9-10) but reversed vs 12-10; do not move a slot until the ranking holds 2 weeks or reels are length-matched.
- FEEDBACK (12-27, Arminas): read feedback.md every run. Turn each new line into a lesson + brief. Comments: on the first credit day (5 Jan) and then weekly (Mon) call vidiq_instagram_comment_list (5 cr) on the 3 newest reels with most reach (15 cr/week; budget 150/month: 5 analytics + 60 comments + reserve); append quotes to feedback.md. Until then only Arminas' pasted comments exist: say so, don't invent.
- REPETITION (12-27, Arminas): queue mix is pop-loop 5, canon 5, 50s 4, rock 4, blues 4 ... (`python3 tools/pick_next.py`). New briefs must be a NEW song or NEW technique (swing comping, walking bass, left-hand ostinato, rhythm patterns, famous melody in 3 steps), never a new key of an existing progression, until the queue family mix has no family above 3.
- Blind runs (only if the daily claim fails and balance <10): balance check + Windsor connector check only, no web search (12-18..12-27 searches were generic), reuse the last-known block. Cap 2 briefs/run, keep >=10 unrendered briefs ahead of Producer (held 7 runs, ~2 min each: proven).
- Blind runs: append ONE line to analytics.md ("12-28 blind, posted X, briefs N-M"), not the full repeated block (analytics.md is 566 lines, mostly copies).
- Timing of a briefed or dated reel: `python3 tools/queue_count.py --project <numbers>`.
- Brief evergreen only: new briefs land late January; year-specific hooks are done (all 15 NY/2027 reels post by ~01-10).
- Loop-ending test: keep 'again from the top' (152) as the one loop-end reel to compare after 5 Jan.
- If HEAD is detached, push with `git push origin HEAD:main`.

## 5 Jan playbook (credits renew to 150)
1. vidiq_balance. 2. ONE instagram_my_post_analytics (5 cr) on the first run with credits; save per-reel views to /tmp views.csv (file,views) and give it to the Coach. 3. Rank formats (progression/song/angle) by views vs median; judge pending experiments: 61 vs 55/60 (scene hook), 142 vs 140 (question hook), 152 vs 149 (loop end text), 156 (result-first hook).

## Experiment (week 12-28..01-03)
Hypothesis: with no data, briefs that copy the only proven winners (Fur Elise 3 steps 2,348 views, Pachelbel chords 1,885, 4 chords 1,608) beat novelty briefs. Change: 1 of the 2 daily briefs reuses a winner's structure (3 labelled steps on a famous tune or the canon/4-chord loop in a new key), the other stays free. Measure: after 5 Jan, views of those reels vs median. Source: own last-known data (12-10).

## Run notes (dated, short)
- 2027-01-02: ~7 min. Short reels (<=22 s) still unposted because queue is by number; left a note in next_briefs.md for the Publisher. Next run (01-03): briefs 114-117; after 5 Jan do the 5 Jan playbook (comments + rank formats), check 171-181 views.
- 2027-01-01: ~8 min. Slot rule literally met (B 36% of A, n>=9) but held: Publisher cron is once-daily so slot data is corrupted; check list_triggers Publisher cron BEFORE judging slots. Searches still titles-only: skip them next run. Next run: briefs 110-113, check 171-177 views once posted.
- 2026-12-31: ~7 min. tools/analyst_stats.py ran first try (now standing). Winners are 28-43 s so length is unproven; briefs 102-105 keep 16-22 s as an experiment. Next run: briefs 106-109, check 171-174 views (Brahms 4 notes etc., posted ~01-04).
- 2026-12-30: ~8 min. Wrote tools/analyst_stats.py (arg: saved post_analytics JSON; prints per-reel table, medians by slot/length/weekday). Next run: use it first; LENGTH effect weakened (<=30 s 890 n=4 vs 331; 4/8 winners 32-41 s), do not trim winner families. Search returns only titles: skip it unless balance allows verification.
- 2026-12-29: ~9 min with data. Slowed: python one-offs for slot/length stats. Next run: save them as tools/analyst_stats.py (read newest tool-results JSON path as arg).
- 2026-12-28: ~2 min, briefs 92-93 (new song + new technique). Next run: briefs 94-95, different songs/techniques (e.g. rhythm pattern, pedal technique, left-hand ostinato).
- 2026-12-27: ~2 min, briefs 90-91, cap held. Next run: same, one winner-structure brief.
- 2026-12-26: ~2 min; year hooks land late Jan, brief evergreen only.
