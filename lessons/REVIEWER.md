# REVIEWER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- (none yet)

## Run notes (dated, short)
- 2026-12-15 run1: ~14 min for 15 reels. Slowest: writing the measure script and viewing frames one reel at a time. Now tools/qa_measure.py (json per reel + 5 thumbnails in $QA_OUT) and 5-frame montages stacked 3 per image (ffmpeg hstack/vstack): start from those. Caption/hook mismatch appears after renames; compare schedule caption with on-screen hook. Chroma/peak key check is coarse below 150 Hz; use chroma of first 3 s. Try next run: only review files without qa row first, cap montage view to 3 reels per image.
- 2026-12-15 COACH: 14 postable vs 3 posts/day = under 5 days of buffer, 69 unreviewed. Review the lowest-numbered unreviewed files first, 15+ per run (low numbers post first); 131-133 (new, short) and 92 still have no QA row. Use tools/queue_count.py to list them.
