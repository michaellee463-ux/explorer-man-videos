# Independent fact-check — 2026-12-04 "planets as close as the Moon" Short

**Current status (Round 2): PASS** — both required fixes are verified in the regenerated video; see section 9. Sections 1–8 below are the Round 1 report, kept as written.

**Round 1 verdict: PASS WITH FIXES** — 2 required fixes (one drawing, one wording). Every source number checks out against NASA; nothing is a myth; hook, title and thumbnail are honest.

Checked from scratch using only `planets-as-close-as-moon.mp4`, `thumbnail.jpg`, `script_for_check.md` and `copy.md`. Not opened: `facts.md`, `compute.py`, `compute_output.txt`, `build/`.

## 1. Technical

| Item | Result |
|---|---|
| Duration (ffprobe) | 67.87 s — inside 61.0–75.0 s. OK |
| Video | 1080×1920, 30 fps, H.264, 2036 frames |
| Audio | AAC mono 24 kHz, 67.84 s (video 67.87 s) — present, duration matches. OK |
| Frames looked at | frame 0, last frame (67.83 s), one per second (68), exact frames every 0.5 s (136), plus 0.1–0.2 s steps around transitions |

## 2. Claims

Own calculation, all at 384,400 km centre-to-centre. Moon = 0.5179° wide. Angular widths are given as a range: flat-disc formula 2·atan(R/d) to exact sphere formula 2·asin(R/d).

| # | Claim (spoken / on screen / copy) | Verified value | Sources | Result |
|---|---|---|---|---|
| 1 | Moon is 384,400 km away | Semimajor axis 0.3844×10⁶ km (perigee 363,300, apogee 405,500) | [2] | OK |
| 2 | Moon 3,475 km across | 3,475 km (mean radius 1,737.4 km) | [1][2] | OK |
| 3 | Mercury 4,879 km, "about 1.4 Moons wide" | 4,879 km → 1.404 | [1] | OK |
| 4 | Mars 6,792 km, "almost two" | 6,792 km → 1.955 | [1] | OK |
| 5 | Venus 12,104 km, "about three and a half" | 12,104 km → 3.483 | [1] | OK |
| 6 | Neptune 49,528 km, "just over fourteen" | 49,528 km → 14.25 (angular 14.23–14.26) | [1][13] | OK |
| 7 | Uranus 51,118 km, "almost fifteen", "a touch wider than Neptune" | 51,118 km → 14.71 (angular 14.69–14.72); 1,590 km wider than Neptune | [1][12] | OK |
| 8 | Jupiter 142,984 km, "about forty times wider" (hook, title, thumbnail, description, badge) | 142,984 km → 41.15 by diameters; 21.07°–21.44° → 40.7–41.4 Moons | [1][3] | OK |
| 9 | "≈21° across", "two fists", one fist ≈10° | 21.1°–21.4° → 2.1 fists; fist at arm's length ≈10° | [9][10][11] | OK |
| 10 | "More sky than 1,600 full Moons" (spoken, heading, "1,600+" counter, description) | Jupiter as a sphere of its equatorial diameter: 1,651–1,708. Real, flattened Jupiter (71,492 × 66,854 km) seen equator-on, as drawn: 1,583 (small-angle) to 1,600 (exact solid angle, two independent integrations). "More than" is not safe; "about 1,600" is true under every model | [3][8] | **FIX** |
| 11 | "roughly 318 times Earth's mass" | 317.83 | [3] | OK |
| 12 | "we would effectively be its moon"; balance point "about 1,200 km from Jupiter's centre, deep inside it" | Barycentre 384,400 ÷ 318.83 = 1,206 km from Jupiter's centre (1.7% of its radius). Earth would sit outside Jupiter's Roche limit (~108,000 km) and deep inside its Hill sphere, so it would orbit Jupiter (period ≈37 h) | [3] | OK |
| 13 | "Jupiter isn't even the widest" / "one is wider than Jupiter" | Saturn's main rings 273,550 km > 142,984 km | [1][5] | OK |
| 14 | "Saturn's globe is smaller than Jupiter", 120,536 km | 120,536 km < 142,984 km | [1][4] | OK |
| 15 | Badge "≈34× the Moon's width" (Saturn's globe) | 34.69 by diameters; angular 34.4–34.8 | [1][4] | OK (≈35 is the nearer rounding; optional) |
| 16 | "main rings, edge to edge: 273,550 km" | A-ring outer edge radius 136,780 km (NSSDCA) / 136,770 km (PDS) → 273,560 / 273,540 km | [5][6] | OK (within 10 km) |
| 17 | Rings "about seventy-five Moons, edge to edge", "≈75×" | 39.17° face-on → 75.6 Moons (the minimum); 78.7 by plain diameters; up to 80.5 near edge-on (≈79.8 at the ~20° tilt drawn) | [5][6] | OK (conservative) |
| 18 | "about four fists", "≈39° across", "about 44%", "almost halfway from the horizon to straight overhead" | 39.2° (up to 41.7° with tilt) → 3.9–4.2 fists; 43.5–46% of 90° | [9][10][11] | OK |
| 19 | "the Sun's radius is 695,700 km" | 695,700 km; IAU nominal 6.957×10⁸ m | [7][8] | OK |
| 20 | "At the Moon's distance… you'd be inside the Sun" | 695,700 km > 384,400 km (and > apogee 405,500 km) | [2][7] | OK |
| 21 | "Moon's whole orbit would fit inside it… about 300,000 km to spare"; "≈311,000 km to spare all round"; "Sun ≈1.8× as wide as the Moon's orbit" | 695,700 − 384,400 = 311,300 km (290,200 km at apogee); 1.81 | [2][7] | OK |
| 22 | "smallest first" ladder order | 4,879 < 6,792 < 12,104 < 49,528 < 51,118 < 142,984 < 273,550 (Saturn counted with rings, as the video explains) | [1][5] | OK |
| 23 | Title, TikTok and Instagram captions | Same numbers as rows 8, 9, 18, 20 | — | OK |
| 24 | YouTube description | Same numbers; contains "more sky than 1,600 full Moons" | — | **FIX** (row 10) |

Sources:
1. NASA NSSDCA Planetary Fact Sheet (metric) — https://nssdc.gsfc.nasa.gov/planetary/factsheet/index.html
2. NASA NSSDCA Moon Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html
3. NASA NSSDCA Jupiter Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html
4. NASA NSSDCA Saturn Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html
5. NASA NSSDCA Saturnian Rings Fact Sheet (updated 19 April 2022) — https://nssdc.gsfc.nasa.gov/planetary/factsheet/satringfact.html
6. PDS Ring-Moon Systems Node, Vital Statistics for Saturn's Rings — https://pds-rings.seti.org/saturn/saturn_rings_table.html
7. NASA NSSDCA Sun Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
8. IAU 2015 Resolution B3 (nominal solar and Jovian radii) — https://www.iau.org/common/Uploaded%20files/IAUGA2015-Resolution-B3-recommended-nominal-conversion.pdf
9. EarthSky, sky measurements by hand — https://earthsky.org/astronomy-essentials/sky-measurements-degrees-arc-minutes-arc-seconds/
10. timeanddate, measuring the sky by hand — https://www.timeanddate.com/astronomy/measuring-the-sky-by-hand.html
11. NASA Science skywatching FAQ ("For 10 degrees, hold up a fist") — https://science.nasa.gov/skywatching/faq
12. NASA NSSDCA Uranus Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/uranusfact.html
13. NASA NSSDCA Neptune Fact Sheet — https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html

## 3. Drawing measurements

Method: background-subtracted frames, sub-pixel edge fits. Planet width is the full disc including the unlit limb. "Moon disc" is the solid Moon only; "marker" is the Moon as it appears, disc plus its bright dashed outline.

### 3a. Sky scenes ("sizes in the sky to scale")

| Scene (time) | Planet px | Moon disc px | Ratio, disc | True ratio | Off vs true | Off vs label | Marker px | Ratio, marker |
|---|---|---|---|---|---|---|---|---|
| Mercury (10.5–13.0 s) | 362.6 | 257.8 | 1.407 | 1.404 | +0.2% | +0.5% | 265.8 | 1.36 |
| Mars (13.0–14.9 s) | 383.8 | 195.6 | 1.962 | 1.955 | +0.4% | −1.9% | 203.6 | 1.89 |
| Venus (14.9–16.7 s) | 468.1 | 133.8 | 3.499 | 3.483 | +0.5% | 0.0% | 140.8 | 3.33 |
| Neptune (16.7–19.3 s) | 588.1 | 42.5 | 13.83 | 14.25 | −3.0% | −1.2% | 48.5 | 12.1 |
| Uranus (19.3–21.1 s) | 591.6 tall, 579.3 wide | 41.0 | 14.45 tall, 14.15 wide | 14.71 | −1.8% / −3.8% | −3.7% / −5.7% | 47.0 | 12.6 |
| Jupiter (0–7.8 s, 21.1–39.7 s, loop, thumbnail) | 883.8 | 23.05 | 38.3 | 40.7–41.4 | −5.8% to −7.4% | −4.2% | 29.1 | 30.4 |
| Saturn's globe (39.7–42.0 s) | 723.2 | 22.0 | 32.8 | 34.4–34.8 | −4.6% to −5.7% | −3.4% | 28.0 | 25.8 |
| Saturn's rings (42.0–50.1 s, 61.6–66.5 s) | 998.0 | 13.9 | 71.6 | 75.6–78.7 | −5.3% to −9.0% | −4.5% | ≈19.5 | ≈51 |

- Mercury, Mars and Venus are to scale within 0.5%, and within 5% even counting the dashed outline. **OK.**
- From Neptune on, the Moon becomes a small flat grey dot. Its solid disc is about 1 px too large every time, so the planets come out 2–9% too small against it: inside 5% of the rounded on-screen labels, but outside 5% of the true ratios for Jupiter and the rings.
- The 3 px white dashed outline hugs that dot and is brighter than it, so the marker reads as 29 px (Jupiter scenes and thumbnail), 28 px (Saturn's globe) and about 19.5 px (rings). Measured the way a viewer sees it, Jupiter is about 30× the Moon marker, not ≈40×, and the rings about 51×, not ≈75×. The error understates the claim, but it is well outside tolerance on frames labelled "to scale". **FIX 1.**
- Uranus is drawn tipped on its side, so its horizontal width is the polar diameter (flattening 0.979 drawn, 0.977 real). Fine.

### 3b. Other proportions

| Check | Measured | Expected | Result |
|---|---|---|---|
| Saturn rings : globe | 998.0 : 439 px = 2.273 | 273,550 : 120,536 = 2.269 | OK |
| "JUPITER'S WIDTH" dashed circle : Saturn's globe (40.5 s) | 880.8 : 723.2 px = 1.218 | 1.186 | OK (+2.7%) |
| Jupiter's flattening as drawn | 825.0 / 883.8 = 0.934 | 0.935 | OK |
| Two-fist bracket on Jupiter (25.5 s) | 2 × 412 px against an 883.8 px disc → 9.8°–10.0° per fist | ≈10° each | OK |
| Four-fist bracket on the rings (48.5 s) | 252–255 px each, 1,014 px total against 998 px rings → 39.8° | 4 × 10° against 39.2° | OK |
| Altitude gauge, yellow "RINGS ≈39°" part | 376 of 860 px = 43.7% | 39.17 / 90 = 43.5% | OK |
| Sun radius : Moon-orbit radius (55–61 s) | 316.3 : 173.0 px = 1.828 | 695,700 : 384,400 = 1.810 | OK (+1.0%) |
| "Inside the Sun" beat (55 s): Sun centre to Earth | 174.3 px = 1.008 orbit radii | 1.000 | OK |

### 3c. Illustration labels

- "sizes in the sky to scale · scene is illustration" is on every sky scene from frame 0 to 51.8 s and again 61.6–66.5 s. It drops out during the 1.3 s loop cross-fade at the end.
- The Sun diagram carries "Moon orbit & Sun to scale · Earth and Moon dots enlarged" throughout. From 51.8 to 54.2 s the Sun is drawn small and labelled "THE SUN, SHRUNK", so the footer's "Sun to scale" is wrong for those 2.4 s. The explicit label keeps it from misleading, so this is optional.
- "JUPITER'S WIDTH", "OVERHEAD 90°", "RINGS ≈39°" and the fist labels are all present.

## 4. Hook, title, thumbnail, myths

- Hook, title and thumbnail all say "≈40× wider"; the real figure is 40.7–41.4. No overstatement.
- "EVERY PLANET, TO SCALE" on the thumbnail is fair: all seven other planets are shown. The thumbnail has the same Moon-marker problem as the hook (fix 1).
- The Sun is never called a planet ("the last one", "one thing on this ladder").
- No myths found. Colours are disclosed as illustration.

## 5. Pronunciation

No misread words or numbers in the phonemes. Checked in particular: "close" /kloʊs/, "one point four", "fourteen" vs "forty", "fifteen", "sixteen hundred", "three hundred eighteen", "seventy-five", "three hundred thousand kilometers", Uranus /ˈjʊɹənəs/, Mercury, Neptune, "arm's length", "horizon", "overhead".

## 6. Audio (proxy only — not listened to)

- No whoosh or transition SFX is described anywhere in `script_for_check.md` or `copy.md`.
- Audio stream exists and matches the video length. Mean −21.3 dB, peak −1.0 dB.
- At each of the 23 scene changes there is a 0.27–0.64 s stretch where the 300 Hz–3 kHz band sits at its noise floor and the 4–11 kHz band is near silent; only a steady low bed (below 250 Hz) continues under the narration. A whoosh would fill those gaps, so this is consistent with none being present, but it is not a substitute for listening.

## 7. Required fixes

**1. Small Moon marker — redraw it to scale** (0–7.8 s, 16.7–51.8 s, 61.6–67.9 s, and `thumbnail.jpg`)

- Draw the solid Moon disc at the exact to-scale diameter, anti-aliased, with no extra pixel. Either convention below is to scale; the current discs are larger than both.

| Scene | Planet px | Moon disc now | By plain diameter ratio | By flat-disc angular ratio (40.7× / 14.2× / 14.7× / 34.4× / 75.6×) |
|---|---|---|---|---|
| Jupiter scenes and thumbnail | 883.8 | 23.05 px | 21.5 px | 21.7 px |
| Neptune | 588.1 | 42.5 px | 41.3 px | 41.3 px |
| Uranus | 591.6 | 41.0 px | 40.2 px | 40.3 px |
| Saturn's globe | 723.2 | 22.0 px | 20.8 px | 21.0 px |
| Rings | 998.0 | 13.9 px | 12.7 px | 13.2 px |

- Stop the dashed outline from enlarging the Moon whenever the disc is under about 60 px. Remove it and keep the "MOON" label, or draw it inside the disc edge, or draw a 1 px ring with a clear gap of at least 6 px so it reads as a callout.
- Re-export the thumbnail with the same change.

**2. Area claim — change "more than" to "about"**

- Spoken: "It would cover more sky than sixteen hundred full Moons." → **"It would cover about as much sky as sixteen hundred full Moons."**
- On-screen heading: `MORE SKY THAN / 1,600 FULL MOONS` → **`ABOUT AS MUCH SKY AS / 1,600 FULL MOONS`** (keep the sub "by area in the sky, not by width").
- Counter end state: `1,600+ FULL MOONS OF SKY` → **`≈1,600 FULL MOONS OF SKY`**.
- YouTube description: "covering more sky than 1,600 full Moons" → **"covering about as much sky as 1,600 full Moons"**.
- Alternative that keeps "more than": use 1,500 everywhere ("more sky than fifteen hundred full Moons", "1,500+"). That is true under every model.

## 8. Optional polish (not blocking)

- Saturn's globe badge: `≈34×` → `≈35×` (120,536 ÷ 3,475 = 34.7).
- Sun diagram footer from 51.8 to 54.2 s: → "Moon orbit to scale · Sun shown shrunk · Earth and Moon dots enlarged", then back to the current footer once the Sun is full size.
- Description: "We only compare the view, not what the gravity would do." sits oddly beside the "we would effectively become its moon" line. Suggested: "Apart from noting that Earth would end up orbiting Jupiter, we only compare the view, not what the gravity would do."
- "JUPITER'S WIDTH" circle in the Saturn-globe scene: 880.8 px → 858 px for a 723.2 px globe.
- Keep the "sizes in the sky to scale · scene is illustration" footer on through the final loop cross-fade (66.6–67.9 s).
- Heads-up outside the fact-check: the footer labels (y ≈ 1,860 of 1,920) and the altitude gauge (x ≈ 1,056–1,071) sit where the Shorts interface usually overlays text and buttons. Not verified here.

## 9. Round 2 — re-check of the fixes

**Verdict: PASS.** Both required fixes are in and measured; nothing else regressed. One housekeeping item and two small notes are listed at the end; none blocks posting.

Checked: the regenerated `planets-as-close-as-moon.mp4`, `thumbnail.jpg` and `copy.md`, plus `narration.txt` and `phonemes.txt` for the re-voiced line. All 137 frames at 0.5 s steps were looked at, plus frame 0, the last frame and 0.1 s steps around the Sun reveal.

### 9a. Technical

| Item | Result |
|---|---|
| Duration (ffprobe) | 68.47 s — inside 61.0–75.0 s. OK |
| Video | 1080×1920, 30 fps, 2054 frames |
| Audio | AAC mono 24 kHz, 68.44 s — present, duration matches. Mean −21.3 dB, peak −0.9 dB |

### 9b. Fix 1 — small Moon marker

The small marker is now a plain anti-aliased disc with a 2 px tick starting 5 px below it and the "MOON" label. No outline touches the disc.

| Scene (time) | Planet px | Moon disc px (was) | Ratio now (was) | Label | True ratio | Off vs true |
|---|---|---|---|---|---|---|
| Jupiter (2.0 s; same at 0, 4, 6, 22.5, 38 s) | 883.8 | 21.84 (23.05) | 40.5 (38.3) | ≈40 | 40.7–41.4 | −0.5% to −2.2% |
| Neptune (18.0 s) | 588.0 | 41.53 (42.5) | 14.16 (13.83) | ≈14 | 14.25 | −0.6% |
| Uranus (20.5 s) | 591.6 tall | 40.48 (41.0) | 14.62 (14.45) | ≈15 | 14.71 | −0.6% |
| Saturn's rings (44.0 s; same at 45, 48.5, 63.5, 66 s) | 998.0 | 13.20 (13.9) | 75.6 (71.6) | ≈75 | 75.6–78.7 | 0.0% to −4.0% |
| Saturn's globe (42.0 s) | 723.0 | 21.95 (22.0) | 32.9 (32.8) | ≈34 | 34.4–34.8 | −4.3% to −5.4% |
| Thumbnail | 883.7 | 21.86 (23.0) | 40.4 (38.4) | ≈40 | 40.7–41.4 | −0.6% to −2.3% |

- Jupiter, Neptune, Uranus, the rings and the thumbnail are now to scale within about 2% (rings within 4% of the plain diameter ratio). Edge-fit and area-based disc sizes agree to within 0.1 px. **Fixed.**
- With the dashed ring gone, the marker's visible width is the disc itself, so the old 30× / 51× reading no longer exists. **Fixed.**
- Saturn's globe is the one scene that did not move: 32.9× against its "≈34×" badge, −3.1% against the label. Saturn is drawn as one object scaled so the rings are 75.6 Moons wide, which makes the globe 33.3×; the two badges imply 2.2:1 and the real object is 2.27:1, so both cannot be exact in one drawing. This is inside the 5% tolerance against the label, so I am not asking for a change.
- Mercury, Mars and Venus still use the large textured Moon with its dashed outline and are unchanged: 1.407, 1.962, 3.506 (true 1.404, 1.955, 3.483).

### 9c. Fix 2 — area claim

| Where | Now reads | Result |
|---|---|---|
| On-screen heading (26.8–30.3 s) | "ABOUT AS MUCH SKY AS / 1,600 FULL MOONS", sub "by area in the sky, not by width" | OK |
| Counter end state | "≈1,600 FULL MOONS OF SKY" (counts up through 367, 1,010, 1,522) | OK |
| Narration (`narration.txt`) | "It would cover about as much sky as sixteen hundred full Moons." | OK |
| Phonemes (`phonemes.txt`) | ɪt wʊd kˈʌvɚɹ ɐbˌaʊt æz mˈʌtʃ skˈaɪ æz sˈɪkstiːn hˈʌndɹɪd fˈʊl mˈuːnz — no misread | OK |
| YouTube description | "covering about as much sky as 1,600 full Moons" | OK |

The audio could not be listened to. What can be shown: it is identical to Round 1 up to 26.75 s, where this line starts, and from the next line on it is the same narration shifted by 0.60 s (speech-band correlation 0.996–1.000). So exactly one line was re-voiced, and it is 0.6 s longer, as the new wording would be.

### 9d. Other changes

| Change | Measured | Result |
|---|---|---|
| "JUPITER'S WIDTH" ring in the Saturn-globe scene | 856.0 px against a 723.0 px globe = 1.184 (true 1.186; was 1.218) | OK |
| Sun footer during the shrunk-Sun beat (52.4–54.9 s) | "Sun shown shrunk · Earth and Moon dots enlarged" | OK |
| Description gravity line | "Apart from the one line about Jupiter's mass, we only compare the view." | OK |

### 9e. Regression check

- Frame-by-frame differences against Round 1 are confined to the Moon marker and its label, the area heading and counter, the Jupiter's-width ring and its label, and the Sun footer. The "inside the Sun" and "orbit" scenes show no differences at all.
- Sun radius to Moon-orbit radius is still 1.828 (true 1.810). Fist brackets are unchanged (2 × 412 px on Jupiter; 1,014 px across the rings). The altitude gauge reads 43.5%.
- All other headings, subs, badges and ladder labels read the same as in Round 1. Title, captions, tags and hashtags in `copy.md` are unchanged.
- Audio proxy for whooshes: every scene change still has a clean 0.34–0.64 s gap with no mid- or high-frequency energy.

### 9f. Notes (not blocking)

- **`script_for_check.md` was not regenerated.** Its timestamp is still 10:47 and its `area` entry still says "It would cover more sky than sixteen hundred full Moons." with the old "MORE SKY THAN" heading; every other line matches `narration.txt` and `phonemes.txt`. As far as I can tell it is a check file and not something published, so this does not block posting. Regenerate it so the record matches what ships, and before any caption or transcript is built from it.
- The Sun footer switches back to "Moon orbit & Sun to scale" at 54.9 s, about 0.5 s before the Sun finishes growing to full size (55.4 s). Switching it when the growth ends would be tidier.
- Still open from Round 1's optional list: the `≈34×` badge (≈35 is the nearer rounding), and the scale footer dropping out during the final loop cross-fade.
