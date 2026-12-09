# QC report — is-time-travel-possible.mp4 (Explorer Man long-form, 2026-12-09)

Result: PASS

| Check | Result |
|---|---|
| Resolution | 1920x1080 (16:9), h264 High, yuv420p, 30/1 fps |
| Colour tags | matrix bt709, primaries bt709, transfer bt709, range tv |
| Length | 285.97 s = 4:45.97 (long-form target 3 to 6 minutes) |
| File size | 84.8 MB (GitHub limit 100 MB) |
| Audio | aac 48000 Hz, 1 ch; loudness I:         -16.6 LUFS; true peak Peak:       -1.0 dBFS |
| First frame (0.00 s) | mean brightness 50.7 / 255: the title is on screen from the first frame (no black lead-in) |
| Frame at 1.00 s | mean brightness 51.0 / 255 |
| Last frame | mean brightness 41.1 / 255 |
| Voice | Kokoro am_puck only (model files from the kokoro-onnx GitHub release), speed 1.02, first word at 0.09 s |
| Narration cut-off check | lines 33 flagged 0 | last word ends 284.70 s; last clip ends 284.88 s; video ends 285.97 s (1.27 s after the last word). No clip is cut, shortened or overlapped. (details: voice_check.txt) |
| Sound effects | one low impact at the 2.5-million-year reveal at 105.02 s. Whoosh / swoosh / swish / riser / transition effects: 0 (the mix is built in audio.py from three things only: the narration clips, a synthesised drone bed and that one impact) |
| Music bed | synthesised drone, -22.6 dB below the voice (RMS) |

## Maker's self-check (step A; the independent fact-check is a separate step)

**Length and format.** 4:46, 16:9, 1920x1080, 30 fps: inside the 3 to 6 minute long-form window. Chapters in copy.md use the measured line starts (0:14, 0:53, 2:05, 2:17, 2:48, 3:01, 3:18, 4:15).

**Sound.** Narration is Kokoro am_puck only. The mix is narration + a quiet synthesised drone + one low impact at 1:45 ("2.5 million years"). There is no whoosh, swoosh, swish, riser or transition sound anywhere: audio.py contains no such generator, and mix_info.json records 0.

**Narration never cut off.** voice_check.txt, measured on the final mp4: 33 lines, 0 flagged. Every line's last 0.4 s of speech is found in the mp4 audio (correlation 0.96 or better), clips never overlap, and the video runs 1.27 s past the last word. Kokoro was run with trim=False; only its noise floor (largest removed sample 0.006, under the 0.01 audibility threshold) was trimmed from clip ends so that pauses could be timed from audible speech (0.3 to 0.4 s between lines, 0.5 to 0.6 s after the hook and the reveal).

**Pronunciation.** phonemes.txt holds what the voice was given for all 33 lines. Checked by eye: Gödel = ɡˈɜːdəl, Kononenko = kˌɑːnənˈɛŋkoʊ, Andromeda, Hadron, "one g", GPS, all years and numbers (written as words). No lexicon change was needed.

**Honest hook.** "Into the future... yes. It's already been done" is supported by the 1971 clock flights, the ISS figures and facts.md A1. "Into the past? Einstein's equations don't forbid it. But there's a catch" is supported by B1, B2 and B4, and the video ends on "nobody knows if nature allows it". The thumbnail says FUTURE ✓ / PAST ?, which is the video's verdict.

**Numbers on screen (all in facts.md with sources, derived ones in compute.py).** −59 billionths of a second (−59 ± 10 east, +273 ± 7 west); +38 millionths of a second per day (−7 and +45); ≈ 11 km a day (38 millionths of a second × c = 11.4 km; worded as distance measurements, not map position); ≈ 5 miles every second; ≈ 0.005 s per six months (0.0045); 1,111 days and ≈ 0.03 s (0.027); 99.999999% of light speed, 1 second = ≈ 2 hours (gamma 7,247); ≈ 29 years and 2.5 million years (28.6 and 2,500,002); 33 cm and 90 billionths of a second per 79 years (NIST); 1 millimeter (JILA 2022); curve labels 1.15×, 2.3×, 7.1× (gamma at 50%, 90%, 99%); dates 1949, 1971, 1974, 1988, 1991, 1992, 1994, 2009 (28 June), 2010, 2018, 2022, 2024, October 2026.

**Example numbers (labelled as such on screen).** The wormhole recipe's clocks (10 years, 1 year, so 9 years earlier) are illustrative, and the caption says so.

**To scale (measured in the final video, see scale_check.txt).** GPS diagram: ISS ring 1.05 to 1.06 Earth radii (drawn at 1.064), GPS ring 4.16 (drawn at 4.17); the Earth sprite is sized by its solid body. Ladder: the five rung markers sit at y = 910, 758, 734, 564 and 252 px, exactly log10 of their seconds at 31.1 px per factor of ten. Time-stretch curve: plotted from gamma = 1/sqrt(1 − v²). Everything else is labelled on screen as an illustration (wormhole, grid, flight path, station, tunnel, ship route "not to scale", black hole and star orbit, light cones, timeline, cylinder, strings, warp bubble, billiard diagram, time loop, invitation card with paraphrased wording).

**Where scientists disagree (said and shown).** Chronology protection is called a conjecture, "not proven"; the billiard-ball result is captioned "not a proof for every case"; the October 2026 paper is labelled "PREPRINT · NOT YET PEER REVIEWED"; the verdict on the past is "NOBODY KNOWS".

**Known limits.** The ISS model, ship and tunnel are simple Blender illustrations, not replicas. The GPS diagram draws one circle for six orbital planes. In the black-hole shot the star's orbit and colour change are not to scale. The ISS ring sits about 5 px above the Earth sprite's limb glow at this scale.

**Fix rounds used: 1 of 2.** After the first full render the wormhole "tunnel" diagram was moved lower (its bright rim ran behind the headline) and two segments were re-rendered.

## scale_check.txt

```
GPS diagram (measured in the final video, pixels from the diagram centre):
  Earth radius 87.5 px (drawn 85) · ISS ring 89.2 px = 1.050 Earth radii (should be 1.064) · GPS ring 353.5 px = 4.159 Earth radii (should be 4.17)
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
  gold rung markers found on the axis in the final video at y = 252, 564, 734, 758, 910 px (should match the rung rows above)
Time-stretch curve (x = 200 + 740 v px, y = 890 - (gamma - 1) / 9 * 560 px):
  v = 0.500  gamma =  1.155
  v = 0.900  gamma =  2.294
  v = 0.990  gamma =  7.089
  v = 0.995  gamma = 10.013
```
