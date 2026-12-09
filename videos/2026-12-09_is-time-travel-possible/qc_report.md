# QC report — is-time-travel-possible.mp4 (Explorer Man long-form, 2026-12-09)

Result: PASS

| Check | Result |
|---|---|
| Resolution | 1920x1080 (16:9), h264 High, yuv420p, 30/1 fps |
| Color tags | matrix bt709, primaries bt709, transfer bt709, range tv |
| Length | 285.97 s = 4:45.97 (long-form target 3 to 6 minutes) |
| File size | 84.8 MB (GitHub limit 100 MB) |
| Audio | aac 48000 Hz, 1 ch; loudness I:         -16.6 LUFS; true peak Peak:       -1.0 dBFS |
| First frame (0.00 s) | mean brightness 50.7 / 255: the title is on screen from the first frame (no black lead-in) |
| Frame at 1.00 s | mean brightness 51.0 / 255 |
| Last frame | mean brightness 41.1 / 255 |
| Voice | Kokoro am_puck only (model files from the kokoro-onnx GitHub release), speed 1.02, first word at 0.09 s |
| Narration cut-off check | lines 33 flagged 0 | last word ends 284.70 s; last clip ends 284.88 s; video ends 285.97 s (1.27 s after the last word). No clip is cut, shortened or overlapped. (details: voice_check.txt) |
| Sound effects | one low impact at the 2.5-million-year reveal at 105.02 s. Whoosh / swoosh / swish / riser / transition effects: 0 (the mix is built in audio.py from three things only: the narration clips, a synthesized drone bed and that one impact) |
| Music bed | synthesized drone, -22.6 dB below the voice (RMS) |

## Maker's self-check (step A; the independent fact-check is a separate step)

**Length and format.** 4:46, 16:9, 1920x1080, 30 fps: inside the 3 to 6 minute long-form window. Chapters in copy.md use the measured line starts (0:14, 0:53, 2:05, 2:17, 2:48, 3:01, 3:18, 4:15).

**Sound.** Narration is Kokoro am_puck only. The mix is narration + a quiet synthesized drone + one low impact at 1:45 ("2.5 million years"). There is no whoosh, swoosh, swish, riser or transition sound anywhere: audio.py contains no such generator, and mix_info.json records 0.

**Narration never cut off.** voice_check.txt, measured on the final mp4: 33 lines, 0 flagged. Every line's last 0.4 s of speech is found in the mp4 audio (correlation 0.96 or better), clips never overlap, and the video runs 1.27 s past the last word. Kokoro was run with trim=False; only its noise floor (largest removed sample 0.006, under the 0.01 audibility threshold) was trimmed from clip ends so that pauses could be timed from audible speech (0.3 to 0.4 s between lines, 0.5 to 0.6 s after the hook and the reveal).

**Pronunciation.** phonemes.txt holds what the voice was given for all 33 lines. Checked by eye: Gödel = ɡˈɜːdəl, Kononenko = kˌɑːnənˈɛŋkoʊ, Andromeda, Hadron, "one g", GPS, all years and numbers (written as words). No lexicon change was needed.

**Honest hook.** "Into the future... yes. It's already been done" is supported by the 1971 clock flights, the ISS figures and facts.md A1. "Into the past? Einstein's equations don't forbid it. But there's a catch" is supported by B1, B2 and B4, and the video ends on "nobody knows if nature allows it". The thumbnail says FUTURE ✓ / PAST ?, which is the video's verdict.

**Numbers on screen (all in facts.md with sources, derived ones in compute.py).** 59 billionths of a second behind (small print: measured −59 ± 10 east, +273 ± 7 west); +38 millionths of a second per day (−7 and +45); ≈ 11 km a day (38 millionths of a second × c = 11.4 km; worded as distance measurements, not map position); ≈ 5 miles every second; ≈ 0.005 s per six months (0.0045); 1,111 days and ≈ 0.03 s (0.027); 99.999999% of light speed, 1 second = ≈ 2 hours (gamma 7,247); ≈ 29 years and 2.5 million years (28.6 and 2,500,002); 33 cm and 90 billionths of a second per 79 years (NIST); 1 millimeter (JILA 2022); curve labels 1.15×, 2.3×, 7.1× (gamma at 50%, 90%, 99%); dates 1949, 1971, 1974, 1988, 1991, 1992, 1994, 2009 (28 June), 2010, 2018, 2022, 2024, October 2026.

**Example numbers (labelled as such on screen).** The wormhole recipe's clocks (10 years, 1 year, so 9 years earlier) are illustrative, and the caption says so.

**To scale (measured in the final video, see scale_check.txt).** GPS diagram: ISS ring 1.05 to 1.06 Earth radii (drawn at 1.064), GPS ring 4.16 (drawn at 4.17); the Earth sprite is sized by its solid body. Ladder: the five rung markers sit at y = 910, 758, 734, 564 and 252 px, exactly log10 of their seconds at 31.1 px per factor of ten. Time-stretch curve: plotted from gamma = 1/sqrt(1 − v²). Everything else is labelled on screen as an illustration (wormhole, grid, flight path, station, tunnel, ship route "not to scale", black hole and star orbit, light cones, timeline, cylinder, strings, warp bubble, billiard diagram, time loop, invitation card with paraphrased wording).

**Where scientists disagree (said and shown).** Chronology protection is called a conjecture, "not proven"; the billiard-ball result is captioned "not a proof for every case"; the October 2026 paper is labelled "PREPRINT · NOT YET PEER REVIEWED"; the verdict on the past is "NOBODY KNOWS".

**Known limits.** The ISS model, ship and tunnel are simple Blender illustrations, not replicas. The GPS diagram draws one circle for six orbital planes. In the black-hole shot the star's orbit and color change are not to scale. The ISS ring sits about 5 px above the Earth sprite's limb glow at this scale.

**Fix rounds used: 1 of 2.** After the first full render the wormhole "tunnel" diagram was moved lower (its bright rim ran behind the headline) and two segments were re-rendered.

## Step C: fixes after the independent fact-check (fix round 1 of 2)

The independent fact-check (`check_report.md`) found no factual error and one render defect. That defect is fixed, and four of its optional suggestions were applied. The narration, the audio mix, the timing, the chapters, the thumbnail, the title, the hashtags, the captions and the pinned comment were not touched.

| # | What was wrong | Where | Now |
|---|---|---|---|
| 1 (required) | Two lines were printed on top of each other under the time-stretch chart | 1:17.0 to 1:23.1 · `build/scenes_a.py`, `sc_tease2()` | "exact curve from special relativity (to scale)" is a subtitle under the chart title "HOW MUCH TIME STRETCHES" (x 210, y 300). The x-axis label "SPEED, AS A SHARE OF LIGHT SPEED" stands alone at y 962. Wording unchanged. |
| 2 | British spelling on screen | caption, 1:51.7 to 2:01.5 · `scenes_b.py`, `sc_bh()` | "colour change exaggerated" → "color change exaggerated" |
| 3 | British spelling on screen | caption, 3:28.3 to 3:35.8 · `scenes_b.py`, `sc_party()` | "only publicised it afterward" → "only publicized it afterward" |
| 4 | The minus sign and "BEHIND" said the same thing twice | 0:38.7 to 0:41.6 · `scenes_a.py`, `sc_jets()` | big number "−59" → "59", so it reads "59 BILLIONTHS OF A SECOND BEHIND". The small line "measured: −59 ± 10 flying east · +273 ± 7 flying west" is unchanged. |
| 5 | Description (`copy.md`) | first paragraph; LHC bullet | "Here is every known way to travel through time" → "Here are the main known ways to travel through time". LHC bullet: "…reach 99.999999% of light speed (6.8 TeV, 2022–2026 run; it is now paused for an upgrade): one second for them is about two hours for us." Both CERN sources for the shutdown were opened again in step C (facts.md, row A10b). Description length, counted in code: 4,873 characters / 4,929 UTF-8 bytes (limit 5,000). |

Left as it is, on purpose: the spoken line "Here's every way to travel through time" and its on-screen title at 0:10 (the fact-check did not require a change; re-voicing would move every chapter), and the ship's engine flame at 1:34 to 1:46 (cosmetic; the ship is labelled an illustration).

**How it was re-rendered.** Only segments 2, 4, 6, 11 and 12 of the 16 were drawn again from the scene code (`render.py frames 2 4 6 11 12`). The other 11 near-lossless intermediates are byte-identical to the first render. Then the normal mux (`render.py mux`: CRF 20, the same `mix.wav`).

**Checks on the new mp4**

| Check | Result |
|---|---|
| ffprobe | 1920x1080, h264 High, yuv420p, 30 fps, 8,579 frames, 285.97 s: the same as before. 84.8 MB. |
| Audio unchanged | The audio stream is bit for bit the one that was fact-checked. The md5 of the AAC packets is the same in the previous and the new mp4 (48c18620dd4ac86ebb4e9699d686d18a), and so is the md5 of the decoded samples (34f9a2a66cc2bc2cbf71b90add4249f5). AAC-LC, 48 kHz, mono, 13,406 frames, 285.966 s. `mix.wav` was not rebuilt (same md5 before and after). |
| No whoosh, riser or transition sound | Measured on the final audio, not only read from the code. The mix rebuilt in memory from `audio.py`'s three ingredients (narration clips + synthesized drone bed + the one boom) equals `mix.wav` to within one 16-bit step (largest difference 3.05e-05). The mp4's audio equals `mix.wav` to within AAC coding error (lag 0 samples, correlation 0.99996, difference 40.8 dB below the signal; the largest difference in any 0.25 s window is −44.8 dBFS, under speech at −11.9 dBFS). The effects track is non-zero only from 105.02 to 106.62 s: the one low impact on "2.5 million years". In the 32 gaps between narration lines, where every scene change sits, the mp4 audio never rises above the bed (peak 0.019 to 0.049; the bed's own peak is 0.051) and has −73.8 dBFS RMS or less above 1.5 kHz. |
| Narration cut-off (`voice_check.py` run again on the new mp4) | 33 lines, 0 flagged. Last word ends 284.70 s; video ends 285.97 s. |
| Chapters | Unchanged. `lines.json`, `aud.json` and the timeline were not touched, so all nine stamps in `copy.md` stand. |
| Only the intended frames changed: scene code, exact | Every frame of the five re-rendered segments was generated from the previous code and from the new code and compared byte for byte (no encoding involved): 2,680 frames, 1,901 identical, 779 different, in four runs only: 38.70 to 41.60 s (the big number), 76.90 to 83.17 s (the chart note, old and new places), 111.73 to 121.30 s (caption strip), 208.37 to 215.60 s (caption strip). |
| Only the intended frames changed: final mp4 against the previous mp4 | All 8,579 frames compared (gray, reduced 4x, threshold 24 of 255). 762 frames differ, in the same four runs and only inside these boxes: 38.70 to 41.53 s (x 1104 to 1600, y 424 to 620), 77.00 to 83.03 s (x 208 to 780, y 292 to 976), 111.77 to 121.23 s (x 68 to 1852, y 1020 to 1048), 208.43 to 215.50 s (x 900 to 1644, y 1024 to 1044). |
| Text overprint check (new: `build/overlap_check.py` → `overlap_check.txt`) | Every text draw of all 26 scenes and the HUD, sampled every 0.2 s (1,488 scene-times, 17,534 text draws). New code: 0 standing overprints, PASS. The same check on the previous code flags exactly the defect the fact-check found (the two chart lines, 100% overlap, 76.88 to 83.28 s), so the check works. One brief hand-over is listed in both versions and is intended: at 4:29 the big "?" fades out while "NOBODY KNOWS" pops in (about 0.3 s). |
| Frames looked at, taken from the final mp4 | 0:40 and 0:41 ("59 BILLIONTHS OF A SECOND BEHIND", small "measured: −59 ± 10…" line intact), 1:20 (title, subtitle and x-axis label each on its own line; curve, labels and ladder as before), 1:55 ("…color change exaggerated"), 3:30 ("…only publicized it afterward…"). |
| `scale_check.py` run again | Same drawing, same result. Two readings moved by measurement noise from the re-encode: ISS ring 89.5 px (was 89.2) and the top ladder marker "254" (was "252"; two edge pixels of the marker crossed the script's color threshold: the marker spans y 244 to 263, it is drawn at 252.5, and the source frame at that time is byte-identical to the first render). |

**Fix rounds used in step C: 1 of 2.** No second round was needed.

## scale_check.txt

```
GPS diagram (measured in the final video, pixels from the diagram center):
  Earth radius 87.5 px (drawn 85) · ISS ring 89.5 px = 1.053 Earth radii (should be 1.064) · GPS ring 353.5 px = 4.159 Earth radii (should be 4.17)
Time-jump ladder (logarithmic; y = 950 - (log10(seconds) + 8.5) / 22.8 * 710 px, i.e. 31.14 px per factor of ten):
  rung PASSENGER JET, 1971                       5.9e-08 s  log10  -7.23  y =  910.4 px
  rung 6 MONTHS ON THE SPACE STATION              0.0045 s  log10  -2.35  y =  758.4 px
  rung RECORD: 1,111 DAYS IN ORBIT                0.0274 s  log10  -1.56  y =  734.0 px
  rung LHC PROTON, EACH SECOND OF ITS TIME      7.25e+03 s  log10   3.86  y =  565.1 px
  rung 1 g SHIP TO ANDROMEDA                    7.89e+13 s  log10  13.90  y =  252.5 px
  tick 1 millionth of a second                     1e-06 s  log10  -6.00  y =  872.1 px
  tick 1 thousandth of a second                    0.001 s  log10  -3.00  y =  778.7 px
  tick 1 second                                        1 s  log10   0.00  y =  685.3 px
  tick 1 hour                                    3.6e+03 s  log10   3.56  y =  574.6 px
  tick 1 year                                   3.16e+07 s  log10   7.50  y =  451.8 px
  tick 1,000 years                              3.16e+10 s  log10  10.50  y =  358.4 px
  tick 1 million years                          3.16e+13 s  log10  13.50  y =  264.9 px
  gold rung markers found on the axis in the final video at y = 254, 564, 734, 758, 910 px (should match the rung rows above)
Time-stretch curve (x = 200 + 740 v px, y = 890 - (gamma - 1) / 9 * 560 px):
  v = 0.500  gamma =  1.155
  v = 0.900  gamma =  2.294
  v = 0.990  gamma =  7.089
  v = 0.995  gamma = 10.013
```
