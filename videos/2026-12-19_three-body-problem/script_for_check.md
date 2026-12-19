# Script and storyboard for the fact-check — "The Three-Body Problem: 1,000 Copies, 1,000 Futures" (Short, 2026-12-19)

**No voice in this video** (Michael's request in the topic queue: "No voice over just sound effects"). Everything a viewer is told is on-screen text. This file lists every word shown, when, over which picture, and which claim in `facts.md` it rests on. Length 66.5 s (1,995 frames, 30 fps), 1080x1920.

Timeline source of truth: `build/tl.py` (cards, scene times, camera, simulation-time mapping). Numbers: `compute.py` → `compute_output.txt`.

## Text cards (top of frame: small cyan line, then one or two huge lines; small grey print near the bottom)

| # | Video time | Small cyan line | Big lines | Sub line / pill | Small print (bottom) | Picture | facts.md |
|---|---|---|---|---|---|---|---|
| 1 | 0.0–3.4 | THE THREE-BODY PROBLEM | 2 STARS: SOLVED. / 3 STARS: CHAOS. | pill from 1.2 s: WAIT FOR THE 1,000 COPIES | — | three stars mid-dance with long trails (the 3-4-5 run at sim t = 28.0–32.2) | 1, 7 |
| 2 | 3.4–8.0 | TWO STARS? | SOLVED / FOR 300+ YEARS | from 5.1 s: Newton's Principia, 1687: two ellipses, forever | drawn from the exact formula (Kepler ellipses) · masses 4 and 5 | two stars on their two ellipses, 1.75 orbits | 1 |
| 3 | 8.0–11.4 | NOW | ADD ONE / MORE STAR | from 8.8 s: 3 stars, released from rest | — | the 3-4-5 triangle at rest for 0.7 s, then the run starts (1.25 time units per second) | 8 |
| 4 | 11.4–15.2 | JUST GRAVITY: | EACH STAR PULLS / ON THE OTHER TWO | — | — | same run; three thin lines join the stars, brighter where the real pull m₁m₂/d² is stronger | 2 |
| 5 | 15.2–19.0 | THE THREE-BODY PROBLEM: | PREDICT WHERE / THEY GO | — | — | same run | 2 |
| 6 | 19.0–23.4 | PROVEN BY 1890: | NO GENERAL / FORMULA | — | no closed-form solution that fits every start · Bruns 1887, Poincaré 1890 | same run; the two heavy stars' closest pass happens at 21.4 s | 3 |
| 7 | 23.4–27.5 | 1912: AN EXACT INFINITE SERIES… | TOO SLOW / TO EVER USE | — | Sundman's series: exact for nearly every start, but it converges far too slowly | same run (to sim t = 23.5) | 4 |
| 8 | 27.5–30.9 | SOME SPECIAL STARTS GIVE | PERFECT / LOOPS | — | the figure-eight · found 1993 (Moore) · proven 2000 (Chenciner & Montgomery) | three equal stars chasing each other round one figure-eight | 5 |
| 9 | 30.9–34.2 | ANNOUNCED DEC 2026: | 10,059 / NEW ONES | repeating orbits, in 3D | Li & Liao · Science China Physics, Mechanics & Astronomy · preprint Aug 2025 | figure-eight continues | 6 |
| 10 | 34.2–37.0 | BUT MOST STARTS? | CHAOS. | from 35.1 s: watch 1,000 copies → | — | figure-eight continues (mid-way tease) | 7 |
| 11 | 37.0–39.4 | SAME 3 STARS | 1,000 / COPIES | all stacked together | — | the triangle at rest again (1,000 runs drawn on top of each other) | 9 |
| 12 | 39.4–43.4 | EACH COPY: ONE STAR NUDGED BY LESS THAN | 1 MILLIONTH / OF THE TRIANGLE'S SIZE | gap meter appears; inset "ZOOM ×1,000,000 · where the orange star starts in each copy" | every copy simulated on its own · copies do not pull on each other | still at rest; the inset shows the 1,000 start points through the same camera, magnified exactly a million times | 9, 13 |
| 13 | 43.4–47.5 | FAST-FORWARD | THEY MOVE / AS ONE… | — | (same label) | sim t 0 → 40 at 9.8 time units per second; the meter creeps from below "1 millionth" to just under "1 thousandth" | 10 |
| 14 | 47.5–52.0 | BUT THE TINY GAPS | KEEP / GROWING | — | (same label) | sim t 40 → 56; each star smears into a streak of 1,000 points | 10 |
| 15 | 52.0–56.2 | SAME STARS. SAME LAWS. | 1,000 / DIFFERENT FUTURES | — | (same label) | THE REVEAL (78% in): sim t 56 → 60, the streaks tear apart; the one low impact sound | 11 |
| 16 | 56.2–59.6 | THAT'S CHAOS: | A TINY NUDGE / CHANGES EVERYTHING | — | (same label) | camera pulls back; copies fly apart | 11 |
| 17 | 59.6–62.5 | THE USUAL ENDING: | ONE STAR GETS / THROWN OUT | — | so far in this run: 150+ of the 1,000 copies have thrown a star out | sim t 63.2 → 66; singles streak away from pairs | 12 |
| 18 | 62.5–66.5 | ORDER OR CHAOS? | COMMENT / ONE WORD | from 64.0 s: send this to a sci-fi fan + ▼ | — | back to the single run (sim t 23 → 28), which flows into frame 0: seamless loop | — |

Always on screen near the bottom (y ≈ 1496): "real Newtonian gravity simulation · star sizes & grid dents not to scale" (two-star scene: "exact Newtonian orbits · star sizes & grid dents not to scale"; from 39.4 s to 62.5 s: "every copy simulated on its own · copies do not pull on each other").

Gap meter (39.4–62.5 s): title "BIGGEST GAP BETWEEN COPIES", ticks "1 MILLIONTH", "1 THOUSANDTH", "WHOLE TRIANGLE", read-out "SIM TIME". It shows the biggest distance between any two copies of the same star, divided by the triangle's longest side, on a log scale.

## Sound (no voice; `build/audio.py`, counts in `build/mix_info.json`)
- A quiet pad: four slow chords that cycle, so the end leads back into the start.
- Soft bell tones placed by the simulation: one bell each time two stars swing closest past each other (pitch = which pair, loudness = how close). Two stars: a calm pair of notes at each closest approach. Figure-eight: a steady three-note pattern (a star crosses the centre every third of a period).
- The same bells for 60 of the 1,000 copies: they ring as one while the copies agree and scatter into a shimmer when the futures split.
- ONE low impact, at the reveal (52.0 s): a short drum-like hit whose pitch falls.
- No whoosh, swoosh, swish, riser or transition effect anywhere: nothing in the mix sweeps noise or glides upward (counted in code: 0).

## Viral-critic pass (done before the build; what changed)
1. *Frame 1 must carry the idea, not a title.* → Opens on "2 STARS: SOLVED. / 3 STARS: CHAOS." over the stars already mid-dance; no fade-in, no logo. The pill "WAIT FOR THE 1,000 COPIES" opens the loop that the reveal closes.
2. *No voice means reading load is the risk.* → Every card is one idea, 1.2–3.5 words per second (hook 4.1, read again on the loop); the densest card (the nudge) was lengthened to 4.0 s by shortening the fast-forward. Small print is never needed to follow the story.
3. *The history stretch (19–27 s) could sag.* → It plays over the first violent close pass of the real run (21.4 s), and each card is a clean blow: "NO GENERAL FORMULA", then "TOO SLOW TO EVER USE".
4. *"No solution" is the usual clickbait.* → Replaced by the honest pair: no general closed-form formula (proven by 1890), and the exact 1912 series that is too slow to use. The cut 10^8,000,000 figure had only one real source.
5. *Mid-way tease.* → 34.2 s (51%): "BUT MOST STARTS? CHAOS. · watch 1,000 copies →".
6. *The reveal must be seen, not said.* → 1,000 real runs; a ×1,000,000 inset proves how small the nudge is; a log meter shows the gap growing 36.7 million times; the reveal card lands at 52.0 s (78%) as the streaks tear apart, with the only impact sound.
7. *Honesty at the peak.* → "THE USUAL ENDING: ONE STAR GETS THROWN OUT" carries the measured count for this run (150+ of 1,000 so far: a floor that holds on every frame the card is shown), not a made-up "all of them".
8. *Share and comment.* → One share line ("send this to a sci-fi fan") and one one-word poll (ORDER / CHAOS), 4 s, then the picture loops into frame 0 with no outro.
9. *Fresh hook for the algorithm.* → The 10,059 new orbits were announced six days ago (Dec 13, 2026); "3 Body Problem" season 2 arrives Jan 14, so searches for the phrase are rising.

## For the checker: things worth a second look
- Card 3/6 dates: Poincaré's memoir was written for the 1889 prize and published in 1890; Musielak & Quarles cite his 1892 book for the non-integrability theorem. "PROVEN BY 1890" follows the memoir.
- Card 4: Sundman's theorem needs non-zero angular momentum ("nearly every start"); no term count is quoted.
- Card 9: "ANNOUNCED DEC 2026" is the journal's news release (Dec 13, 2026); the preprint is from Aug 2025 and the small print says so.
- Card 12: nudge ≤ 1e-6 length units; the triangle's sides are 3, 4 and 5 units, so "less than 1 millionth of the triangle's size" holds for any side.
- Card 17: the small print is a floor, checked on every frame the card is shown (160–199 copies by the main test while it is up; 200 at the end of the run). The first build said "200+", which was only true at the very end, so the card was corrected before the push (one segment re-composited, no re-render). Only about a fifth of the copies have thrown a star out when the clip ends; the general statement is from Stone & Leigh (Nature, 2019) and others, the count is from this run.
- The grid's dents are a softened drawing of the gravitational potential (an illustration, labelled "not to scale"); nothing on screen says space-time.
