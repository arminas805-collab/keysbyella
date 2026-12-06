# Keys by Ella: monthly plan, 7 Dec 2026 to 6 Jan 2027

Written 2026-12-06. Based on the 24-reel dataset (11-23 to 12-05), the research notes in `research.md`, and the new render engine in `tools/`.

## 1. What the data says (and what this plan does about it)

| Finding | Evidence | Plan response |
|---|---|---|
| Output drives reach | Reach 2-4K/day while posting, 17-28/day during the 11-29 to 12-05 gap (queue empty) | Never let the queue run dry: keep at least 3 days rendered ahead, render weekly |
| Chord, jazz and "famous title" hooks win | Medians: jazz 1,372, chord 1,339, Christmas 1,210, falling-note 929, explainers 350 | 55% chord/jazz loops, 35% melody (carols, classical), 10% experiments |
| Saves and shares come from tutorials | Saves+shares per view 1.7-2.0% vs 0.6% for explainers | Every reel says "save it"; no explainers |
| "Easy / beginner" hooks lose, title-first hooks win | Twinkle 462, Silent Night 300, Greensleeves 583; hooks naming the song or chord loop 1.3-1.9K | Hook = song or chord name + a surprise ("is just a scale", "but make it jazz") |
| Weak "oh, this got me thinking" hook | 73.5% skip rate on the 12-05 reel | Retire that hook; sound and title on screen at 0.0 s |
| Slot A looks weak | A median 395 vs B 1,349 / C 1,358 (n=6 each, only 6 posting days, mixed content) | Re-test with tutorial-only content; decision on 12-17 |
| Top small-account outliers | Falling-note tutorials of current songs, "simplified" or "easy" with the title as plain text, melody at 0.0 s | Same template, our own candy-colour look; PD songs and generic progressions only |

## 2. Cadence and slots

Keep the three daily runs (00:07, 10:07, 17:07 UTC = slots C, A, B). The posting task picks the lowest-numbered unposted tutorial file, alternates melody and chord formats, and puts Christmas first until 25 Dec. So **the file number is the queue order.**

- No two reels of the same song per day.
- Series carry a fixed look (this renderer) so viewers recognise the page: familiar song or chord plus a novel angle.
- 3 per day through 25 Dec (Christmas peak), then 2-3 per day depending on supply.

## 3. Four series (all rendered by `tools/`)

| Series | Format | Share | Examples |
|---|---|---|---|
| **Chord Loop** | 4-8 chord loop, blocks then rhythm then arpeggio, chord name pops on screen | 40% | sad vi-IV-I-V, royal road, Andalusian, Canon, campfire 3 chords, in different keys |
| **Carol Corner** | falling-note carol, right hand then both hands | 25% until 25 Dec, then New Year tunes | Joy to the World "is just a scale", Deck the Halls, Silent Night, Jingle Bells |
| **Jazz-ify it** | familiar tune with ii-V-I voicings | 10% | Jingle Bells jazz, later Greensleeves jazz, Twinkle jazz |
| **Classical in 30 s** | one recognisable minute of PD classical | 15% | Für Elise right hand, Bach Prelude in C, later Moonlight, Minuet in G |

The remaining 10% is for tests: one reel per week trying a new hook, a new colour of the same layout, or a pop-style progression.

## 4. Calendar

Status: **R** = rendered and in `schedule.csv`. The whole month is rendered: 94 reels, files 35-128, built by `tools/batch.py` from `tools/month.py`.

| Dates | Focus | Reels | Status |
|---|---|---|---|
| 7-13 Dec | Christmas week 1 plus first chord loops | 22 reels (files 35-56) | R |
| 14-17 Dec | Christmas peak ("play it tonight") | files 57-66, all `_xmas_`: Jingle Bells in G and F, Silent Night in G and F, Deck the Halls in G, Joy to the World in G, christmas jazz in C, F, G, Bb | R |
| 17 Dec - 6 Jan | Chord loops, classic tunes, New Year | files 67-128: pop loop, saddest 4, 50s loop, royal road, Andalusian, Canon, 3 folk chords, jazz ii-V-I, minor jazz, dreamy loop, rock loop and 12-bar blues in 3-6 keys each, plus 10 tunes (Ode to Joy x2, Twinkle x2, Mary, Happy Birthday, London Bridge, Frere Jacques, Beethoven 5th, Toccata motif) | R |
| 21-25 Dec | Christmas Eve / Day | files 84, 86, 88, 90 (christmas jazz in Eb and A, dreamy loop in C and G with christmas hooks) land on 21-24 Dec in file order | R |
| 28 Dec - 6 Jan | New Year | chord loops from file 82 on use "new year, new skill" hooks (pop, 50s, folk, rock, dreamy, royal loops) | R |

Order = file number. The posting task takes `_xmas_` files first until 25 Dec, so files 57-66 go out 14-17 Dec and the rest follow in number order. Nothing at all was rendered for carols whose notes were not verified (Hark the Herald, O Come All Ye Faithful, First Noel, Away in a Manger, O Christmas Tree, We Wish You, Auld Lang Syne, Carol of the Bells).

## 5. Checkpoints and rules

| Date | Check | Rule |
|---|---|---|
| 8 Dec | Did the three daily runs publish new files? | If a run reports "queue empty", render the next batch the same day |
| 10 Dec | First data on the new look | Compare views, skip rate and saves+shares/view with the 24-reel baseline (median 1,339, skip about 53%) |
| 13 Dec | Queue check | At least 3 days (9 reels) rendered ahead |
| 17 Dec | Slot A re-check (daily task step 6) | Needs 4+ reels per slot over 10+ days of tutorial-only posting. If A is still under 60% of the best slot median, move A by at most 2 hours (10:07 to 12:07 UTC) |
| 20 Dec | Winners | Anything at or above 2x median (about 2,700 views) gets 3 follow-ups in the same format within 48 h |
| 24 Dec | Last Christmas posts | Drop Christmas priority from 25 Dec (the posting task already does) |
| 31 Dec | Month review | Type ranking, series ranking, hook ranking, keep/cut list |
| 6 Jan | Next monthly plan | Roll forward |

Scale rule: a series gets more slots when its median is above the account median for 5+ reels. Cut rule: a series is paused when two consecutive reels are in the bottom quartile and its skip rate is above 60%.

## 6. Supply (month fully rendered; use this to extend)

- Chord loops: `tools/library.py` and `tools/variants.py` render any progression in any key. New progressions to add: I-V-vi-IV in C/G/D, 12-bar blues, 50s I-vi-IV-V, Heart and Soul loop, minor ii-V-i, sus-chord "dreamy loop".
- Melodies: each tune is one text line (for example `E4:1 E4:1 E4:2`). Tunes that are certain and already rendered or ready: Jingle Bells, Silent Night, Joy to the World (first phrase), Deck the Halls (4 bars), Für Elise (first 20 s), Bach Prelude in C (4 bars), Ode to Joy. **Every other carol should be written and checked by Arminas before rendering.** A wrong note on a "real pianist" page costs more than a missing reel.
- Weekly routine: each Sunday render the next 21 reels (about 45 min of compute), commit them, update `schedule.csv`.

## 7. Risks

1. Audio is synthesised (physical model plus soundboard and room model), tuned by spectrum analysis, not auditioned by ear. Listen to two reels before the first batch runs a full week.
2. Melody accuracy for tunes outside the certain list (see above).
3. Recording and composition rights: only PD melodies and generic progressions; no pop song audio.
4. Three runs a day on 22 reels last about a week; supply is the main risk, not ideas.
5. Instagram analytics calls cost 5 credits each; the posting task makes one per run. At 3 runs a day that is 15 credits a day against 150 a month, so the credit balance (135 on 12-06) may run out around 12-15 Dec. Consider a free duplicate check.
