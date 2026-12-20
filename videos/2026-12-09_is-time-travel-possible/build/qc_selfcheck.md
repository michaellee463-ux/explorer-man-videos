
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
