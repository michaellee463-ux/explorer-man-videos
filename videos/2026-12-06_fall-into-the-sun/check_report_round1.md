# Fact-check report: "If Earth Stopped Orbiting, How Long Until We Hit the Sun?"

Checked: `fall-into-the-sun.mp4`, `thumbnail.jpg`, `script_for_check.md`, `copy.md`.

## Verdict: PASS WITH FIXES

Every headline number in the video reproduces from an independent free-fall calculation and from primary sources. No clickbait: the hook question is answered truthfully at 49.4 s (about 65 days). Three items need fixing before posting; none requires restructuring the video.

## What was and was not verified

- **Verified by calculation:** all times, speeds, distances, angular sizes and sunlight ratios (radial Kepler free fall, IAU constants).
- **Verified by pixel measurement:** all five drawings claimed to be to scale, on full-resolution frames.
- **Verified against sources:** NASA, NSSDCA, JPL, IAU and the four secondary sources named in the description.
- **Not verified: the spoken words.** No speech recognition was available. The audio contains 26 speech segments whose boundaries match the script's start times to within about 0.05 s, so the line structure matches, but the words were checked only from the phoneme strings.
- **Process note:** one command I issued was blocked. It tried to read a file outside the package folder and to probe for installing a speech-recognition package; neither was in the brief. Nothing was installed and nothing outside the package was read.
- Web pages were read through a summarising fetch tool, some from stored copies; quotes below are as that tool returned them.

## File checks

| Item | Result |
|---|---|
| Duration | 70.08 s (limit 61.0–75.0 s): OK |
| Format | 1080×1920, 30 fps, H.264 + AAC mono: OK |
| Frame 0, 1.0 s, last frame | Identical hook card; loops cleanly: OK |
| Thumbnail | 1080×1920, same as frame 0, same scale (Sun 3,267–3,272 px, Earth 30–31 px): OK |

## Claims table

Constants used: AU = 149,597,870,700 m; GM☉ = 1.3271244×10²⁰ m³/s²; R☉ = 695,700 km; Earth mean radius 6,371.0 km.

| # | Claim (where) | My value | Source | Result |
|---|---|---|---|---|
| 1 | Earth moves sideways at about 67,000 mph; about 30 km/s (spoken, screen, copy) | 29.78 km/s = 66,616 mph | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html ; https://www.nasa.gov/solar-system/its-surprisingly-hard-to-go-to-the-sun/ | OK |
| 2 | "Almost entirely sideways" (screen) | NASA: "almost entirely sideways relative to the Sun" | https://www.nasa.gov/solar-system/its-surprisingly-hard-to-go-to-the-sun/ | OK |
| 3 | "It's falling right now. It just keeps missing." | Baird: "the earth is continually falling towards the sun and missing it" | https://wtamu.edu/~cbaird/sq/2013/07/01/why-doesnt-the-earth-fall-down/ ; https://howthingsfly.si.edu/ask-an-explainer/why-doesnt-earth-move-towards-center-its-circular-path | OK |
| 4 | Day 1: falls about 22,000 km, under 2 Earth-widths | 22,135 km = 1.74 widths | calculation; Earth radius from NSSDCA Earth fact sheet | OK |
| 5 | Earth is 12,742 km wide | 2 × 6,371.0 km = 12,742 km (mean; equatorial is 12,756) | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html | OK |
| 6 | Mercury about 15½ days | 15.54 d | distances: https://nssdc.gsfc.nasa.gov/planetary/factsheet/index.html ; https://ssd.jpl.nasa.gov/planets/approx_pos.html | OK |
| 7 | Venus almost 40 days | 39.71 d | same | OK |
| 8 | Mars about 4 months / about 121 days | 121.4 d = 3.99 months | same | OK |
| 9 | Jupiter about 2 years / ≈2.1 years | 2.10 yr | same | OK |
| 10 | Saturn over 5 / ≈5.2 years | 5.21 yr (JPL distance) to 5.24 yr (NSSDCA distance) | same | OK |
| 11 | Neptune about 29 years | 29.15 to 29.31 yr | same | OK |
| 12 | Crosses Venus's orbit around day 41 | day 41.16 | calculation | OK |
| 13 | Halfway about day 53 | day 52.84 (0.5 AU) | calculation | OK |
| 14 | Mercury's orbit on day 57 | day 56.99, at Mercury's mean distance | calculation | OK (mean distance only; see suggestion 3) |
| 15 | Almost 7 times the sunlight / ≈6.7× | 6.67× | inverse square | OK |
| 16 | One day left: Sun ≈5° wide | 4.93° | calculation; today's width 0.533° (1,919″) from https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html?level=1 | OK |
| 17 | One day left: Sun "almost 10 times as wide" (spoken, screen, copy) | 4.93° ÷ 0.533° = **9.25×** | calculation | **WRONG (overstated; fix 1)** |
| 18 | One hour left: Sun ≈36° wide, a fifth of the sky horizon to horizon | 36.2° = 20.1% of 180° | calculation | OK |
| 19 | Impact after about 65 days / 64.56 days / 64.6 days | 64.56 d to the visible surface (64.57 d to the centre) | calculation; https://www.universetoday.com/articles/earth-stopped-orbiting-sun ("about 65 days") ; https://www.smithsonianmag.com/smart-news/if-earths-orbit-stopped-we-would-have-about-month-contemplate-our-doom-180953781/ ("half-past noon on day 64") | OK |
| 20 | Just over 2 months | 2.12 months | calculation | OK |
| 21 | Impact speed about 1.4 million mph / about 616 km/s | 616.2 km/s = 1.379 million mph | calculation; Sun escape velocity 617.6 km/s, https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html?level=1 | OK |
| 22 | NASA: reaching the Sun takes 55 times more energy than reaching Mars | NASA: "It takes 55 times more energy to go to the Sun than it does to go to Mars." | https://www.nasa.gov/solar-system/its-surprisingly-hard-to-go-to-the-sun/ ; https://svs.gsfc.nasa.gov/13017 | OK |
| 23 | "Cancel most of ≈67,000 mph" | must cancel 60,200 mph (90.4%) to reach the visible surface | calculation; NASA: "The only way to get to the Sun is to cancel that sideways motion." | OK |
| 24 | Speed pill winds down to "≈7,000 MPH" (screen, 57.0–57.8 s) | largest sideways speed that still hits the visible surface: **6,411 mph**. At 7,000 mph closest approach is 1.19 solar radii, about 135,000 km above the surface | calculation | **WRONG side of the threshold (fix 2)** |
| 25 | Heat and tides "would start tearing Earth apart in the final minutes" (description) | Tides: fluid Roche distance 1.55 R☉, reached 11.6 min before impact: OK. Heat: the description's own cited source has oceans boiling by day 47 | calculation; https://www.smithsonianmag.com/smart-news/if-earths-orbit-stopped-we-would-have-about-month-contemplate-our-doom-180953781/ | **Half wrong (fix 3)** |
| 26 | Fall-map HUD (day, speed, sunlight) | Earth dot position matches the model at all 18 sampled frames | measurement + calculation | OK |
| 27 | AU and solar radius from IAU | 149,597,870,700 m; 6.957×10⁸ m | https://syrte.obspm.fr/~capitaine/AU.html ; https://www.iau.org/common/Uploaded%20files/IAUGA2015-Resolution-B3-recommended-nominal-conversion.pdf | OK |

## Scale drawings (pixels measured on full-resolution frames)

| Drawing | Claimed | Measured | Result |
|---|---|---|---|
| Hook: Earth vs Sun, 1 : 109 | Earth 30 px, Sun 3,270 px | Earth 30–31 px, Sun 3,266–3,272 px (circle fit to limb) | OK |
| Day 1: drop vs Earth width | 280 px, 487 px | 280 px, 486 px (ratio 1.736; true 1.737) | OK |
| Fall map, 1 AU = 1,150 px | Mercury 445, Venus 832, Earth 1,150 px; Sun radius 5.3 px | 444.5, 830.5, 1,149 px; Sun core about 5.5–6 px | OK |
| Sky: 27 px per degree | 133 px at 24 h, 977 px at 1 h, today's Sun 14 px | 131–133 px, 976 px, today's Sun about 16 px | OK; today's dot about 1.6 px wide |
| NASA bars 1 : 55 | 19 px vs 1,050 px | Mars 20–21 px, Sun 1,050–1,051 px (ratio 50–52.5) | Within 1–2 px; see suggestion 5 |

Labels are honest: the orbit diagram, planet icons and landscape are marked as illustrations or not to scale.

## Pronunciation (from phoneme strings)

All 26 lines read correctly. Numbers, planet names and "NASA" are right. One minor item: "Earth's" is given as `ˈɜːθz` (voiced z); standard is `ˈɜːθs`. Unlikely to be noticed before "number".

## Required fixes

1. **"Almost ten times" overstates 9.25×.** Change in all three places:
   - Narration (43.19 s): "One day left: the Sun looks **more than nine times** as wide."
   - On-screen sub: "**more than 9 times** its width in today's sky"
   - Description: "One day out, the Sun looks **more than 9 times** as wide as it does now"
2. **Speed pill end value (57.0–57.8 s).** End the countdown at **"ORBIT SPEED ≈6,000 MPH"** instead of "≈7,000 MPH". The threshold is 6,411 mph; at 7,000 mph the path skims past the visible surface. This is the weakest of the three, since the pill is never explained on screen, but the number shown is on the wrong side.
3. **Description, heat caveat.** Replace "ignore that the Sun's heat and tides would start tearing Earth apart in the final minutes" with: "ignore what the Sun would do to Earth on the way in: the heat would make the surface unlivable long before impact, and tides would start pulling Earth apart in the final minutes".

Also confirm one thing I could not check: the Instagram caption says "Full videos on YouTube … (link in bio)". If the channel has no longer videos, use the TikTok wording ("More mind-blowing science on YouTube").

## Optional suggestions

1. **Mercury caption vs HUD.** While the headline reads "≈6.7× · almost 7 times as strong" (39.0–43.2 s), the live HUD runs on to "DAY 58 · SUNLIGHT ×8.6". Both are right for their own moment, but they look contradictory on pause. Freeze or hide the HUD at the crossing.
2. **HUD day counter rounds down.** It shows "DAY 52" under the "≈DAY 53 ONLY HALFWAY" headline.
3. **Add a mean-distance note to the description.** Earth's 64.56 days is from exactly 1 AU; from its real distance it is 62.9 days (January) to 66.2 days (July). Mercury's real orbit is oval, so the true crossing is day 54 to 59. Suggested: "All distances are averages; depending on the time of year Earth's fall would take 63 to 66 days."
4. **Description: "spans a fifth of the sky"** has no qualifier there. Add "from horizon to horizon"; by area the disc covers about 5% of the sky.
5. **Tighten two small elements** to their stated sizes: Mars bar to 19 px, today's-Sun dot to 14 px.
6. **"SUN (to scale)" on the map.** Only the white core is to scale; the orange glow is about 8 times wider. Consider "white dot to scale".
7. **Earth's lighting.** In the hook and day-1 shots Earth is lit from the left while the Sun is below. The Earth texture also does not show real continents.
8. **Orbit direction.** The diagram shows Earth going clockwise (a view from the south); the usual convention is counterclockwise.
9. **Phoneme:** `ˈɜːθz` → `ˈɜːθs`.
10. **Uranus is missing from the ladder** (about 15 years). Not an error, but expect comments.
11. **Source credit.** The Universe Today article is by Fraser Cain, citing Rothstein's calculation.
12. **End card (69.0–69.5 s).** The headline wraps to "DAYS · MONTHS ·" / "YEARS" with a dangling separator.
