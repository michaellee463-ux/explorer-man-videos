# Check report: 2026-12-05 Short, "If the Sun Were 1 Inch Away, a Light-Year Would Be a MILE"

Independent pre-publication check, done from scratch on 2026-12-05.
Inputs used: `light-year-one-mile.mp4`, `thumbnail.jpg`, `script_for_check.md`, `copy.md`. Nothing else in the folder was opened.

## Summary

- **Every number and factual claim, spoken and on screen, is correct** (25 spoken lines, all captions, all footers, title, description, captions, tags). Each was recomputed from IAU/SI constants and checked against at least two reputable sources.
- The hook is honest, pronunciation is fine, and the length is in range (68.700 s).
- **Three things must be fixed before posting** (details in "Required fixes"):
  1. The diagram label over Neptune is cut off by the frame edge and reads "NEPTU" for 2.2 s.
  2. The last card does not match the script: "ALL BECAUSE OF / 1 INCH" is never shown, and two titles are superimposed for about 0.8 s at the end.
  3. The description says "the 1,000-step bar [is] to scale"; the bar on screen has 20 segments and is not shown to scale against anything.

## 1. Technical checks

| Item | Finding | Verdict |
|---|---|---|
| Length | ffprobe: container 68.700 s; video 2,061 frames at 30 fps = 68.700 s; audio 68.693 s. Required 61.0–75.0 s. | OK |
| Format | 1080×1920, H.264 yuv420p, 30 fps; AAC mono 24 kHz; peak −0.8 dBFS, no clipping | OK |
| Frame at 0 s and 1.0 s | Identical. Full hook is on screen from the first frame: "IF THE SUN WERE 1 INCH AWAY… / 1 LIGHT-YEAR ≈ 1 MILE", ruler 0–1, "SUN to scale", "EARTH too small to see", footer "Sun speck & 1-inch gap to scale · ruler is illustration" | OK |
| Thumbnail | Same picture as frame 0; uses "≈" | OK |
| Narration vs script | The audio contains 25 line-blocks in the script's order (the two-sentence "race" line shows its internal pause); block lengths track line lengths; the last word ends at 68.4 s, before the file ends. Wording itself was checked from the phoneme list only (see "Limits"). | OK |
| Audio bed | Soft low chord pad under the voice; no broadband "whoosh" transients between lines | OK |

## 2. Constants and method

c = 299,792,458 m/s · 1 au = 149,597,870,700 m (exact, IAU) · Julian year = 365.25 d · 1 inch = 0.0254 m · 1 mile = 1,609.344 m.
Scale of the model: 1 au → 1 inch, i.e. 1 : 5.8897 × 10^12.
Frames: every 0.5 s across the whole video, every frame around animations and all 23 scene changes, exact frames at 0 s and 1.0 s. Pixel positions measured in Python on full-resolution frames.

## 3. Spoken and on-screen claims

| # | Time | Spoken line / on-screen text | My computation | Sources | Verdict |
|---|---|---|---|---|---|
| 1 | 0.2–3.2 s (overlay 0–6.2 s; thumbnail) | "If the Sun were one inch away, a light-year would be about one mile." / IF THE SUN WERE 1 INCH AWAY… 1 LIGHT-YEAR ≈ 1 MILE | 1 ly = c × 365.25 d = 9,460,730,472,580.8 km; ÷ 149,597,870.7 km = 63,241.077 au → 63,241.077 inches = 0.99812 mile (0.188 % short) | https://iauarchive.eso.org/public/measuring/ ; https://www.britannica.com/science/light-year ; https://earthsky.org/astronomy-essentials/how-far-is-a-light-year ; https://www.syfy.com/syfywire/bafact-math-give-him-an-inch-and-hell-take-a-light-year | OK |
| 2 | 4.0–5.9 s | "At that scale, you could walk faster than light." / pill AT THIS SCALE: YOU OUTWALK LIGHT | Model light = 1 inch per 499.005 s = 0.998 mile per year; 3 mph is 26,347 times faster. Framed "at that/this scale" both times | https://ssd.jpl.nasa.gov/astro_par.html ; https://iauarchive.eso.org/public/measuring/ | OK |
| 3 | 6.5–9.7 s | "Why a mile? It's sixty-three thousand, three hundred sixty inches." / 1 MILE 63,360 INCHES · 12 inches × 5,280 feet · INCHES IN A MILE 63,360 | 12 × 5,280 = 63,360 | https://www.nist.gov/document/2026-nist-handbook-44-appendix-c ; https://earthsky.org/astronomy-essentials/how-far-is-a-light-year ; https://www.syfy.com/syfywire/bafact-math-give-him-an-inch-and-hell-take-a-light-year | OK |
| 4 | 10.2–14.3 s | "A light-year is sixty-three thousand, two hundred forty-one Earth-Sun distances." / 1 LIGHT-YEAR 63,241 EARTH–SUN DISTANCES · 1 Earth–Sun distance = 1 astronomical unit (AU) · EARTH–SUN DISTANCES IN A LIGHT-YEAR 63,241 | 63,241.077 | https://iauarchive.eso.org/public/measuring/ ("63,241 au") ; https://www.britannica.com/science/light-year ("63,241 astronomical units") | OK |
| 5 | 14.9–15.8 s | "Almost identical." / 63,360 vs 63,241 ALMOST IDENTICAL · only 0.2% apart · a pure coincidence · ≈ THE SAME NUMBER | 63,360 − 63,241.077 = 118.92 → 0.188 % | as rows 3 and 4 | OK |
| 6 | 16.3–18.2 s | "The Sun becomes a speck, like fine sand." / THE SUN ≈0.24 mm SPECK · about the size of a fine grain of sand · MAGNIFIED · ≈0.24 mm WIDE | Sun diameter 2 × 695,700 km = 0.0093009 au → × 25.4 mm = 0.236 mm. Fine sand = 0.125–0.25 mm | https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html?level=1 ; https://www.iau.org/common/Uploaded%20files/IAUGA2015-Resolution-B3-recommended-nominal-conversion.pdf ; https://science.nasa.gov/sun/facts ; https://pubs.usgs.gov/sir/2008/5093/table3.html ; https://publications.iodp.org/proceedings/331/102/102_t1.htm | OK |
| 7 | 18.7–20.2 s | "Earth... about the size of a bacterium." / EARTH ≈ 1 BACTERIUM · ≈2 micrometers wide, as long as one E. coli · MAGNIFIED · both about 2 µm | Earth mean diameter 12,742 km → 2.163 µm (equatorial 2.166 µm). E. coli ≈ 2 µm long | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html?level=1 ; https://bionumbers.hms.harvard.edu/bionumber.aspx?id=102065 ; https://www.britannica.com/science/bacteria/Diversity-of-structure-of-bacteria | OK |
| 8 | 20.7–22.4 s | "Neptune... around two and a half feet away." / NEPTUNE ≈2.5 FEET AWAY · the farthest planet · ≈30 inches from the Sun · ≈30 INCHES | 30.07 au (mean) → 30.07 in = 2.51 ft; NASA fact sheet 4,514.953 × 10^6 km = 30.18 au → 2.52 ft | https://science.nasa.gov/neptune/facts/ ("eighth and most distant planet", "30 astronomical units") ; https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html ; https://www.britannica.com/place/Neptune-planet (30.1 AU, "outermost planet") | OK for the numbers. The diagram label is clipped: see required fix 1 |
| 9 | 22.9–27.2 s | "Voyager One has flown about forty-nine years. It's roughly fourteen feet away." / VOYAGER 1 ≈14 FEET AWAY · ≈49 years of flight · our most distant spacecraft · ≈14 FEET | Launch 1977-09-05 → 49.25 yr on 2026-12-05. One light-day = 173.14 au from Earth, reached 2026-11-18 → 14.43 ft. From the Sun ≈172.5 au on 5 Dec (one light-day from the Sun on 2027-02-04, speed ≈3.58 au/yr) → 14.38 ft | https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/?linkId=1041005715 ; https://earthsky.org/space/voyager-1-1-light-day-from-earth-november-17-18-2026/ ; https://science.nasa.gov/mission/voyager/voyager-1/?ftag=YHF4eb9d17 ; https://www.britannica.com/topic/Voyager-1 | OK |
| 10 | 27.8–30.5 s | "Guess how many miles wide the observable universe is." / OBSERVABLE UNIVERSE GUESS: ? MILES · how wide at this scale? answer at the end | Teaser; the answer is given at 60.0 s | n/a | OK |
| 11 | 31.2–33.9 s | "At this scale, light crawls one inch about every eight minutes." / LIGHT ≈8 MINUTES PER INCH · at this scale: 8 min 19 s per inch · ≈1 INCH EVERY 8 MIN · LIGHT (at this scale) | au ÷ c = 499.0048 s = 8 min 19.0 s | https://ssd.jpl.nasa.gov/astro_par.html ("au/c = 499.004783836 s") ; https://earthsky.org/astronomy-essentials/how-far-is-a-light-year ("a bit more than 8 light-minutes") | OK |
| 12 | 34.5–35.9 s | "Roughly one mile... a year." / LIGHT ≈1 MILE A YEAR · at this scale · about 0.05 mm per second | 0.99812 mile per Julian year; 25.4 mm ÷ 499.005 s = 0.0509 mm/s | computed from the IAU/JPL constants in rows 1 and 11 | OK |
| 13 | 36.4–38.6 s | "You walk that mile in about twenty minutes. You win." / YOU: ≈20 MINUTES YOU WIN · at 3 mph: ≈26,000× faster than this model's light | 1 mile ÷ 3 mph = 20.0 min; 1.34112 m/s ÷ 5.0901 × 10^-5 m/s = 26,347 | https://healthline.com/health/exercise-fitness/average-walking-speed (average adult about 3 mph) ; https://www.cdc.gov/physical-activity-basics/measuring/ (brisk walking 2.5 mph or faster) | OK |
| 14 | 39.1–41.2 s | "The next star... just over four miles away." / THE NEXT STAR ≈4.2 MILES · Proxima Centauri, nearest to the Sun, ≈4.2 light-years · PROXIMA CENTAURI ≈4.2 MILES → | 4.24–4.25 ly × 0.99812 = 4.23–4.24 miles | https://imagine.gsfc.nasa.gov/features/cosmic/nearest_star_info.html (4.25 ly, "nearest star to the Sun") ; https://science.nasa.gov/sun/facts (4.24 ly) ; https://www.britannica.com/print/article/480776 (about 4.2 ly) | OK |
| 15 | 41.6–44.8 s | "Under an hour and a half on foot. Light takes over four years." / <1.5-HOUR WALK LIGHT: 4+ YEARS · walking 3 mph · light needs about 4.2 years | 4.24 miles ÷ 3 mph = 1.41 h (84.8 min); light 4.24–4.25 yr | as row 14 | OK |
| 16 | 45.3–46.9 s | "Send this to the slowest walker you know." / SEND TO THE SLOWEST WALKER · at this scale, even they outwalk light · SEND THIS TO THE SLOWEST WALKER | Model light = 0.998 mile per year = 0.00011 mph | n/a | OK |
| 17 | 47.5–49.9 s | "The Milky Way... about a hundred thousand miles wide." / MILKY WAY ≈100,000 MILES WIDE · about 100,000 light-years across · THE REAL EARTH | 100,000 ly → 99,812 miles | https://science.nasa.gov/universe/exoplanets/our-milky-way-galaxy-how-big-is-space ; https://imagine.gsfc.nasa.gov/features/cosmic/milkyway_info.html ; https://britannica.com/question/How-big-is-the-Milky-Way-Galaxy | OK |
| 18 | 50.4–52.1 s | "Roughly four times around the real Earth." / ≈4× AROUND THE REAL EARTH · Earth's equator: 24,901 miles · LAP 1…4 OF 4 | 2π × 6,378.137 km = 40,075.02 km = 24,901.46 miles; 99,812 ÷ 24,901 = 4.01 | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html?level=1 ; https://www.britannica.com/place/Equator ; https://www.space.com/17638-how-big-is-earth.html | OK |
| 19 | 52.7–55.1 s | "Andromeda... about two and a half million miles away." / ANDROMEDA ≈2.5 MILLION MILES AWAY · about 2.5 million light-years away | 2.5 million ly → 2.495 million miles | https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-31/ ; https://imagine.gsfc.nasa.gov/features/yba/M31_velocity/M31_more.html ; https://earthsky.org/astronomy-essentials/how-far-is-a-light-year (2,540,000 miles on this scale) | OK |
| 20 | 55.6–57.6 s | "Around ten times the real distance to the Moon." / ≈10× THE REAL MOON DISTANCE · real Moon: 238,855 miles away on average · ×0…×10 REAL EARTH–MOON DISTANCES | 384,400 km = 238,855 miles; 2.495 million ÷ 238,855 = 10.4 (10.6 if 2.54 million ly) | https://science.nasa.gov/moon/facts/ ; https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html | OK |
| 21 | 58.2–59.3 s | "The observable universe..." / OBSERVABLE UNIVERSE = ? MILES · last chance to guess | n/a | n/a | OK |
| 22 | 60.0–61.6 s | "About ninety-three billion miles wide." / OBSERVABLE UNIVERSE ≈93 BILLION MILES · about 93 billion light-years across | 93 × 10^9 ly → 92.8 × 10^9 miles | https://britannica.com/topic/observable-universe ; https://www.astronomy.com/science/how-immense-is-the-universe/ | OK |
| 23 | 62.2–64.7 s | "Roughly a thousand times the real distance to the Sun." / ≈1,000× THE REAL SUN DISTANCE · the real Sun is about 93 million miles away · REAL SUN–EARTH: 93 MILLION MILES · ≈1,000 × 93 MILLION MILES | 1 au = 92.956 million miles; 92.83 × 10^9 ÷ 92.956 × 10^6 = 998.6 | https://science.nasa.gov/sun/facts ; https://iauarchive.eso.org/public/measuring/ | OK |
| 24 | 65.4–66.9 s | "Was your guess close... yes or no?" / CLOSE GUESS? YES or NO · was your guess close? comment one word · COMMENT ONE WORD | n/a | n/a | OK |
| 25 | 67.4–68.4 s | "All because of one inch." / the script says the screen shows ALL BECAUSE OF / 1 INCH | That card is not in the video. From 67.3 s the title is still "CLOSE GUESS? / YES or NO" (now yellow), and from 67.7 to 68.5 s the returning hook title is superimposed with it | n/a | **FIX** (required fix 2) |

Footers, all OK: "Sun speck & 1-inch gap to scale · ruler is illustration"; "distances to scale · Sun and Neptune enlarged"; "model: Sun–Earth = 1 inch · 1 light-year ≈ 1 mile · scene is illustration"; "Milky Way in the model ≈ 100,000 miles · laps drawn as a diagram"; "Andromeda in the model ≈ 2.5 million miles · Earth & Moon enlarged"; "observable universe in the model ≈ 93 billion miles · Sun & Earth enlarged".

## 4. "To scale" drawings (pixel measurements)

| Drawing | Claimed | Measured | Verdict |
|---|---|---|---|
| Sun speck vs 1-inch gap (0–6.2 s, 16.2–20.6 s, 65.4–68.7 s, thumbnail) | "SUN to scale"; "Sun speck & 1-inch gap to scale" | Sun centre x = 296.0 px, Earth marker centre x = 784.5 px → gap 488.5 px. Exact Sun = 0.0093009 × 488.5 = 4.54 px. Drawn white core: hard-edged disc of 24 pixels, 6 px across at its widest, equivalent diameter 5.5 px (same in the thumbnail). About 1 px larger than exact, which is the limit of the pixel grid. | OK (see optional 2) |
| Orange glow around the speck | not claimed | Half-brightness radius about 25 px, gone by about 60 px, so the glow is roughly 11 Sun-diameters wide | OK, visibility aid (see optional 2) |
| Ruler | "ruler is illustration" | 16 equal divisions between 0 and 1 with a 1/16-inch tick pattern; yellow bracket 297 → 785 px | OK |
| Sun inset | "MAGNIFIED · ≈0.24 mm WIDE" | Labelled as magnified | OK |
| Earth and E. coli inset | "MAGNIFIED · both about 2 µm" | Earth disc 205 px, rod 190 px long → 0.927; true 2.0 ÷ 2.163 = 0.925 | OK |
| Neptune tape (20.7–22.9 s) | "distances to scale · Sun and Neptune enlarged" | 1 ft = 360 px; Neptune centre 29.99 in from the Sun marker (true 30.07–30.18) | OK |
| Voyager tape (23.4–27.6 s) | same footer | 1 ft = 57.6 px; Neptune at 2.46 ft (2 px left of 2.50); Voyager marker at 14.41 ft = 172.9 in (true ≈172.5 au from the Sun, ≈173.4 au from Earth) | OK |
| Laps around Earth | "laps drawn as a diagram" | 4 complete rings (radii 205.5, 239.5, 273.5, 307.6 px), counter LAP 1…4 OF 4 | OK |
| Earth–Moon spans | "Earth & Moon enlarged" | 10 Moon dots 84 ± 1 px apart, counter ends at ×10 | OK |
| ≈1,000× bar (62.8–65.3 s) | On screen: only "≈1,000 × 93 MILLION MILES". In the description: "the 1,000-step bar [is] to scale" | Bar 800 px long, 19 inner ticks = 20 equal 40-px segments (50 Sun–Earth distances each). One Sun–Earth distance would be 0.8 px and is not drawn; the shrinking Sun–Earth bracket is last visible at about 38 px, 1/21 of the bar | On-screen label OK. Description wording **FIX** (required fix 3) |

## 5. Hook, pronunciation, copy

| Item | Finding | Verdict |
|---|---|---|
| Hook honesty | The opening statement is true (0.998 mile), says "about"/"≈", and both promises are kept: out-walking the model's light (36–45 s) and the universe answer (60 s). "Faster than light" is always tied to "at that/this scale" or "this model's light". | OK |
| Pronunciation (phoneme list) | All 25 lines read correctly: lˈaɪtjˈɪɹ (light-year); 63,360 and 63,241 spoken in full; fˈɔːɹtinˈaɪn (forty-nine) and fˈɔːɹtiːn (fourteen) are distinct; mˈɪnɪts (time unit); klˈoʊs (adjective); vˈɔɪɪdʒɚ wˈʌn; nˈɛptuːn; bæktˈɪɹiəm; ændɹˈɑːmɪdə; nˈaɪntiθɹˈiː bˈɪliən. "ɜː" in Earth/universe/were is the normal en-US notation for the r-coloured vowel. | OK |
| Title (YouTube, TikTok, Instagram first line) | "…a Light-Year Would Be a MILE": 0.998 mile, 0.2 % short. Not an overstatement in my judgement; the first frame and first sentence say "≈"/"about". | OK (see optional 1) |
| Description, paragraphs 1–2 | Every number matches the video and section 3 | OK |
| Description, paragraph 3 ("To scale vs illustration") | Correct except "the 1,000-step bar [is] to scale" | **FIX** (required fix 3) |
| Description, sources line | Each attribution checked and found as stated: IAU (au, light-year); Britannica (63,241 AU; 93 billion ly); EarthSky and Phil Plait (inch–mile model); NIST; NASA fact sheets (Sun, Earth, Moon, Neptune); NASA Voyager (one light-day); NASA Imagine (4.25 ly; about 100,000 ly; about 2.5 million ly); BioNumbers (2 µm) | OK |
| Tags, hashtags, pinned comment | Nothing factual beyond the video | OK |
| TikTok and Instagram captions | "about a mile", "about a mile a year", "about 93 billion miles wide": all match | OK |

## Required fixes

1. **Video, 20.7–22.9 s (Neptune scene): clipped label.** The label above the planet is cut off by the right edge of the frame and reads "NEPTU". It must read "NEPTUNE" in full for the whole scene. The word is about 132 px wide and starts at x = 986 px, so about 38 px (the final "NE") fall outside the 1080-px frame. Right-align the label so it ends at x ≤ 1040 px, or shorten the tape so Neptune sits further left with 2.5 ft still landing on it.

2. **Video, 67.3–68.5 s ("loop" card): wrong title and superimposed text.** The script's on-screen text for this line is "ALL BECAUSE OF" (small line) / "1 INCH" (big line). The video instead keeps "CLOSE GUESS? / YES or NO", recoloured yellow, at full opacity until 68.47 s, while "IF THE SUN WERE 1 INCH AWAY… / 1 LIGHT-YEAR ≈ 1 MILE" fades in behind it from about 67.7 s. For about 0.8 s the two titles are superimposed, and the "1 INCH" bracket label collides with "≈ 1 MILE". Change: from 67.3 s show "ALL BECAUSE OF / 1 INCH", and fade that title and the "1 INCH" bracket label out as the hook overlay fades in, so that two titles are never readable on top of each other. If keeping the question on screen is intended, change the "loop" row of `script_for_check.md` to say so; the overlap must be removed either way.

3. **`copy.md`, YouTube description, third paragraph: wording about the bar.**
   Replace
   `the Neptune/Voyager tape distances and the 1,000-step bar are to scale as diagrams (bodies enlarged).`
   with
   `the Neptune/Voyager tape distances are to scale as diagrams (bodies enlarged). The ≈1,000× bar is a schematic: each of its 20 segments stands for about 50 Sun–Earth distances.`

Fixes 1 and 2 need a re-render. Fix 3 is text only.

## Optional suggestions (none of these causes the FAIL)

1. Title: "…Would Be About a MILE" would match the video's "about" exactly. The current title is 0.2 % generous.
2. Sun speck: draw the core as an anti-aliased 4.5-px disc (it is about 5.5 px now), and add "glow added for visibility" to the footer or the description, since the glow is about 11 times wider than the to-scale Sun.
3. Opening frame and thumbnail: the yellow bracket sits directly under "≈ 1 MILE" and can be read as a 1-mile dimension line. Label it "1 INCH" as in the later scenes.
4. The two insets use very different magnifications (about 70× for the Sun, about 4,900× for Earth, relative to the ruler), so the magnified Earth looks two-thirds the size of the magnified Sun. Each inset carries its real size, so it is not wrong; "different zoom" would remove the false impression.
5. Small overlaps: the inset circle covers the "t" of "too small to see" (16.4–20.5 s) and the Earth inset's leader line crosses "EARTH" (18.7–20.5 s); the lap rings run through "THE REAL EARTH" (51.3–52.6 s); "REAL SUN–EARTH: 93 MILLION MILES" slides off the left edge while fading (62.5–62.7 s).
6. ≈1,000× bar: an on-screen note such as "each segment = 50×" would stop viewers counting 20 steps.
7. Shorts interface: the footers at y ≈ 1860 px, and Neptune and Voyager at x > 950 px, sit where the Shorts buttons and caption usually cover the picture.
8. `script_for_check.md`: the "hook" and "promise" rows list captions that are not rendered ("scale model: Earth–Sun distance shrunk to 1 inch", "you could walk faster than this model's light"); the fixed overlay is shown instead. No factual effect; the file should match the render.
9. Voyager is date-sensitive: 14.4 ft today and growing about 0.3 ft per year, so "≈14 feet" and "≈49 years" will age. Fine for a December 2026 post.

## Limits of this check

- No speech-to-text model could be downloaded in this sandbox, so the spoken words were verified from the phoneme list and from the audio's structure (25 line-blocks, order and lengths), not from a transcript.
- JPL Horizons (ssd.jpl.nasa.gov API) was blocked by the network proxy and the Wikipedia Voyager 1 page could not be fetched, so Voyager's 5 December distance from the Sun was derived from NASA's and EarthSky's published light-day dates rather than read from an ephemeris.
- NASA Imagine gives two Andromeda figures: 2.5 million ly on the M31 page (cited above) and 2.3 million ly on its Local Group page (https://imagine.gsfc.nasa.gov/features/cosmic/local_group_info.html). "About 2.5 million" is the figure NASA's Hubble pages use.
- "(link in bio)" in the Instagram caption was not verified.

VERDICT: FAIL
