# PRODUCER lessons (read at start, update at end of every run)
Rules here override the task prompt wherever they conflict, except safety rules (no paid vidIQ calls in PUBLISHER, no copyrighted audio, one post per run, posted.csv is the truth).
Keep this file under 60 lines: merge and delete old items, keep only what still helps. Newest insight at the top.

## Standing improvements (the COACH promotes proven items here)
- tools/briefs.py: add a @song with make()/steps() (sections = caption, RH, LH, bpm), add a row to ENTRIES, run `python3 tools/briefs.py` then `python3 tools/briefs.py schedule`. ~25 s per 20-28 s reel with 2 cores, loudnorm gives -13..-16 LUFS.

## Run notes (dated, short)
- 2026-12-15 first version: no history yet. Start measuring time and defects from the first run.
- 2026-12-15: queue order = file number, so a time-sensitive reel needs a free low number: move a later-dated file to a new high number (rename + schedule row) instead of appending at the end. Try next run: check the number a new reel would post at (simulate order) before naming it.
- 2026-12-15: hook popped in at half size on frame 0; fixed with song['static_hook'] (set by briefs.make). Try next run: apply to all new renders.
- 2026-12-15: briefs can contain wrong notes (brief 46); verify melody from the parsed note list, not the brief.
- 2026-12-15 COACH: buffer fine (83 unposted) but postable is only 14: do not render more until Reviewer catches up, unless a brief asks for a time-sensitive reel.
