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
