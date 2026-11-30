VERDICT: PASS

This is the Round 3 (final) verdict, on the re-rendered `milky-way-size-of-usa.mp4` and `thumbnail.jpg` (re-checked 2026-11-30; `copy.md` and `phonemes.txt` are unchanged since round 2). Both required fixes are now in and nothing factual regressed. One cosmetic side effect of the last re-render is noted below; it is not blocking. The Round 2 and Round 1 reports follow, with their findings unchanged.

## Round 3

### Sun vs red blood cell, re-measured

| Where | Sun's disc | Cell width | Cell ÷ Sun disc | Needed | Status | Round 2 |
|---|---|---|---|---|---|---|
| Opening inset, frame 0 (0:00–0:03.3) | 91–93 px | 109 px | 1.17–1.20 | 1.16 | OK | 1.43 |
| Close-up, frame 150 (0:03.5–0:07), captioned "to scale" | 263–267 px | 312 px | 1.17–1.19 | 1.16 | OK | 1.42 |
| Closing loop shot, frame 1995 (1:05.7–1:07.3) | 92–93 px | 109 px | 1.17–1.19 | 1.16 | OK | 1.43 |
| Thumbnail, labelled "to scale" | 340–344 px | 401 px | 1.17–1.18 | 1.16 | OK | 1.41 |

- The two Sun figures are the bright photosphere (strict threshold) and the half-brightness edge of the darkened limb. Either way the ratio is within 3 % of 7.7 ÷ 6.62 = 1.163; with the half-brightness edge it is within 1 % (1.165–1.173).
- The cell is now drawn as 7.7–7.9 µm beside a 6.6 µm Sun. Its width is its full diameter.
- These agree with the coordinator's own measurements (266 and 314 px, 92 and 108 px, 344 and 400 px) to within 1 %.
- So the close-up caption "to scale · hugely magnified", the thumbnail's "to scale" and the description's "Drawn to scale: the Sun vs a red blood cell" are now true.

### Spot-check of everything else

- Audio: decoded samples are bit-identical to rounds 1 and 2. Narration, pronunciation and timing are unchanged; first word at 0.04 s.
- Length 67.333 s, 2,020 frames, the same cut frames and the same transition frames as before.
- Half-second samples against round 2: 49 are bit-identical (0:25.5–0:49.5), 29 differ only by compression noise (0:09.5–0:11.5, 0:16.5–0:25.0, 0:59.5–1:02.0), and 57 show real changes. The real changes are all re-sized sprites: the Sun (inset, close-up, loop shot, and the reveal at 0:50–0:59), Earth and the virus (0:07–0:09 and the end card), and the golf ball (0:12–0:16 and the crossed-out ball at 0:55.5–0:57.5).
- The scenes whose sprites changed, re-measured:
  - Earth vs flu virus ("to scale"): Earth 318 px (was 315), virus with spikes 524 px, "50 nm" bar 260 px. By the bar, Earth = 61.1 nm (label 61 nm) and the virus = 100 nm (label 85–120 nm). OK.
  - Neptune's orbit on the golf ball: ball 704 px (was 702), Neptune's ring 709 px, ratio 1.007 (needs 1.003–1.007). The inner rings are unchanged. OK.
  - Reveal ("distances to scale"): Sun centre, planets and universe bar are unchanged (Jupiter 5.20, Saturn 9.58, Uranus 19.18 au; bar ends at 27.9 au, 92.8 % of the way to Neptune). OK. The Sun icon is now 90 px = 3.0 au wide (was 74 px = 2.5 au); it is still only an enlarged icon, and round-1 suggestion 7 still applies.
- Unchanged and still passing: the Earth–Sun gap, the 45 m line, the nearest star, the radio bubble, the map, and the 25 USA-widths to Andromeda.
- Thumbnail: only the Sun changed (plus a few edge pixels of the cell). Title 91 characters.

### One cosmetic regression (not blocking)

- **The Sun's glow is now cut off in a square.** The glow survives only in the four corners of the Sun's bounding box and stops dead at the top, bottom, left and right, so a faint square shows around the Sun.
- Measured on the thumbnail, 4 px outside the limb: red channel 83–92 on the diagonals but 16–18 at the four sides (background about 10). The same pattern is in the close-up (0:03.5–0:07), the inset and the loop shot, and faintly in the reveal.
- It is most visible on the thumbnail and in the inset. It does not affect any size or claim.
- Fix: keep sizing by the solid disc, but do not crop the image to it. Either drop the glow, or pad the sprite so the whole glow is kept and simply not counted in the size.

### Required fixes (round 3)

None.

### Still open, optional

- Round-1 suggestions 2–10 are unchanged in the new files, and the close-up labels still read "6.6 µm" and "≈ 7.7 µm" without "wide" (suggestion 1; the description already says "smaller across").
- The "6.6 µm" label now touches the top of the enlarged Sun by about 3 px in the close-up.

---

## Round 2 (verdict then: FAIL)

### What was claimed, and what I measured

| Item | Claimed in round 2 | Measured in the new files | Status |
|---|---|---|---|
| Fix 1a: cell re-rendered so its width is its full diameter | yes | Yes. The cell's long axis is now horizontal (close-up: 311 px wide, 267 px tall) | Done |
| Fix 1b: cell drawn at 7.7 ÷ 6.62 = 1.16 × the Sun's diameter | yes | **No. The cell is 1.41–1.43 × the Sun's disc** (table below) | **NOT TO SCALE** |
| Fix 2: both magnification captions read "to scale · hugely magnified" | yes | Yes, at 0:03.5–0:07 and at 0:07–0:09. No magnification number is left on screen | Done |
| Description: "smaller across than one of your red blood cells (about 6.6 µm vs about 7.7 µm)" | yes | Yes, and accurate (6.62 µm vs 7.7 µm) | Done |

### Sun vs red blood cell, re-measured

| Where | Sun's disc | Cell width | Cell ÷ Sun disc | Needed (1.16) | Status | Round 1 |
|---|---|---|---|---|---|---|
| Opening inset, frame 0 (0:00–0:03.3) | 76 px | 109 px | 1.43 | 88 px | **NOT TO SCALE**, +23 % | 1.47 |
| Close-up, frame 150 (0:03.5–0:07), captioned "to scale" | 220 px | 311 px | 1.42 | 256 px | **NOT TO SCALE**, +22 % | 1.45 |
| Closing loop shot, frame 1995 (1:05.7–1:07.3) | 76 px | 109 px | 1.43 | 88 px | **NOT TO SCALE**, +23 % | 1.47 |
| Thumbnail, labelled "to scale" | 284 px | 400 px | 1.41 | 330 px | **NOT TO SCALE**, +21 % | 1.45 |

- "Sun's disc" is the sharp-edged orange disc with the sunspots. That is the Sun's 6.6 µm diameter.
- Why 1.16 was not reached: the Sun graphic also has a soft glow around the disc. The glow fades out at about 264–267 px across in the close-up (93 px in the inset, 342 px on the thumbnail). The cell is 1.17 × that outer glow size in all three, so the 1.16 factor appears to have been applied to the whole Sun sprite including its glow. The glow is a halo effect, not part of the Sun.
- Against the disc, the cell is drawn as a 9.3–9.5 µm cell instead of 7.7 µm. The picture shows the Sun at 71 % of the cell's width; the truth is 86 %.
- So the close-up caption "to scale · hugely magnified", the thumbnail's "to scale" and the description's "Drawn to scale: the Sun vs a red blood cell" are still untrue.

### Regression check: nothing else changed

- Audio: decoded samples are bit-identical to round 1, so narration, pronunciation and timing are unchanged (first word at 0.04 s).
- Length: 67.333 s, 2,020 frames, the same cut frames as round 1.
- Picture: of the 135 half-second samples, the 97 from 0:17.0 to 1:05.0 are bit-identical to round 1. The samples from 0:09.5 to 0:16.5 and the one at 1:05.5 differ only by compression noise (under 0.1 % of pixels). Real changes are confined to the cell in the inset (0:00–0:03.3 and 1:05.7–1:07.3), the cell and caption in the close-up (0:03.5–0:07), and the caption in the Earth-vs-virus scene (0:07–0:09).
- All other measurements are the same as round 1: Earth vs flu virus, the Earth–Sun gap, Neptune's orbit on the golf ball, the 45 m line, the nearest star, the radio bubble, the 25 USA-widths to Andromeda and the real solar system all still pass (`check_compute.py` re-run on the new files).
- Thumbnail: only the cell changed. `copy.md`: only the one description sentence changed; title 91 characters.

### Required fix (round 2)

Status after round 3: done (see the Round 3 table at the top).

1. **Size the cell against the Sun's visible disc, not against the Sun sprite with its glow.** Cell width ÷ width of the sharp orange disc must be 7.7 ÷ 6.62 = **1.16**. Either:
   - shrink the cell to 82 %: close-up **256 px** wide (now 311), opening inset and closing loop shot **88 px** (now 109), thumbnail **330 px** (now 400); or
   - keep the cell and enlarge the Sun by about 1.2 ×, so the disc itself (not the glow) is 267 px in the close-up, 94 px in the inset and loop shot, and 343 px on the thumbnail.
   - Quick self-test before re-submitting: measure edge to edge on the sharp orange disc and on the cell; the ratio must be 1.13–1.20.
   - If it is not resized: change "to scale" to "not to scale" on the close-up caption and the thumbnail, and delete "the Sun vs a red blood cell," from the description's "Drawn to scale:" sentence.

### Round 1 suggestions

- Taken up: the description now says "smaller across" with both widths (part of suggestion 1).
- Still open, still optional: suggestions 2–10 below are unchanged in the new files (thumbnail headline "THE SUN < 1 BLOOD CELL", hidden "galaxy: illustration" label on the thumbnail, 7-px map dot, "you are here" marker position, clipped "30 AU" and "1 mm", "planets enlarged", one-sided description caveat, end-card layout, safe zones).

---

# Round 1 report (verdict then: FAIL)

Independent fact-check of `milky-way-size-of-usa.mp4`, `thumbnail.jpg`, `phonemes.txt` and `copy.md` (checked 2026-11-30, from scratch: own web sources, own arithmetic and own pixel measurements in `check_compute.py`).

**Why it failed in round 1:** every spoken number is correct, but two things shown on screen are not.
1. The Sun-vs-red-blood-cell picture is labelled "to scale" (video close-up, description, thumbnail) and is not: the cell is drawn about 25 % too big, which makes the headline claim look stronger than it is.
2. The two captions "magnified ≈ 140,000×" and "magnified ≈ 20 million×" are wrong by a factor of about 60–70 for a phone screen (or by a million if they were meant as zoom relative to the map).

Everything else passes: all scaled figures, the other seven "to scale" drawings (all within about 1 %), the hook, the pronunciation, the length (67.33 s) and the start of speech (0.04 s).

---

## 1. Claims: status, sources, my number

Scale used by the video: Milky Way 100,000 ly → USA 4,500 km. My scale factor: 4,500 km ÷ (100,000 × 9.4607×10¹² km) = **4.7565×10⁻¹⁵** (1 : 2.10×10¹⁴).

| # | Claim (where) | Status | Sources | My number |
|---|---|---|---|---|
| 1 | Milky Way "about 100,000 light-years across" (screen 0:00, 0:35; description) | OK. Standard NASA figure. Published values run from 87,400 ly to 150,000+ ly | https://imagine.gsfc.nasa.gov/features/cosmic/milkyway_info.html ("about 100,000 light years … across") · https://www.space.com/19915-milky-way-galaxy.html ("100,000 light-years across") · https://www.astronomy.com/science/how-vast-is-the-universe-unimaginably-enormous/ ("at least 100,000 light-years") · https://en.wikipedia.org/wiki/Milky_Way (isophotal diameter 87,400 ± 3,600 ly) · https://www.britannica.com/place/Milky-Way-Galaxy/The-structure-and-dynamics-of-the-Milky-Way-Galaxy (disk to ~75,000 ly from the nucleus) | 100,000 ly taken as given |
| 2 | USA "≈ 4,500 km coast to coast" (screen 0:00; description) | OK (fair round figure for the widest span of the lower 48) | https://en.wikipedia.org/wiki/Contiguous_United_States (longest great circle inside the lower 48: 2,802 mi / 4,509 km) · https://www.worldatlas.com/geography/how-far-apart-america-s-extremes-actually-are.html (USGS: 2,892 mi West Quoddy Head–Point Arena) · https://a-z-animals.com/blog/how-many-miles-across-is-the-u-s/ (2,742 mi along the parallel) | My great circles: 4,334 km (Maine–Washington) to 4,650 km (Maine–Point Arena); 4,500 km sits in the middle |
| 3 | "1 light-year = 45 m" / "about forty-five meters" (spoken 0:16; screen; description) | OK | https://en.wikipedia.org/wiki/Light-year (exactly 9,460,730,472,580.8 km) · https://svs.gsfc.nasa.gov/vis/a010000/a014100/a014142/script_32675_00.html (9.461 trillion km) | 45.000 m |
| 4 | Sun "6.6 µm" (screen 0:04) | OK | https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html (radius 695,700 km) · https://science.nasa.gov/sun/facts (diameter ≈ 1.4 million km) | 6.62 µm |
| 5 | Red blood cell "≈ 7.7 µm"; "the Sun is smaller than one of your red blood cells" (spoken 0:00; title; description; TikTok caption) | OK. True for a typical cell, by about 14 % in width | https://bionumbers.hms.harvard.edu/bionumber.aspx?id=108239 (7.7 µm) · https://bionumbers.hms.harvard.edu/bionumber.aspx?id=100509 (7.81 ± 0.63 µm) · https://en.wikipedia.org/wiki/Red_blood_cell (6.2–8.2 µm) | Sun = 86 % of a 7.7 µm cell |
| 5b | The same claim taken as overall size, not width (not stated in the video) | NOTE, not an error: comparing sizes by diameter is the normal convention and the widths are shown on screen. But "smaller" is true for width only | https://en.wikipedia.org/wiki/Red_blood_cell (volume about 90 fL; thickness 2–2.5 µm) · https://my.clevelandclinic.org/health/diagnostics/24641-mcv-blood-test (normal 80–100 fL) · https://en.wikipedia.org/wiki/Mean_corpuscular_volume (80–100 fL) | The scaled Sun is a ball of 152 µm³; a red cell is a disc of 80–100 µm³. Sun = 1.5–1.9 × the cell's volume, and 6.6 µm thick against 2–2.5 µm |
| 6 | Earth "≈ 61 nm" (screen 0:07) | OK | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html (mean radius 6,371.0 km; equatorial 6,378.137 km) · https://imagine.gsfc.nasa.gov/features/cosmic/earth_info.html (12,756 km) | 60.6 nm (60.7 equatorial) |
| 7 | "Flu virus 85–120 nm"; "Earth is smaller than a flu virus" (spoken 0:07; screen; description) | OK | https://www.ncbi.nlm.nih.gov/books/NBK8611/ (80–120 nm) · https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101585 (85–120 nm) · https://micro.magnet.fsu.edu/cells/viruses/influenzavirus.html (80–120 nm) | Earth = 51–76 % of the virus |
| 8 | Earth "0.71 mm" / "less than one millimeter from the Sun" (spoken 0:09; screen; description) | OK | Earth fact sheet above (149.598×10⁶ km) · https://science.nasa.gov/sun/facts (150 million km) | 0.712 mm |
| 9 | "Neptune's orbit ≈ 4.3 cm"; solar system out to Neptune "about as wide as a golf ball" (spoken 0:12; screen; description) | OK | https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html (30.069 au; 4,514.953×10⁶ km) · https://science.nasa.gov/neptune/facts/ (4.5 billion km, 30 au) · https://www.astronomy.com/science/neptune/ (4.5 billion km) | Orbit diameter 4.28 cm (4.30 cm with the fact sheet's km value) |
| 10 | "golf ball 4.27 cm" (screen 0:12) | OK | https://www.randa.org/roe/the-rules-of-equipment/part-4-conformance-of-balls · https://www.usga.org/etc/designs/usga/content/rule-book/rule-14324.html (both: not less than 1.680 in / 42.67 mm) | 4.267 cm; orbit = 1.003–1.007 × ball |
| 11 | Nearest star "≈190 m", "about two football fields away" (spoken 0:20; screen; description) | OK | https://imagine.gsfc.nasa.gov/features/cosmic/nearest_star_info.html (4.25 ly) · https://en.wikipedia.org/wiki/Proxima_Centauri (4.25 ly) · https://earthsky.org/astronomy-essentials/proxima-centauri-our-suns-nearest-neighbor/ (4.22 ly) · field: https://www.houstontexans.com/news/football-basics-the-field-2674471 (100 yd + two 10-yd end zones) · https://en.wikipedia.org/wiki/Yard_lines (100 yd = 91.44 m; 160 ft wide) | 191.1 m = 2.09 fields (1.74 if end zones are counted) |
| 12 | "Every radio signal humanity has ever sent … a bubble about ten kilometers across" (spoken 0:27; screen "≈10 km"; description) | OK (rounded; 9–12 km depending on the start date) | https://www.planetary.org/space-images/extent-of-human-radio-broadcasts ("approximately 200 light years") · https://earthsky.org/space/earths-radio-bubble-extent-of-radio-signals/ (radius 119 ly, diameter 238 ly; first broadcast 1906) | 200 ly → 9.0 km; 238 ly → 10.7 km; from 1895 → 11.8 km |
| 13 | "One dot on the map" / "(radio bubble ≈ 2 px wide)" (spoken 0:33; screen) | OK as a statement (the drawn dot is bigger, see section 2) | from #2 and #12 | 10 km on the 980-px map = 2.2 px |
| 14 | "To cross the galaxy, light needs about a hundred thousand years"; counter ends at "100,000 YEARS" (0:35–0:39) | OK (by definition of #1) | as #1 | 100,000 yr |
| 15 | "about twenty-five United States … you reach Andromeda, the nearest big galaxy" (spoken 0:39; screen "≈ 25 USA-widths", "25 × USA"; description) | OK | https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-31/ (2.5 million ly; "nearest major galaxy") · https://www.space.com/15590-andromeda-galaxy-m31.html (2.5 million ly; "nearest major galaxy") | 25.0 widths (25.4 with 2.537 Mly) = 112,500 km |
| 16 | Observable universe "about 93 billion light-years across" (description) | OK | https://www.britannica.com/topic/observable-universe ("approximately 93 billion light-years in diameter") · https://www.wikiwand.com/en/Observable_universe (93 billion ly; radius 46.5 billion) · https://www.astronomy.com/science/how-vast-is-the-universe-unimaginably-enormous/ | 93×10⁹ ly taken as given |
| 17 | "≈ 4.2 billion km", "Over four billion kilometers" (spoken 0:57; screen; description) | OK | from #3 and #16 | 4.185 billion km |
| 18 | "from the real Sun almost to the real Neptune"; "28 AU" vs "30 AU"; "93% of the real Sun–Neptune distance" (spoken 0:50; screen; description; TikTok caption) | OK | Neptune sources in #9 | 27.97 au; 93.0 % of 30.07 au (92.7 % with 4,514.953×10⁶ km) |
| 19 | "to scale · magnified ≈ 140,000×" (screen 0:03.5–0:07) | **WRONG number, and the drawing is not to scale** | my measurement | Sun disc 221 px of a 1080-px frame = 13–15 mm on a phone for a 6.62 µm object → **≈ 2,000–2,200×**. 140,000× needs a 4.5 m wide screen. Zoom relative to the opening map would be 1.5×10¹¹. Scale error: see section 2 |
| 20 | "to scale · magnified ≈ 20 million×" (screen 0:07–0:09) | **WRONG number** (the drawing itself is to scale) | my measurement | Earth disc 315 px = 19–21 mm on a phone for 60.6 nm → **≈ 310,000–350,000×**. 20 million× needs a 4.2 m wide screen. Zoom relative to the map would be 2.4×10¹³ |
| 21 | Title: "If the Milky Way Were as Wide as the USA, the Sun Would Be Smaller Than a RED BLOOD CELL" | OK (91 characters) | #1–#5 | 6.62 µm vs 7.7 µm |
| 22 | Description "Scale: … (NASA's figure; some studies put the disk larger, which would make everything even smaller)" | OK but one-sided: the 87,400 ly measurement would make the Sun about the same size as the cell | Milky Way sources in #1 | With 87,400 ly the Sun is 7.3–7.8 µm (0.95–1.02 × the cell) |
| 23 | Description "Drawn to scale: the Sun vs a red blood cell, Earth vs a flu virus, the Earth–Sun gap, Neptune's orbit vs a golf ball, the nearest-star distance, the radio bubble, the 25-USA spacing to Andromeda, and the real solar-system distances" | **First item false**; the rest true (radio bubble: true in the 10 km view, the map dot is enlarged) | my measurements, section 2 | see section 2 |
| 24 | Thumbnail "IF THE MILKY WAY WERE AS WIDE AS THE USA… THE SUN < 1 BLOOD CELL" | OK for red (and white) cells; imprecise, since platelets are smaller than the scaled Sun | #5 · https://www.britannica.com/science/blood-biochemistry/Platelets-thrombocytes (platelets 2–4 µm, "the smallest cells of the blood") | 6.62 µm vs 7.7 µm red cell; vs 2–4 µm platelet |
| 25 | Thumbnail "to scale" box (Sun and red blood cell) | **NOT TO SCALE** | my measurement | Sun 284 px, cell 411 px: ratio 1.45, must be 1.16 |
| 26 | Description source list (NASA, Space.com, Britannica, Astronomy.com, BioNumbers, R&A, EarthSky, Planetary Society) | OK. I found a page on each site that supports the figure it is used for | URLs above | – |

## 2. Drawings: measured pixels (1080×1920 frames)

| Scene (label on screen) | Measured | Needed | Status |
|---|---|---|---|
| Sun vs red blood cell, close-up 0:03.5–0:07 ("to scale") | Sun disc 221 px. Cell silhouette: long axis 320 px, short axis 262 px. Long axis ÷ Sun = **1.45** | 7.7 ÷ 6.62 = **1.16** → cell long axis 257 px | **NOT TO SCALE**: the cell is drawn as 9.6 µm, +25 %. Only its foreshortened short axis matches 7.7 µm; a tilted disc's true diameter is its long axis. Other measures are also too big: bounding box 311 × 283 px (+21 % and +10 %), area-equivalent diameter 293 px (+14 %). The picture shows the Sun at 69 % of the cell's width; the truth is 86 % |
| Same pair in the opening inset 0:00–0:03.3 and the closing loop shot 1:05.7–1:07.3 (no label) | Sun 76 px, cell 112 px (ratio 1.47) | cell 88 px | same error |
| Same pair on the thumbnail ("to scale") | Sun 284 px, cell 411 px (ratio 1.45) | cell 330 px | **NOT TO SCALE** |
| Earth vs flu virus 0:07–0:09 ("to scale") | Earth 315 px → 5.19 px/nm. Virus with spikes 523 px = 101 nm. "50 nm" bar 260 px → Earth = 60.5 nm | virus 85–120 nm; Earth 60.6 nm | OK |
| Earth–Sun gap 0:09–0:12 ("distance to scale · dots enlarged") | Ruler 0→1 mm = 900 px. Sun–Earth dots 639 px = 0.710 mm. Orbit arc radius 638 px, centred on the Sun | 0.712 mm | OK |
| Neptune's orbit on the golf ball 0:12–0:16 (description: to scale) | Ball 702 px. Neptune ring 709 px (1.010 × ball). Uranus, Saturn, Jupiter and Mars rings each within 1 px of the right radius | 1.003–1.007 × ball | OK |
| "1 light-year = 45 m" beside the field 0:16–0:20 | 10-yard lines every 137.0 px → 14.98 px/m. "45 m" line 674 px = 45.0 m. Field 100 yd × 160 ft | 45 m | OK ("golf ball (enlarged)" is honest) |
| Nearest star 0:20–0:24 ("distance to scale · star dots enlarged") | Two 100-yd fields 732 px → 4.003 px/m. Sun→Proxima 764 px = 190.9 m | 191.1 m | OK |
| Radio bubble 0:27–0:34 ("≈ 10 km across") | Bubble 760 px = 10 km. "Sun + the two fields (≈200 m)" dot 11 px = 145 m | 200 m = 15 px | OK (approximately) |
| Dot on the map 0:34–0:39, 0:59–1:02 ("radio bubble ≈ 2 px wide") | Dot drawn 7 px wide = 32 km | 10 km = 2.2 px | Caption true, marker enlarged with no "enlarged" note (suggestion 4) |
| Opening map ("galaxy: illustration") | Map 981 px, arrow 980 px, galaxy disc fades out at ≈ 490 px radius. "You are here" marker 226 px from the centre = 23,100 ly | Sun 26,000–27,000 ly = 255–265 px | Label truthful. Marker about 12–15 % too close to the centre (suggestion 5) |
| Andromeda 0:39–0:46 ("spacing to scale · galaxies are illustrations") | 25 tiles, pitch 36.96 px. Milky Way core to Andromeda core 923.7 px = 24.99 USA-widths | 25.0 | OK |
| Reveal 0:50–0:59 ("the REAL solar system · distances to scale · planets enlarged") | 30.11 px/au. Jupiter 5.20, Saturn 9.58, Uranus 19.18 au. Universe bar ends at 27.9 au = 92.8 % of the way to Neptune | 5.20, 9.58, 19.19 au; 27.97 au, 93.0 % | OK (the Sun disc is also enlarged, 2.5 au wide) |

## 3. Hook and labels

- **Hook: honest.** The title, the first spoken line and the first frame all state the same claim, the scale basis is on screen from frame 0 ("≈ 4,500 km coast to coast = ≈ 100,000 light-years"), and the promised payoff ("the craziest part") is delivered. No clickbait. The claim holds with NASA's 100,000 ly by a 14 % margin in width. One caveat (row 5b): it is a width comparison. As a ball, the scaled Sun has more volume than a red blood cell, so "about the size of" would be the wording that is true by every measure (suggestion 1).
- **"Illustration" labels: truthful.** "galaxy: illustration" and "galaxies are illustrations" are accurate.
- **"To scale" labels:** truthful everywhere except the Sun-vs-red-blood-cell graphic (video close-up, thumbnail, and the description's "Drawn to scale" list).
- **"Enlarged" labels:** truthful ("dots enlarged", "star dots enlarged", "golf ball (enlarged)", "planets enlarged").

## 4. Pronunciation (phonemes.txt, Kokoro am_puck)

No mispronunciations found. I read all 19 lines of phonemes: numbers are spelled out and correct ("fˈɔːɹɾifˈaɪv", "twˈɛntifˈaɪv", "hˈʌndɹɪd θˈaʊzənd", "fˈɔːɹ bˈɪliən"); units and names are standard American ("mˈɪlɪmˌiːɾɚ", "kɪlˈɑːmɪɾɚz", "nˈɛptuːn", "ændɹˈɑːmɪdə", "ɡˈælɐksi", "wˈɪtθ").

Cross-check on the actual audio (pocketsphinx, run separately): free recognition returned the script almost word for word, including "forty five meters", "two football fields", "ten kilometers", "a hundred thousand years", "twenty five united states", "andromeda", "neptune" and "four billion kilometers". Phone-level recognition heard an r-coloured vowel in Earth, observable, universe, version and word, so the "ɜː" notation is spoken the American way.

## 5. Length and first word

- ffprobe: **67.333 s** (video 67.333 s, audio 67.318 s). Inside 61.0–75.0 s. OK.
- First word: the "Sh" of "Shrink" starts at about **0.04 s**, its vowel at about 0.18 s. Forced alignment puts "shrink" at 0.00–0.35 s. OK.
- The last line ("It all starts when you…", 65.8–66.8 s) loops cleanly into the first line; the picture cuts back to the opening shot at 65.73 s (frame 1972) and holds it to the end.
- I also compared all 2,020 frames with the half-second samples: the only frames that differ are the short cross-fades at scene changes, so no on-screen text was missed.

---

## Required fixes (round 1)

Status after round 3: both are done. Fix 2 was done in round 2. Fix 1 took two rounds: the cell faced the right way in round 2 but was still 22 % too wide, and it measures to scale in round 3.

1. **Redraw the Sun-vs-red-blood-cell graphic so it really is to scale** (close-up 0:03.5–0:07, opening inset 0:00–0:03.3, closing loop shot 1:05.7–1:07.3, and the thumbnail).
   - Now: the cell's longest dimension is 1.45 × the Sun's diameter (close-up 320 px vs 221 px). That draws a 9.6 µm cell beside a 6.6 µm Sun.
   - Must be: longest dimension of the cell = 7.7 ÷ 6.62 = **1.16 × the Sun's diameter**.
     - Close-up: Sun 221 px → cell **257 px** (now 320 px). Scale the cell sprite to 80 %.
     - Opening and loop inset: Sun 76 px → cell **88 px** (now 112 px).
     - Thumbnail: Sun 284 px → cell **330 px** (now 411 px).
   - What that will look like: if the current tilted sprite is simply shrunk, its silhouette becomes about 257 × 210 px beside a 221 px Sun, so the two look the same size. That is the honest picture of a tilted cell.
   - Clearest version: show the cell face-on as a round disc 1.16 × the Sun's diameter, so the 6.6 µm vs 7.7 µm width difference is visible and there is no foreshortening to argue about.
   - If it is not redrawn (second best, because the picture would still show a bigger gap than the two printed numbers): change "to scale" to "not to scale" on the close-up caption and on the thumbnail, and delete "the Sun vs a red blood cell," from the description's "Drawn to scale:" sentence.

2. **Remove or correct the two magnification figures.**
   - 0:03.5–0:07: change "to scale · magnified ≈ 140,000×" to **"to scale · hugely magnified"** (or "to scale · about 2,000× life-size on a phone").
   - 0:07–0:09: change "to scale · magnified ≈ 20 million×" to **"to scale · hugely magnified"** (or "to scale · about 300,000× life-size on a phone").
   - Reason: 6.6 µm × 140,000 = 92 cm and 61 nm × 20 million = 1.2 m, but the discs are 1.3–2 cm on a phone. The two printed figures only work on a screen about 4.5 m wide; they look like a factor-of-a-million unit slip from the map zoom (1.5×10¹¹ and 2.4×10¹³).

## Suggestions (optional, not blocking; from round 1)

1. **Substantive, not a style note: say that the red-blood-cell comparison is about width.** The scaled Sun is a 6.6 µm ball (152 µm³); a red cell is a disc about 7.7 µm wide but only 2–2.5 µm thick (80–100 µm³). So the Sun is narrower than the cell, not smaller in bulk. Cheapest wording:
   - close-up labels: "6.6 µm wide" and "≈ 7.7 µm wide";
   - description: "The Sun becomes narrower than one of your red blood cells (6.6 µm vs about 7.7 µm across)".
   - The title and narration can stay as they are (size by diameter is the usual convention), or use "about the size of a red blood cell", which is true by every measure and for every published galaxy size.
2. Thumbnail headline: "THE SUN < 1 BLOOD CELL" → "THE SUN < 1 RED BLOOD CELL", to match the title and the video. Platelets (2–4 µm) are smaller than the scaled Sun.
3. Thumbnail: the "galaxy: illustration" label is hidden behind the "1" of the headline and cannot be read. Move it clear of the text.
4. Map dot (0:34–0:39 and 0:59–1:02): the caption says "radio bubble ≈ 2 px wide" but the dot is 7 px. Draw it 2 px, or change the caption to "(radio bubble ≈ 2 px wide · dot enlarged)". This also keeps the description's "drawn to scale: the radio bubble" strictly true.
5. "You are here" marker: it sits 23,100 ly from the galactic centre; the Sun is 26,000–27,000 ly out (https://imagine.gsfc.nasa.gov/features/cosmic/milkyway_info.html: about 8 kpc; https://www.space.com/19915-milky-way-galaxy.html: about 26,000 ly; https://en.wikipedia.org/wiki/Milky_Way: about 27,000 ly). Move it about 30–38 px farther from the centre (to 255–265 px from the bulge centre).
6. Clipped labels: "30 AU" runs off the right edge of the frame (reads "30 AL", 0:54–0:59); the "1 mm" on the ruler runs past the ruler's end and its last letter disappears on the dark background (0:09–0:12). Move both left.
7. Reveal caption: "planets enlarged" → "Sun and planets enlarged" (the Sun disc is 2.5 au wide on that line).
8. Description caveat, to be even-handed: "Scale: Milky Way ≈ 100,000 light-years (NASA's figure; published estimates run from about 87,000 to more than 150,000. At the low end the Sun would be about the size of a red blood cell, at the high end far smaller)."
9. End card (1:02–1:06): the layout reads "VIRUS UNIVERSE / or / COMMENT ONE WORD". Put "or" between the two words. "UNIVERSE" also ends 17 px from the right edge, under the platform buttons.
10. Safe zones: the scale caption "≈ 4,500 km coast to coast = ≈ 100,000 light-years" sits at about 81–85 % of the frame height, where the Shorts and TikTok caption overlays usually cover it. It is the basis of the whole video; move it up.

## Method

- Rounds 2 and 3: the same measurements re-run on the new files, plus a sample-by-sample comparison of the 135 half-second frames, the thumbnail and the decoded audio with the previous round, and a rescan of all 2,020 frames for cuts.

- Frames: frame 0 plus one frame every 0.5 s (135 frames), all read; measurements on frames 0, 150, 240, 330, 360, 450, 570, 660, 990, 1020, 1350 and 1770 and on `thumbnail.jpg`.
- Arithmetic and pixel measurements: `check_compute.py` in this folder (`python3 check_compute.py`; needs ffmpeg, numpy, scipy, Pillow; the speech part runs only if pocketsphinx is installed).
- Magnification depends on the display; I used a phone showing the 1080-px frame 65–72 mm wide.
- Not checked: I could not listen to the audio myself; pronunciation rests on the phoneme file plus automatic recognition.
