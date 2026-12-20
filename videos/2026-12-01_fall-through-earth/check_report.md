# Independent fact-check — "How Long Would It Take to Fall Through the Earth?" (Short, 2026-12-01)

VERDICT: PASS

This is the Round 2 verdict, for the re-render saved 2026-12-01 11:02 and the updated copy.md. All four Round 1 required fixes are in, nothing else changed, and no required fixes remain. Round 1 (original render) was a FAIL; its full record is kept below.

Checked independently, without opening facts.md, compute.py or any other file in the folder. Materials used: the .mp4, thumbnail.jpg, phonemes.txt, copy.md.

## Round 2 — re-check of the re-rendered video

### What was re-checked

- New mp4 (8,246,992 bytes, md5 ec28dfb1…): 65.18 s, 1080×1920, 30 fps, 1,954 frames, decodes with no errors. Frame 0 still shows the question at full opacity.
- Lossless frames at 0.0, 8.0, 12.0, 36.5, 46.5 and 57.0 s read by eye; contact sheets for 0–15 s.
- HUD label row read by OCR at 10 fps (424 frames, 5.6–47.9 s). HUD values read by OCR at 10 fps (423 readings) and compared with Round 1 and with my Earth model.
- Regression diff of the new render against my Round 1 frames: all 651 frame pairs at 10 fps (block level) and all 65 pairs at 1 fps (pixel level).
- Audio decoded and compared with the Round 1 track.
- copy.md re-read in full.

### The four fixes

| # | Round 1 fix | Found in Round 2 | OK? |
|---|---|---|---|
| 1 | Kola bar not to scale (was 4 px, 4.6× too wide) | Panel 6.6–13.5 s. Red bar is now 1 px wide (bright column at x = 90; the dim pixel at x = 91 is chroma bleed), against a 900 px Earth bar (x 90–989). True width is 0.87 px, so 1 px is the closest drawable. Caption reads "drawn to scale · the 12 km bar is under 1 pixel wide", which is accurate | OK |
| 2 | "12,742 km … pole to pole" on frame 0 | Subtitle at 0.0–2.4 s now reads "≈12,700 km straight through, pole to pole" (true for the real 12,714 km and for the model's 12,742 km). Description adds: "The model treats Earth as a perfect sphere with its mean diameter, 12,742 km; the real pole-to-pole distance is about 12,714 km, 0.2% shorter." Both numbers check against NASA's radii (6,371.000 and 6,356.752 km) | OK |
| 3 | HUD label "DEPTH" | Label row reads "DISTANCE · SPEED · GRAVITY · TIME" on all 424 sampled frames; "DEPTH" appears nowhere. Far side now reads "DISTANCE 12,742 km · 0.0 km/s · 1.00 g" | OK |
| 4 | Chord-tunnel caveat | Sub-caption at 54.3–59.6 s now reads "between any two places on Earth · no air, no friction". Description now reads "And a frictionless slide through any straight tunnel between two places on Earth would take about 38 to 42 minutes." | OK |

### Regression check

- **Picture.** Only four areas differ from Round 1: the frame-0 subtitle (0.0–2.4 s), the HUD label (5.5–48.0 s), the two scale panels (6.7–13.4 s and 35.6–37.1 s) and the chord sub-caption (54.3–59.6 s). 49.3–54.0 s is bit-identical. Everywhere else the only differences are scattered compression-noise pixels (at most 230 per frame, on the HUD border, the tunnel line and text edges).
- **One unrequested change, harmless.** The bars in both scale panels now have square ends instead of rounded ones. Lengths are unchanged and still exact: Earth 900 px; speed bars 900 px and 700 px = 0.7778 = 7.7 / 9.9.
- **HUD numbers.** All 423 readings are the same as in Round 1 and still match my model. The 4 frames where the OCR text differed between rounds, and the 7 it flagged against the model, are OCR misreads; I checked them by eye (e.g. 5 km, 80–89 km, 111 km, 833 km).
- **Layers.** Boundary rows in frame 0 are identical to Round 1 (core–mantle 0.548 R, inner core 0.192 R, mantle ring 0.8945 R).
- **Audio.** Decoded audio is bit-identical to Round 1 (same md5). The Round 1 findings therefore stand: no whoosh or transition effects, one low impact at 49.37 s, pronunciation fine.
- **Copy.** copy.md differs from Round 1 only in the two sentences quoted in the table (+172 characters, which is exactly their length). Title, tags, pinned comment, TikTok and Instagram captions are unchanged.
- **Thumbnail and phonemes.txt.** Not modified since before Round 1 (same size and timestamp).

### Required fixes remaining

None.

### Optional (carried over, none applied)

a. YouTube description still says you pass the deepest hole "in seconds"; it takes 50 s. "In under a minute" would be exact.
b. The 1 px Kola bar may fade after platform re-compression. The caption already explains it, so accuracy is not affected; a small arrow pointing at it would help viewers find it.
c. Round 1 optional items b–g below still apply as written.

---

# Round 1 — original render (verdict then: FAIL)

Four required fixes (one scale claim that is off by 4.6×, one number/label mismatch on frame 0, one HUD label, one missing caveat). Every physics number, every HUD readout, the layer drawing, the audio and the length passed. Nothing spoken needs re-recording.

## How it was checked

- **Video**: frame 0 (lossless) + 65 full-resolution frames (1 per second) + 130 in-between frames (every 0.5 s, contact sheets) + targeted frames. Caption-change times detected automatically (26 changes) and each caption read.
- **HUD**: OCR of the depth / speed / gravity / time chips at 10 fps (651 frames, 423 complete readings, 5.6–47.9 s), each compared with my own Earth model. 8 OCR misreads (e.g. "80 km" read as "30 km") were resolved by eye; none is a video error.
- **Own physics**: PREM density polynomials (Dziewonski & Anderson 1981) integrated in my own Python (mass → g(r) → potential → ODE for the fall; chord tunnels by quadrature). Self-checks: total mass 5.9732×10²⁴ kg (NASA 5.9722), g at inner-core boundary 4.403 m/s² (PREM table 4.40), g at core–mantle boundary 10.689 (PREM table 10.68).
- **Web**: sources fetched and quoted in the table below.
- **Drawings**: pixel measurements of layer boundaries (video frame 0 and thumbnail) and of the bar charts (lossless frames at 8.0 s and 36.5 s).
- **Audio**: spectrograms of the whole track, band energy in every speech gap, sub-bass onset detection. No speech-recognition model was reachable (download blocked), so "listening" is a proxy: spectrogram inspection plus forced alignment of the script to the audio (all 205 words of the 23 lines align in order; line starts match the caption changes).

## My model results (PREM, spherical Earth, R = 6,371 km)

| Quantity | My value |
|---|---|
| Surface-to-surface fall time | 2,290.65 s = **38 min 10.7 s** |
| Time to centre | 19 min 05 s |
| Time to core–mantle boundary (2,891 km) | 763.5 s = **12 min 43 s** (33% of the time, 22.7% of the distance) |
| Peak speed (centre) | **9.919 km/s** = 35,708 km/h = 22,188 mph |
| Speed at core–mantle boundary | 7.62 km/s |
| Gravity maximum | 10.689 m/s² = **1.088 × surface (+8.8%)**, at r = 3,480 km (depth 2,891 km) |
| Gravity in the mantle | 1.000 (surface) → 1.020 (670 km) → 1.012 (≈1,500 km, slight dip) → 1.088 (2,891 km) |
| Uniform-density time π√(R/g) | 42 min 10–12 s |
| Straight chord tunnels (frictionless) | 42.17 min (shortest) falling smoothly to 38.18 min (diameter) |
| Time to pass Kola depth (12.262 km) | 50.0 s, at 0.49 km/s |

## Claims table

Where: S = spoken, V = on screen (video time), T = thumbnail, C = copy.md.

| # | Claim | Where | My value | Sources | OK? |
|---|---|---|---|---|---|
| 1 | Straight through Earth = 12,742 km | V 6.6–13.5 s panel, 10.4–13.2 s, 23.6–27.0 s, 42.5–45.7 s, HUD end | Mean diameter 2 × 6,371.000 = 12,742.0 km | NASA Earth fact sheet https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html | OK (as mean diameter) |
| 2 | "12,742 km straight through, **pole to pole**" | V 0.0–2.5 s (frame 0) | Pole to pole = 2 × 6,356.752 = **12,713.5 km**; 12,742 km is the mean diameter (28.5 km / 0.22% more) | NASA Earth fact sheet (polar radius 6356.752 km) | **NO — fix 2** |
| 3 | Deepest hole ever drilled ≈12 km; Kola Superdeep Borehole 12,262 m | S, V 6.3–10.4 s, C | 12,262 m true vertical depth (1989); deepest human-made hole since 1979 | https://en.wikipedia.org/wiki/Kola_Superdeep_Borehole | OK |
| 4 | "≈12,700 km to go" / "about twelve thousand seven hundred to go" | S, V 10.4–13.2 s | 12,742 − 12 = 12,730 | arithmetic | OK |
| 5 | Deepest hole is ≈0.1% of the way | V 10.4–13.2 s | 12.262 / 12,742 = 0.096% | arithmetic | OK |
| 6 | Kola bar vs Earth bar "drawn to scale" | V 6.6–13.5 s | Earth bar 900 px (x 90–989). True Kola width 0.87 px. **Drawn 4 px (x 90–93) = 4.6× too wide** (equals 57 km) | own pixel measurement, lossless frame at 8.0 s | **NO — fix 1** |
| 7 | Keep speeding up; weightless the whole way; "no air … free fall" | S, V 13.2–16.1 s, C | Free fall in vacuum; speed rises until the centre | physics | OK |
| 8 | Gravity gets stronger at first | S, V 16.1–19.9 s, C | Above surface value all the way through the mantle (with a real slight dip 1.02 → 1.01 g mid-mantle, which the HUD shows honestly) | own PREM; Klotz 2015: "increases below the surface, reaching a maximum of about 1.09 g" https://ar5iv.arxiv.org/html/1308.1342 | OK |
| 9 | "+9% gravity", "about nine percent stronger", "1.09 g", at the edge of the core, ≈2,900 km down, peak there | S, V 19.9–23.6 s, C | +8.8%, 1.088 g, maximum at depth 2,891 km | own PREM; Klotz 2015 (1.09 g); core ≈2,900 km down: https://education.nationalgeographic.org/resource/core/ | OK |
| 10 | "≈13 min in", "about thirteen minutes in", TIME chip "≈13 MIN" at the core edge | S, V 23.6–27.0 s | 12 min 43 s | own PREM | OK |
| 11 | "Not even a quarter of the way through"; "≈2,900 of 12,742 km" | S, V 23.6–27.0 s | 2,891 / 12,742 = 22.7% | arithmetic | OK |
| 12 | Textbooks left the dense core out and taught an answer that's off; "THE TEXTBOOK ANSWER IS OFF" | S, V 27.0–31.7 s, C | Uniform density gives 42 min 12 s vs 38 min 11 s (4 min, ≈10% off) | Klotz 2015 https://arxiv.org/abs/1308.1342 ; Live Science https://www.livescience.com/50312-how-long-to-fall-through-earth.html | OK, not overstated |
| 13 | "Taught for nearly half a century" / "For nearly half a century, textbooks said forty-two" | S, V 27.0–31.7 s, C | Live Science: "The answer taught for nearly a half-century … was about 42 minutes and 12 seconds"; calculation "first made in 1966" (Cooper). 1966→2015 = 49 years | Live Science (above); Klotz 2015 | OK (if anything understated: Klotz notes the idea is in an 1898 engineering textbook) |
| 14 | "Almost 10 km every second" at the centre; "≈9.9 km/s"; "≈36,000 km/h"; "≈22,000 mph" | S, V 31.7–37.3 s, C | 9.919 km/s = 35,708 km/h = 22,188 mph | own PREM | OK |
| 15 | Faster than the space station; "space station ≈7.7–7.8 km/s" | S, V 35.3–37.0 s, C | ISS ≈17,150 mph = 7.67 km/s (Caltech); NASA's page rounds to "five miles per second"; the commonly quoted 17,500 mph = 7.8 km/s | https://coolcosmos.ipac.caltech.edu/ask/282-How-fast-does-the-Space-Station-travel- ; https://www.nasa.gov/international-space-station/space-station-facts-and-figures/ | OK |
| 16 | Speed bars "speed, drawn to scale" (9.9 vs 7.7 km/s) | V 35.4–37.3 s | 900 px vs 700 px = 0.7778 = 7.7 / 9.9 exactly | own pixel measurement, lossless frame at 36.5 s | OK |
| 17 | Real centre ≈5,200 °C ≈9,400 °F, about as hot as the Sun's surface | S, V 37.0–40.1 s, C | Inner core "about 5,200 °C (9,392 °F)"; Sun's photosphere 5,500 °C (10,000 °F); other estimates 5,000–6,000 °C | https://education.nationalgeographic.org/resource/core/ ; https://www.space.com/17777-what-is-earth-made-of.html ; https://science.nasa.gov/sun/facts | OK |
| 18 | Past the centre gravity pulls you back; you slow down; far side at zero speed; grab the edge or fall back | S, V 40.1–48.1 s, C | Energy conservation; model speed at 12,742 km = 0 | own PREM | OK |
| 19 | "About 38 minutes"; "38 min 11 s · surface to surface · no air" | S, V 49.3–51.0 s, C | 38 min 10.7 s | own PREM; Klotz 2015: "PREM: 38 minutes 11 seconds"; Live Science; Phys.org https://phys.org/news/2015-03-fall-hole-earth.amp ("38 minutes (and 11 seconds)") | OK |
| 20 | "Textbooks said 42 minutes"; "it assumes the same density all the way through"; "REAL EARTH: 38" | S, V 51.0–54.1 s, C | 42 min 10–12 s for uniform density | own calc; Klotz 2015: "uniform density: 42 minutes 12 seconds" | OK |
| 21 | Any straight tunnel between two places on Earth: 38–42 min; "ANY CITY → ANY CITY: 38–42 MIN"; "same rules, no air" | S, V 54.1–59.7 s, C | 38.18–42.17 min, **but only for a frictionless slide** (in a chord tunnel you ride the wall; "no air" alone is not enough) | own PREM chords; Klotz abstract: "interpolates between 42 minutes for short trips and 38 minutes for long trips"; https://en.wikipedia.org/wiki/Gravity_train ("ignoring … friction") | Numbers OK; **caveat missing — fix 4** |
| 22 | HUD speed and gravity readouts | V 5.6–47.9 s | All 423 readings agree with my model within display rounding (e.g. 2,891 km → 7.6 km/s, 1.09 g; 6,377 km → 9.9 km/s, 0.00 g; 12,742 km → 0.0 km/s, 1.00 g) | own PREM + OCR | OK |
| 23 | HUD label "DEPTH" | V 5.6–47.9 s | Correct to the centre (6,371 km). From 31.8 s it keeps rising and reads **"DEPTH 12,742 km" at the far-side surface** (45.4–47.9 s), where depth is 0. The quantity shown is distance fallen | own reading; the caption at 42.5–45.7 s itself says "12,742 km traveled" | **NO — fix 3** |
| 24 | Marker position matches the readout | V | At core edge when HUD = 2,891 km; at centre at 6,377 km; at far surface at 12,742 km | frames | OK |
| 25 | Earth layers drawn to scale (PREM radii) | V all, T, C | Video frame 0: core–mantle boundary 0.548 R (PREM 0.546); inner core 0.192 R (0.192); mantle ring 0.8945 R (670 km discontinuity, 0.8948). Thumbnail: 0.548 / 0.192 / 0.895. Crust is a ≈2 px rim (true ≈1.8 px) | own pixel measurement | OK |
| 26 | Layer labels: inner core (solid), outer core (liquid), mantle, crust | V 2.5–6.3 s | Correct, each label sits in its layer | NatGeo core page | OK |
| 27 | "A 2015 study using a realistic model of Earth's interior (PREM) got 38"; source list | C | A. R. Klotz, "The gravity tunnel in a non-uniform Earth", Am. J. Phys. 83, 231 (2015); uses PREM | arXiv 1308.1342; Phys.org | OK |
| 28 | "You pass the deepest hole ever drilled (about 12 km) in seconds" | C (YouTube description) | 50 seconds | own PREM | OK but loose — optional a |
| 29 | Caveats: thought experiment, no air, no heat, real heat and pressure would destroy anyone, time-lapse, person not to scale, real centre temperature ignored | V 2.5–5.4 s, 5.4–6.3 s, 37.0–40.1 s, 49.6–51.0 s, C | All present for the pole-to-pole fall | frames, copy.md | OK (chord tunnels: see row 21) |
| 30 | Hook / cliffhanger | V frame 0, TIME chip "?", 27.0 s "the real time is coming", reveal 49.4 s | Question on frame 0; answered truthfully at 49.4 s; "42 → 38" twist is sourced | frames | OK, honest |
| 31 | Thumbnail text "JUMP THROUGH THE EARTH · HOW LONG? · pole to pole · no air · layers drawn to scale" | T | Layers to scale (row 25); no number on the thumbnail | own measurement | OK |
| 32 | Title, tags, pinned comment, TikTok and Instagram captions | C | "gravity gets stronger at first", "almost 10 km every second at the center", "the real answer isn't the one textbooks taught for decades" all match rows 8, 14, 12 | — | OK |

## Pronunciation (phonemes.txt)

No line would be heard wrong. Numbers are spelled out. "kilometers" = kɪlˈɑːmɪɾɚz (normal US), "minutes" = mˈɪnɪts (not "my-NOOT"), "thirteen" = θˈɜːtiːn. I checked the audio for the one risky word: at 24.20–24.30 s there is a clear stop and aspirated t-burst followed by a long "ee" and nasal, so it is heard as "thirteen", not "thirty" (and "≈13 MIN" is on screen at that moment). "Earth's" is phonemised with a final z (ˈɜːθz); before "dense" this is not audible as an error.

## Length and format

- Duration 65.18 s (container; video stream 65.13 s, audio 65.18 s): inside 61.0–75.0 s.
- 1080×1920, 30 fps, H.264 + AAC.
- Frame 0 already shows "HOW LONG TO FALL THROUGH THE EARTH?" at full opacity.

## Audio (listen-proxy)

- No whoosh, swoosh or transition effect. In all 28 speech pauses of 0.15 s or longer, the band above 1.5 kHz drops to the digital floor (−99 dB) inside the pause; the only content there is a quiet sustained pad (tones at 87–660 Hz, about −35 dBFS). The short high-frequency bursts at the edges of some pauses are word-final "s"/"t" sounds ("minutes", "flights", "heat") or the onset of the next word.
- Exactly one low impact: sub-bass (29–53 Hz) onset at 49.37 s, the "38 MINUTES" reveal, decaying over about 1.5 s. Nothing comparable anywhere else.
- Limit: this is spectrogram analysis and forced alignment, not a human listen and not speech recognition.

## Required fixes (Round 1 — all four applied and verified in Round 2)

1. **Kola bar is not to scale (video 6.6–13.5 s, panel "drawn to scale").** The red "12 km" bar is 4 px wide against a 900 px bar for 12,742 km. True width is 0.87 px, so it is drawn 4.6× too wide (it represents about 57 km). Do one of:
   - draw it 1 px wide and point at it with a label such as "12 km — thinner than 1 pixel here"; or
   - keep the sliver and change the panel caption from "drawn to scale" to "to scale, the red bar would be under 1 pixel wide (shown ≈5× wider)".
2. **"12,742 km … pole to pole" (video 0.0–2.5 s, including frame 0).** 12,742 km is Earth's mean diameter; the real pole-to-pole distance is 12,714 km (NASA polar radius 6,356.752 km). Change the subtitle "12,742 km straight through, pole to pole" to one of:
   - "12,742 km through a perfectly round Earth · pole to pole" (preferred: it states the model, so the later "12,742 km" figures and "38 min 11 s" are covered too); or
   - "≈12,700 km straight through, pole to pole" (true for the real Earth and for the model).

   Also add one sentence to the YouTube description's thought-experiment paragraph: "The model treats Earth as a perfect sphere with its mean diameter, 12,742 km; the real pole-to-pole distance is about 12,714 km, 0.2% shorter." The other "12,742 km" mentions can then stay. (My rough estimate is that the flattening shortens the fall by about 4 s; I have not modelled it rigorously, so do not publish a seconds figure for it.)
3. **HUD label "DEPTH" (video 5.6–47.9 s).** Rename the chip to "DISTANCE" (or "FALLEN"); numbers unchanged. As rendered it reads "DEPTH 12,742 km" at the far-side surface (45.4–47.9 s) and exceeds Earth's 6,371 km radius from 31.8 s on. Alternative: keep "DEPTH" and count back down to 0 after the centre.
4. **Chord-tunnel caveat (video 54.1–59.7 s and description).** The 38–42 minute figure for "any straight tunnel" holds only for a frictionless slide. Change the sub-caption "between any two places on Earth · same rules, no air" to "between any two places on Earth · no air, no friction". Change the description sentence to "And a frictionless slide through any straight tunnel between two places on Earth would take about 38 to 42 minutes." The spoken line can stay if the on-screen caveat is there.

## Optional (Round 1)

a. YouTube description: "in seconds" → "in under a minute" (it takes 50 s to pass 12 km).
b. "Nearly half a century" is sourced (Live Science; Cooper 1966) and not overstated. "For decades" would be even safer, since Klotz notes the gravity-tunnel idea already appears in an 1898 engineering textbook.
c. Chip at 37.5–40.1 s: "≈5,200 °C · AS HOT AS THE SUN'S SURFACE" → add "ABOUT", to match the subtitle and narration (Sun ≈5,500 °C; core estimates 5,000–6,000 °C).
d. "REAL EARTH: 38" could read "REALISTIC EARTH: 38" (it is a model result).
e. "GRAVITY GETS STRONGER / the pull grows at first": the HUD correctly shows the small real dip (1.02 → 1.01 g between about 1,000 and 1,900 km) just before this caption. No change needed; "the pull stays above surface gravity and peaks at the core's edge" would be exact.
f. At 26.6–27.0 s the TIME chip still shows "≈13 MIN" for a few frames after the depth has moved past 2,891 km; clear it when the fall resumes.
g. If the narration is ever regenerated, "any straight, frictionless tunnel" would put fix 4 in the audio as well.
