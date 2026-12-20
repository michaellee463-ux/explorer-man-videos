# Build QC report (step A) — "The Three-Body Problem: 1,000 Copies, 1,000 Futures" (Short, no voice, 2026-12-19)

**Result: ready for the independent fact-check.** Every build check below passed. This is the builder's own check; the independent fact-check has not been done yet. Nothing has been posted or scheduled, the topic is still in the queue, and posted.md is untouched.

Measured values come from `build/qc.py` → `qc_measure.json` (run on the finished mp4) and `compute.py` → `compute_output.txt`.

## File
| Check | Measured | Rule | Result |
|---|---|---|---|
| Length (ffprobe) | 66.5 s (video 66.5, audio 66.5) | 61.0–75.0 s | Pass |
| Picture | 1080x1920, 30 fps, 1,995 frames, H.264 High, yuv420p, BT.709 tagged (matrix, primaries, transfer; limited range), 5.5 Mbit/s | vertical 1080x1920 | Pass |
| Sound | AAC, 48 kHz, stereo; −16.0 LUFS integrated, true peak −2.0 dBFS, loudness range 4.6 LU | audible on a phone, no clipping | Pass |
| Size | 47,043,795 bytes (47.0 MB) | under GitHub's 100 MB | Pass |
| Thumbnail | `thumbnail.jpg`, 1080x1920 JPEG, 308,558 bytes; copied to `thumbnails/shorts/three-body-problem.jpg` | 1080x1920 JPEG | Pass |
| Frames rendered | 1,995 of 1,995 (Blender Cycles, CPU, emission only) | all | Pass |

## Hook, pacing and ending (frames pulled from the mp4 with ffmpeg and looked at)
| Check | What the file shows | Result |
|---|---|---|
| Frame 0 | "THE THREE-BODY PROBLEM" / "2 STARS: SOLVED." / "3 STARS: CHAOS." at full size (the two big lines are set at 106 and 110 px, white and gold on dark) over three glowing stars already mid-dance with trails and a dented grid. No fade-in, no logo. | Pass |
| 1.0 s | Same headline; the stars have moved (the orange star has swung up and round); the pill "WAIT FOR THE 1,000 COPIES" appears at 1.2 s. | Pass |
| Something new every 1.5–3 s | 18 cards in 66.5 s (one every 3.7 s on average); inside the longer cards something else changes: staged sub-lines (5.1, 8.8, 35.1, 64.0 s), force lines (11.4 s), the closest pass of the two heavy stars (21.4 s), the inset and meter (39.5–40 s), fast-forward (43.4 s), streaks forming (about 49 s), the reveal (52.0 s), the camera pull-back (54.5–62.5 s). | Pass |
| Mid-way tease | 34.2 s (51% in): "BUT MOST STARTS? CHAOS." then "watch 1,000 copies →". Also the hook pill. | Pass |
| Big reveal | 52.0 s (78% in): "SAME STARS. SAME LAWS. / 1,000 DIFFERENT FUTURES" as the streaks tear apart, with the only impact sound (the loudest half second of the mix starts at 52.0 s). | Pass |
| Share and comment | One share line ("send this to a sci-fi fan", 64.0 s) and one one-word question ("ORDER OR CHAOS? / COMMENT ONE WORD", 62.5 s). | Pass |
| Outro | None. The comment card sits over the single run, which flows straight into frame 0. | Pass |
| Loop | Last frame shows simulation time 27.958, frame 0 shows 28.0, same camera. Picture area (y 760–1440): mean difference last frame vs frame 0 = 5.2 out of 255, against 4.5 between frames 0 and 1 (ordinary motion). The sound loops too: the pad is cyclic and bell tails that pass the end are folded onto the start. | Pass |
| Edges | Headlines stay inside x 46–1034 (widest 989 px) and y 180–650; meter y 640–780; the action sits in y 800–1430; small print at y 1452 and 1496. The last 80 px of the widest small-print lines can sit under the app's right-hand buttons; nothing needed to follow the story is there. | Pass |

## On-screen text timing (replaces the narration checks: there is no voice)
| Card | Seconds | Words (all lines) | Words per second |
|---|---|---|---|
| 2 STARS: SOLVED. / 3 STARS: CHAOS. (+ pill at 1.2 s) | 3.4 | 14 | 4.1 (read again on every loop) |
| TWO STARS? SOLVED FOR 300+ YEARS (+ sub at 5.1 s) | 4.6 | 12 | 2.6 |
| NOW ADD ONE MORE STAR (+ sub) | 3.4 | 10 | 2.9 |
| JUST GRAVITY: EACH STAR PULLS ON THE OTHER TWO | 3.8 | 9 | 2.4 |
| THE THREE-BODY PROBLEM: PREDICT WHERE THEY GO | 3.8 | 7 | 1.8 |
| PROVEN BY 1890: NO GENERAL FORMULA | 4.4 | 6 | 1.4 |
| 1912: AN EXACT INFINITE SERIES… TOO SLOW TO EVER USE | 4.1 | 10 | 2.4 |
| SOME SPECIAL STARTS GIVE PERFECT LOOPS | 3.4 | 6 | 1.8 |
| ANNOUNCED DEC 2026: 10,059 NEW ONES (+ sub) | 3.3 | 10 | 3.0 |
| BUT MOST STARTS? CHAOS. (+ sub) | 2.8 | 8 | 2.9 |
| SAME 3 STARS 1,000 COPIES (+ sub) | 2.4 | 8 | 3.3 |
| EACH COPY: ONE STAR NUDGED BY LESS THAN 1 MILLIONTH OF THE TRIANGLE'S SIZE | 4.0 | 14 | 3.5 |
| FAST-FORWARD THEY MOVE AS ONE… | 4.1 | 5 | 1.2 |
| BUT THE TINY GAPS KEEP GROWING | 4.5 | 6 | 1.3 |
| SAME STARS. SAME LAWS. 1,000 DIFFERENT FUTURES | 4.2 | 7 | 1.7 |
| THAT'S CHAOS: A TINY NUDGE CHANGES EVERYTHING | 3.4 | 7 | 2.1 |
| THE USUAL ENDING: ONE STAR GETS THROWN OUT | 2.9 | 8 | 2.8 |
| ORDER OR CHAOS? COMMENT ONE WORD (+ sub at 64.0 s) | 4.0 | 12 | 3.0 |

- Every card stays up at least 2.4 s; none asks for more than 3.5 words per second except the hook (4.1, and it is the frame the loop returns to).
- Headline fonts: 94–124 px on every card except two long lines ("OF THE TRIANGLE'S SIZE" 78 px, "CHANGES EVERYTHING" 82 px); the small cyan lines 54 px (40 px on the nudge card); small print 25–29 px with a dark outline. Small print carries sources and labels only.
- Cards cut in within 0.12 s (the hook card has no fade at all); sub-lines fade in over 0.25 s.

## Sound (no voice; checked on the audio of the finished mp4)
- Layers: a quiet cyclic pad, bells placed by the simulation (17 for the single run, 4 for the two stars, 8 for the figure-eight, 2,301 soft ones for 60 of the 1,000 copies), a reverb on the bells, and ONE impact at 52.0 s (`build/mix_info.json`).
- **No whoosh, swoosh, swish, riser or transition effect: 0 in the mix.** The sound is synthesised in `build/audio.py`, which contains no noise sweep and no upward glide; the one pitch glide is the impact's, and it falls (66 → 36 Hz). Measured on the final file: in no half second does more than 0.001% of the energy sit above 4 kHz (a whoosh is broadband noise), the spectral centroid stays between 57 and 811 Hz, and its longest unbroken climb lasts 0.75 s (bell onsets), where a riser would climb for seconds. A spectrogram of the mix shows only level lines (tones) and one vertical line (the impact).
- Loudest half second: 52.0–52.5 s (−8.3 dBFS RMS); quietest: −26.2 dBFS RMS (the pad alone while the 1,000 copies sit at rest).

## Accuracy and honesty checks
| Check | Result |
|---|---|
| Every position on screen comes from the simulation arrays, none placed by hand (`build/bl_render.py` reads them through `build/simdata.py`) | Pass |
| Three-star run converged: two 80-bit runs (tolerances 1e-17 and 1e-15) differ by 1.3e-7 at t = 40, 1.4e-3 at t = 60 and 1.3e-2 at t = 66; a pixel is 0.006–0.018 units; energy drift 6.5e-11 | Pass |
| Reproduces the published run: closest pass of the two heavy stars 0.0004 units at t = 15.830; lightest star thrown out near t = 60 | Pass |
| Two-star scene: exact formula vs a numerical run agree to 1e-6 units over 2.95 periods | Pass |
| Figure-eight: period 6.3259, returns to its start within 1.6e-9; star 2 follows star 1 a third of a period behind | Pass |
| Nudges: biggest 9.988e-7 units = 3.3e-7 of the triangle's shortest side: "less than 1 millionth of the triangle's size" | Pass |
| Inset: the 1,000 start points go through the same camera maths at exactly ×1,000,000 (147.4 × 97.6 px half-axes for the 1e-6 disc) | Pass |
| Meter: true biggest distance between any two copies of the same star, over the triangle's longest side; below 1 thousandth for the whole "move as one" card (passes it at video 47.67 s, card ends 47.5 s) | Pass |
| "so far in this run: 150+ of the 1,000 copies have thrown a star out": counted on every frame the card is shown, 160–199 by the main test (160–201 and 164–222 by two cross-checks), so the floor holds on every frame; 200 at the end of the run (203 and 209 by the cross-checks) | Pass |
| The compositor's camera maths equals Blender's own projection: worst difference 0.001 px over every 7th frame | Pass |
| Labels on screen all the time: simulation, star sizes and grid dents not to scale; copies do not pull on each other; the two-star scene is the exact formula | Pass |
| No real distances, years or star names are claimed; no "space-time" wording for the grid | Pass |
| Every on-screen claim has ≥2 sources opened Dec 19, 2026 (`facts.md`); derived numbers in `compute_output.txt` | Pass |

## Known limits (stated, not hidden)
- Only about a fifth of the copies have thrown a star out when the clip ends; the card's small print gives the measured floor for this run (150+ of 1,000 while it is on screen).
- "PROVEN BY 1890" follows the publication of Poincaré's memoir; some reviews cite his 1892 book for the same theorem.
- The grid's dents are a softened drawing of the gravitational potential and say nothing about real depth or about relativity.
- Colours, sizes and glow are art direction; the three colours only tell the stars apart.

## Fix rounds
- Round 1 (during the render): the fast-forward start was moved later, to 43.4 s, so the "1 MILLIONTH" card stays up for 4.0 s; the render workers were restarted with the new timing and the sound was regenerated. Checked afterwards: the simulation time stored with each of the 1,995 rendered frames equals the final timeline's (0 mismatches).
- Round 2 (after the first full build, before the push): the small print on the "THROWN OUT" card said "200+ of the 1,000 copies", which is only true at the very end of the run; while the card is on screen the count runs from 160 to 199. It now says "150+", a floor checked on every frame the card is shown (`build/ens_stats.py`, `compute_output.txt` §6). Only the last of the eight picture segments was re-composited (no re-render, same sound); frames pulled from the old and new mp4 at 0, 1, 10, 25, 40, 52.2, 58, 62.6, 64 and 66.4 s are identical, and the only visible change between 59.6 and 62.5 s is that line of small print. `build/qc.py` was run again on the new file: every measured value is unchanged except the file size.
