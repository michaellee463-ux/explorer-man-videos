# Build QC report (step A) — "How Many Stars, Galaxies… and UNIVERSES Are There?" (Short, 2026-12-07)

**Result: ready for the independent fact-check.** Every build check below passed. This is the builder's own check; the independent fact-check has not been done yet (that step writes `check_report.md`). Nothing has been posted or scheduled.

## File
| Check | Measured | Rule | Result |
|---|---|---|---|
| Length (ffprobe) | 67.97 s (67.966667) | 61.0–75.0 s | Pass |
| Picture | 1080x1920, 30 fps, 2039 frames, H.264 High, yuv420p, BT.709 tagged | vertical 1080x1920 | Pass |
| Sound | AAC, 48 kHz, mono, 67.966 s; −16.4 LUFS, true peak −0.6 dBFS | audible on a phone, no clipping | Pass |
| Size | 48,970,561 bytes (49.0 MB) | under GitHub's 100 MB | Pass |
| Thumbnail | `thumbnail.jpg`, 1080x1920 JPEG, 499,190 bytes; copied to `thumbnails/shorts/how-many-stars-galaxies-universes.jpg` | 1080x1920 JPEG | Pass |

## Hook, pacing and ending (frames pulled from the mp4 with ffmpeg and looked at)
| Check | What the file shows | Result |
|---|---|---|
| Frame 0 | EVERY DOT / = A GALAXY at 136 px over the field of 10,000 drawn galaxies, with the label "illustration of Hubble's Ultra Deep Field · 10,000 galaxies drawn" and the strip of four "?" rows. No fade-in. | Pass |
| 1.0 s | Two gold rings on galaxies (A GALAXY, ALSO A GALAXY), the third landing. First movement at 0.28 s. | Pass |
| Hook in the first second | First word starts at 0.06 s; the hook line ends at 1.96 s; all three questions are on screen by 4.7 s. | Pass |
| Something new every 1.5–3 s | Each of the 22 lines changes the picture; the four lines longer than 4 s (gaia, patch, bubble, evidence) change again part-way through. | Pass |
| Mid-way tease | 26.34 s (39% in): "And the last number in this video? Nobody knows it." | Pass |
| Big reveal | 44.01 s (65% in): the septillion is written out, with the only sound effect. The tease pays off at 61.25 s (90% in): "1 …THAT WE KNOW OF". | Pass |
| Share and comment | Share line at 63.09 s; one-word question at 65.63 s (ONE OR MANY? / COMMENT ONE WORD). | Pass |
| Outro | None. The video ends 0.51 s after the last word. | Pass |
| Loop | Last frame vs frame 0, picture area: mean difference 2.45 out of 255. Same deep-field framing, so the loop has no jump in the picture. | Pass |
| Bottom and right edges | Nothing important below y = 1530 or right of x = 940 in the strip rows (app buttons and captions sit there). | Pass |

## Narration (checked in code on the final mp4: `build/voice_check.py` → `voice_check.txt`)
- 22 lines, 203 spoken words, am_puck at speed 1.03, numbers written as words.
- 0 lines flagged. No clip is cut, shortened or overlapped.
- Only silence was removed from the raw voice output: the loudest removed sample is 0.0039 (the threshold is 0.004).
- Every line's last 0.4 s of speech is present in the mp4's audio track (correlation 0.93–1.00).
- The last word ends at 67.45 s. The video ends at 67.97 s.
- Silence between lines, measured from the last audible sample to the next: 0.35–0.5 s; 0.6 s after the hook; 0.7 s after the septillion; 0.65 s after the final answer.
- Pronunciation pass with `phonemes()` on all lines; one lexicon fix ("multiverse"), committed in `tools/voice.py`.
- Limit: no speech-recognition tool is installed, so the spoken words were not transcribed. The check rests on the phoneme strings sent to the voice and on the audio being present.

## Sound
Narration, a quiet music bed (about 23 dB under the voice peaks), and one low impact at 44.01 s. No whoosh, swoosh, riser or transition sound exists in `build/audio.py` (`mix_info.json`: whoosh_or_transition_effects = 0).

## Drawings that claim a scale (measured in frames of the mp4, or asserted in code)
| Drawing | Measured | Should be | Result |
|---|---|---|---|
| Hubble patch vs full Moon (32.43 s) | Moon disc 558 px wide at the threshold used (drawn at 560); patch outline 63 px outside edge = 56 px square plus its line | patch = 1/10 of the Moon's width | Pass |
| Row of ten patches | 561 px, from x = 190 to 750; the Moon spans x = 191 to 748 | ten patches = one Moon width | Pass |
| 200 billion vs 2 trillion bars (42.3 s) | 80 px and 800 px | 1 : 10 | Pass |
| Deep field | 10,000 galaxy sprites (assert in `build/prep.py`) | "10,000 galaxies drawn" | Pass |
| Night sky | 4,548 stars (`build/prep.py`) | "4,548 STARS DRAWN" | Pass |
| 1-in-100 grid | 100 dots, 1 lit | roughly 1% | Pass |
| Septillion | 1 followed by 24 zeros in three rows; counter ends at ZEROS: 24 | 10^24 | Pass |
| Counters | STARS MAPPED ends at 2,000,000,000; GALAXIES IN THE PATCH ends at ≈10,000; COUNTED SO FAR adds 1 per real second; PATCHES IN VIEW equals the tiles drawn | match the spoken numbers | Pass |

Labeled as illustrations on screen: the deep field, the night sky, the Milky Way from outside ("nobody has seen our galaxy from outside"), the view from inside the disk, the Gaia map, the Moon, the repeated-patch sky, the observable-universe ball ("not to scale") and the multiverse bubbles ("IDEA · NOT OBSERVED · ARTIST'S CONCEPT", up for as long as other universes are visible).

## Copy
| Item | Measured | Rule | Result |
|---|---|---|---|
| Title | 53 characters | no reveal in the title | Pass |
| YouTube description | 2838 characters; ends with the comment question, then the hashtags | says what is to scale and what is illustration | Pass |
| Hashtags | 10, with #shorts | 8–10 | Pass |
| TikTok caption | 411 characters, 10 hashtags, no #shorts | under 2,200 | Pass |
| Instagram caption | 401 characters, 10 hashtags, no #shorts | under 2,200, at most 20 hashtags | Pass |
| Pinned comment | "One universe, or MANY? One word 👇" | one line, one-word answer | Pass |

## Rounds
One fix round after the first full render: the Gaia caption now says "illustration", the lower bar label reads "Hubble's deep counts, scaled up", and the mix is 4 dB louder. Before that, layout problems were fixed on still previews, not on re-renders.

## Limits to know about
- The real Hubble Ultra Deep Field photo could not be downloaded here (the image hosts are blocked in this workspace), so the deep field is an illustration and says so. The hook says "here", not "in this photo".
- The Moon is a simple Blender illustration, labeled as one.
- The spoken words were not transcribed (see Narration).
