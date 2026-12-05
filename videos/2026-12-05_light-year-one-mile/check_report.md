# Check report, round 2: 2026-12-05 Short, "If the Sun Were 1 Inch Away, a Light-Year Would Be About a MILE"

Independent pre-publication check of the re-rendered files, done on 2026-12-05.
Inputs used: `light-year-one-mile.mp4`, `thumbnail.jpg`, `script_for_check.md`, `copy.md`. Nothing else in the folder was opened. The round-1 report is in `check_report_round1.md`.

**Status after round 3: PASS.** The one required fix below was applied and verified; see "Round 3 (final)" at the end. Everything from here to that section is the round-2 report as written.

## Summary

- **One required fix remains, so the verdict is FAIL.** From about 15.3 s to 16.6 s the header above "ALMOST IDENTICAL" reads **"63.360 vs 63.241"**: the lower half of both commas is hidden behind the outline of the big line, so they show as periods. Details and the exact change are under "Required fix".
- This defect was already in the round-1 render. I listed that line as OK in round 1; that was my miss.
- All three round-1 fixes are done correctly: the Neptune label, the loop card and the description sentence.
- Every number and claim, spoken and on screen, is still correct. No factual text changed apart from the title ("About a MILE") and the description sentence.
- No word ending is clipped. All 25 lines are complete at the start and at the end.
- Length is 70.600 s, inside 61.0–75.0 s.

## 1. Round-1 fixes

| Round-1 item | Round-2 finding | Verdict |
|---|---|---|
| Required 1: "NEPTU" label clipped (Neptune scene) | Label reads "NEPTUNE" in full for the whole scene (21.1–23.4 s). It spans x = 866–997 px, 82 px inside the right edge. No label pixel touches the edge at any frame from 21.3 s to 24.2 s. | Fixed |
| Required 2: loop card missing, two titles superimposed | "ALL BECAUSE OF / 1 INCH" appears at 69.10 s, stays at full strength until 69.80 s and has faded out by 70.00 s. The hook title fades in from 70.07 s and is at full strength from 70.30 s. There is never more than one title on screen. The "1 INCH" bracket label (y = 734–755 px) is clear of "≈ 1 MILE" (ends at y ≈ 680 px). | Fixed |
| Required 3: description said the 1,000-step bar is to scale | The sentence now reads exactly as specified: "The ≈1,000× bar is a schematic: each of its 20 segments stands for about 50 Sun–Earth distances." The bar has 20 segments, and 1,000 ÷ 20 = 50. | Fixed |
| Optional: title | "…Would Be About a MILE" in the YouTube title and in the first line of the TikTok and Instagram captions | Done |
| Optional: bracket label | "1 INCH" now sits under the yellow bracket in frame 0, in the thumbnail and at the end | Done |
| Optional: lap rings through "THE REAL EARTH" | Outer ring ends at y ≈ 1492 px, the label starts at y ≈ 1510 px, the "LAP n OF 4" pill is below it | Done |

## 2. Technical checks

| Item | Finding | Verdict |
|---|---|---|
| Length | ffprobe: container 70.600 s; video 2,118 frames at 30 fps = 70.600 s; audio 70.571 s. Required 61.0–75.0 s. | OK |
| Format | 1080×1920, H.264 yuv420p, 30 fps; AAC mono 24 kHz; peak −1.0 dBFS, no clipping | OK |
| Frame at 0 s and 1.0 s | Both show the full hook: "IF THE SUN WERE 1 INCH AWAY… / 1 LIGHT-YEAR ≈ 1 MILE", bracket labelled "1 INCH", ruler 0–1, "SUN to scale", "EARTH too small to see", footer "Sun speck & 1-inch gap to scale · ruler is illustration" | OK |
| Thumbnail | Same picture as frame 0 (JPEG differences only); has "≈" and the "1 INCH" label | OK |
| Last 1.5 s | See required 2 above. The last frame equals frame 0 except that the footer is absent (optional 2). | OK |
| Spoken words match the script | I synthesized the 25 script lines myself with the voice the script names (Kokoro am_puck, speed 1.0) and aligned each to the video's audio. Waveform correlation is 0.9986–1.000 for all 25 lines, in script order. The narration is exactly the script text. | OK |
| Word endings and onsets | Complete for all 25 lines (section 3) | OK |
| Audio bed | After subtracting the narration, what remains is a soft low chord pad (about 98 % of its energy below 300 Hz). In all 24 pauses the energy above 2 kHz is 57–66 dB below the pause level, so there are no whoosh or transition effects. | OK |

## 3. Word endings

Method: for each line I compared the video's audio with my own unclipped synthesis of that line, above 1 kHz, where the background pad is at about −98 dBFS (never above −88 dBFS) and cannot hide anything. The figure is the share of the reference ending that is present in the video (1.00 = all of it).

Control: I rebuilt the same mix with the last 75 ms of every line deliberately cut. The test then reported 0.00 (−0.05 to 0.01) for all 25 lines, so it does detect a clipped ending.

| # | Line ends with | Ends at (s) | Last 75 ms present | Last 40 ms present |
|---|---|---|---|---|
| 1 | "…about one mile." | 3.43 | 0.97 | 0.99 |
| 2 | "…faster than light." | 6.08 | 0.99 | 0.96 |
| 3 | "…sixty inches." | 9.99 | 1.00 | 0.99 |
| 4 | "…Earth-Sun distances." | 14.76 | 1.00 | 0.99 |
| 5 | "Almost identical." | 16.13 | 0.97 | 1.00 |
| 6 | "…like fine sand." | 18.67 | 0.99 | 0.99 |
| 7 | "…of a bacterium." | 20.70 | 1.01 | 0.99 |
| 8 | "…half feet away." | 22.98 | 1.00 | 1.00 |
| 9 | "…fourteen feet away." | 27.90 | 1.00 | 1.00 |
| 10 | "…universe is." | 31.39 | 1.00 | 1.00 |
| 11 | "…eight minutes." | 34.95 | 1.00 | 1.00 |
| 12 | "…a year." | 36.80 | 1.00 | 1.00 |
| 13 | "…You win." | 39.46 | 1.00 | 1.00 |
| 14 | "…four miles away." | 42.16 | 1.00 | 1.00 |
| 15 | "…over four years." | 45.91 | 1.00 | 1.01 |
| 16 | "…walker you know." | 48.11 | 0.98 | 0.99 |
| 17 | "…thousand miles wide." | 51.19 | 0.99 | 0.96 |
| 18 | "…the real Earth." | 53.52 | 0.99 | 0.98 |
| 19 | "…million miles away." | 56.56 | 1.00 | 1.00 |
| 20 | "…to the Moon." | 59.09 | 0.99 | 0.99 |
| 21 | "The observable universe..." | 60.99 | 1.00 | 1.00 |
| 22 | "…billion miles wide." | 63.28 | 1.00 | 0.97 |
| 23 | "…to the Sun." | 66.34 | 0.98 | 0.96 |
| 24 | "…yes or no?" | 68.66 | 0.99 | 0.99 |
| 25 | "…of one inch." | 70.22 | 1.00 | 0.99 |

Onsets: the first 30 ms of every line match the reference within 0.5 dB. The exceptions are three 5-ms frames in lines 8 and 21 that read 0.9–1.7 dB high, probably the pad adding to a quiet onset; nothing reads low. The first word starts 0.04 s into the video and is intact. The last word ends 0.35 s before the file ends.

## 4. Constants and method

c = 299,792,458 m/s · 1 au = 149,597,870,700 m (exact, IAU) · Julian year = 365.25 d · 1 inch = 0.0254 m · 1 mile = 1,609.344 m.
Scale of the model: 1 au → 1 inch, i.e. 1 : 5.8897 × 10^12.
Frames: every 0.5 s across the whole video, every frame of the Neptune and Voyager scenes and of the last 2.2 s, all 23 title changes, every card at native resolution, exact frames at 0 s and 1.0 s. Pixel positions measured in Python on full-resolution frames.
Sources: fetched in round 1 earlier today. No claim changed in round 2, so I did not fetch them again.

## 5. Spoken and on-screen claims

| # | Spoken (s) | Spoken line / on-screen text | My computation | Sources | Verdict |
|---|---|---|---|---|---|
| 1 | 0.0–3.4 (overlay 0–6.5 s; thumbnail) | "If the Sun were one inch away, a light-year would be about one mile." / IF THE SUN WERE 1 INCH AWAY… 1 LIGHT-YEAR ≈ 1 MILE · 1 INCH | 1 ly = c × 365.25 d = 9,460,730,472,580.8 km; ÷ 149,597,870.7 km = 63,241.077 au → 63,241.077 inches = 0.99812 mile (0.188 % short) | https://iauarchive.eso.org/public/measuring/ ; https://www.britannica.com/science/light-year ; https://earthsky.org/astronomy-essentials/how-far-is-a-light-year ; https://www.syfy.com/syfywire/bafact-math-give-him-an-inch-and-hell-take-a-light-year | OK |
| 2 | 4.1–6.1 | "At that scale, you could walk faster than light." / pill AT THIS SCALE: YOU OUTWALK LIGHT | Model light = 1 inch per 499.005 s = 0.998 mile per year; 3 mph is 26,347 times faster | https://ssd.jpl.nasa.gov/astro_par.html ; https://iauarchive.eso.org/public/measuring/ | OK |
| 3 | 6.6–10.0 | "Why a mile? It's sixty-three thousand, three hundred sixty inches." / 1 MILE 63,360 INCHES · 12 inches × 5,280 feet · INCHES IN A MILE 63,360 | 12 × 5,280 = 63,360 | https://www.nist.gov/document/2026-nist-handbook-44-appendix-c ; https://earthsky.org/astronomy-essentials/how-far-is-a-light-year ; https://www.syfy.com/syfywire/bafact-math-give-him-an-inch-and-hell-take-a-light-year | OK |
| 4 | 10.4–14.8 | "A light-year is sixty-three thousand, two hundred forty-one Earth-Sun distances." / 1 LIGHT-YEAR 63,241 EARTH–SUN DISTANCES · 1 Earth–Sun distance = 1 astronomical unit (AU) · EARTH–SUN DISTANCES IN A LIGHT-YEAR 63,241 | 63,241.077 | https://iauarchive.eso.org/public/measuring/ ("63,241 au") ; https://www.britannica.com/science/light-year ("63,241 astronomical units") | OK |
| 5 | 15.2–16.1 | "Almost identical." / 63,360 vs 63,241 ALMOST IDENTICAL · only 0.2% apart · a pure coincidence · ≈ THE SAME NUMBER | 63,360 − 63,241.077 = 118.92 → 0.188 %. The claim is correct, but the header renders as "63.360 vs 63.241" | as rows 3 and 4 | **FIX** (rendering; see "Required fix") |
| 6 | 16.7–18.7 | "The Sun becomes a speck, like fine sand." / THE SUN ≈0.24 mm SPECK · about the size of a fine grain of sand · MAGNIFIED · ≈0.24 mm WIDE | Sun diameter 2 × 695,700 km = 0.0093009 au → × 25.4 mm = 0.236 mm. Fine sand = 0.125–0.25 mm | https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html?level=1 ; https://www.iau.org/common/Uploaded%20files/IAUGA2015-Resolution-B3-recommended-nominal-conversion.pdf ; https://science.nasa.gov/sun/facts ; https://pubs.usgs.gov/sir/2008/5093/table3.html ; https://publications.iodp.org/proceedings/331/102/102_t1.htm | OK |
| 7 | 19.1–20.7 | "Earth... about the size of a bacterium." / EARTH ≈ 1 BACTERIUM · ≈2 micrometers wide, as long as one E. coli · MAGNIFIED · both about 2 µm | Earth mean diameter 12,742 km → 2.163 µm. E. coli ≈ 2 µm long | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html?level=1 ; https://bionumbers.hms.harvard.edu/bionumber.aspx?id=102065 ; https://www.britannica.com/science/bacteria/Diversity-of-structure-of-bacteria | OK |
| 8 | 21.2–23.0 | "Neptune... around two and a half feet away." / NEPTUNE ≈2.5 FEET AWAY · the farthest planet · ≈30 inches from the Sun · ≈30 INCHES | 30.07 au (mean) → 30.07 in = 2.51 ft; NASA fact sheet 4,514.953 × 10^6 km = 30.18 au → 2.52 ft | https://science.nasa.gov/neptune/facts/ ; https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html ; https://www.britannica.com/place/Neptune-planet | OK |
| 9 | 23.5–27.9 | "Voyager One has flown about forty-nine years. It's roughly fourteen feet away." / VOYAGER 1 ≈14 FEET AWAY · ≈49 years of flight · our most distant spacecraft · ≈14 FEET | Launch 1977-09-05 → 49.25 yr on 2026-12-05. One light-day = 173.14 au from Earth, reached 2026-11-18 → 14.43 ft. From the Sun ≈172.5 au on 5 Dec → 14.38 ft | https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/?linkId=1041005715 ; https://earthsky.org/space/voyager-1-1-light-day-from-earth-november-17-18-2026/ ; https://science.nasa.gov/mission/voyager/voyager-1/?ftag=YHF4eb9d17 ; https://www.britannica.com/topic/Voyager-1 | OK |
| 10 | 28.4–31.4 | "Guess how many miles wide the observable universe is." / OBSERVABLE UNIVERSE GUESS: ? MILES · how wide at this scale? answer at the end | Teaser; the answer is given at 61.4 s | n/a | OK |
| 11 | 31.9–34.9 | "At this scale, light crawls one inch about every eight minutes." / LIGHT ≈8 MINUTES PER INCH · at this scale: 8 min 19 s per inch · ≈1 INCH EVERY 8 MIN · LIGHT (at this scale) | au ÷ c = 499.0048 s = 8 min 19.0 s | https://ssd.jpl.nasa.gov/astro_par.html ; https://earthsky.org/astronomy-essentials/how-far-is-a-light-year | OK |
| 12 | 35.4–36.8 | "Roughly one mile... a year." / LIGHT ≈1 MILE A YEAR · at this scale · about 0.05 mm per second | 0.99812 mile per Julian year; 25.4 mm ÷ 499.005 s = 0.0509 mm/s | computed from the IAU/JPL constants in rows 1 and 11 | OK |
| 13 | 37.3–39.5 | "You walk that mile in about twenty minutes. You win." / YOU: ≈20 MINUTES YOU WIN · at 3 mph: ≈26,000× faster than this model's light | 1 mile ÷ 3 mph = 20.0 min; 1.34112 m/s ÷ 5.0901 × 10^-5 m/s = 26,347 | https://healthline.com/health/exercise-fitness/average-walking-speed ; https://www.cdc.gov/physical-activity-basics/measuring/ | OK |
| 14 | 40.1–42.2 | "The next star... just over four miles away." / THE NEXT STAR ≈4.2 MILES · Proxima Centauri, nearest to the Sun, ≈4.2 light-years · PROXIMA CENTAURI ≈4.2 MILES → | 4.24–4.25 ly × 0.99812 = 4.23–4.24 miles | https://imagine.gsfc.nasa.gov/features/cosmic/nearest_star_info.html ; https://science.nasa.gov/sun/facts ; https://www.britannica.com/print/article/480776 | OK |
| 15 | 42.7–45.9 | "Under an hour and a half on foot. Light takes over four years." / <1.5-HOUR WALK LIGHT: 4+ YEARS · walking 3 mph · light needs about 4.2 years | 4.24 miles ÷ 3 mph = 1.41 h (84.8 min); light 4.24–4.25 yr | as row 14 | OK |
| 16 | 46.4–48.1 | "Send this to the slowest walker you know." / SEND TO THE SLOWEST WALKER · at this scale, even they outwalk light · SEND THIS TO THE SLOWEST WALKER | Model light = 0.998 mile per year = 0.00011 mph | n/a | OK |
| 17 | 48.7–51.2 | "The Milky Way... about a hundred thousand miles wide." / MILKY WAY ≈100,000 MILES WIDE · about 100,000 light-years across · THE REAL EARTH | 100,000 ly → 99,812 miles | https://science.nasa.gov/universe/exoplanets/our-milky-way-galaxy-how-big-is-space ; https://imagine.gsfc.nasa.gov/features/cosmic/milkyway_info.html ; https://britannica.com/question/How-big-is-the-Milky-Way-Galaxy | OK |
| 18 | 51.6–53.5 | "Roughly four times around the real Earth." / ≈4× AROUND THE REAL EARTH · Earth's equator: 24,901 miles · LAP 1…4 OF 4 | 2π × 6,378.137 km = 40,075.02 km = 24,901.46 miles; 99,812 ÷ 24,901 = 4.01 | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html?level=1 ; https://www.britannica.com/place/Equator ; https://www.space.com/17638-how-big-is-earth.html | OK |
| 19 | 54.0–56.6 | "Andromeda... about two and a half million miles away." / ANDROMEDA ≈2.5 MILLION MILES AWAY · about 2.5 million light-years away | 2.5 million ly → 2.495 million miles | https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-31/ ; https://imagine.gsfc.nasa.gov/features/yba/M31_velocity/M31_more.html ; https://earthsky.org/astronomy-essentials/how-far-is-a-light-year | OK |
| 20 | 57.0–59.1 | "Around ten times the real distance to the Moon." / ≈10× THE REAL MOON DISTANCE · real Moon: 238,855 miles away on average · ×0…×10 REAL EARTH–MOON DISTANCES | 384,400 km = 238,855 miles; 2.495 million ÷ 238,855 = 10.4 | https://science.nasa.gov/moon/facts/ ; https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html | OK |
| 21 | 59.7–61.0 | "The observable universe..." / OBSERVABLE UNIVERSE = ? MILES · last chance to guess | n/a | n/a | OK |
| 22 | 61.5–63.3 | "About ninety-three billion miles wide." / OBSERVABLE UNIVERSE ≈93 BILLION MILES · about 93 billion light-years across | 93 × 10^9 ly → 92.8 × 10^9 miles | https://britannica.com/topic/observable-universe ; https://www.astronomy.com/science/how-immense-is-the-universe/ | OK |
| 23 | 63.8–66.3 | "Roughly a thousand times the real distance to the Sun." / ≈1,000× THE REAL SUN DISTANCE · the real Sun is about 93 million miles away · REAL SUN–EARTH: 93 MILLION MILES · ≈1,000 × 93 MILLION MILES | 1 au = 92.956 million miles; 92.83 × 10^9 ÷ 92.956 × 10^6 = 998.6 | https://science.nasa.gov/sun/facts ; https://iauarchive.eso.org/public/measuring/ | OK |
| 24 | 67.2–68.7 | "Was your guess close... yes or no?" / CLOSE GUESS? YES or NO · was your guess close? comment one word · COMMENT ONE WORD | n/a | n/a | OK |
| 25 | 69.2–70.2 | "All because of one inch." / ALL BECAUSE OF 1 INCH, then the hook title | Card and script now agree | n/a | OK |

Footers, all OK and unchanged: "Sun speck & 1-inch gap to scale · ruler is illustration"; "distances to scale · Sun and Neptune enlarged"; "model: Sun–Earth = 1 inch · 1 light-year ≈ 1 mile · scene is illustration"; "Milky Way in the model ≈ 100,000 miles · laps drawn as a diagram"; "Andromeda in the model ≈ 2.5 million miles · Earth & Moon enlarged"; "observable universe in the model ≈ 93 billion miles · Sun & Earth enlarged".

## 6. "To scale" drawings (pixel measurements, round 2)

| Drawing | Claimed | Measured | Verdict |
|---|---|---|---|
| Sun speck vs 1-inch gap | "SUN to scale"; "Sun speck & 1-inch gap to scale" | Unchanged. Gap 488.2 px, exact Sun 4.54 px, drawn core 24 pixels (about 5.5 px across) | OK (optional 3) |
| Neptune tape (21.1–23.4 s) | "distances to scale · Sun and Neptune enlarged" | Ticks every 6 inches = 156 px, so 26.0 px per inch. Neptune centre is 29.94 in from the Sun marker (true 30.07–30.18). The "≈30 INCHES" bracket spans 30.0 in. | OK |
| Voyager tape (24.4–28.3 s) | same footer | 1 ft = 57.6 px. Neptune at 2.46 ft; Voyager marker at 14.40 ft = 172.8 in (true ≈172.5 au from the Sun, ≈173.4 au from Earth) | OK |
| Earth and E. coli inset | "MAGNIFIED · both about 2 µm" | Unchanged: rod 0.927 of the Earth disc; true 0.925 | OK |
| Laps around Earth | "laps drawn as a diagram" | 4 complete rings, completed at 52.40, 52.77, 53.13 and 53.73 s; counter LAP 1…4 OF 4 | OK |
| Earth–Moon spans | "Earth & Moon enlarged" | 10 Moon dots 84 ± 1 px apart (last 86), counter ends at ×10 | OK |
| ≈1,000× bar | Description: schematic, 20 segments of about 50 Sun–Earth distances | 800 px, 19 inner ticks, 20 segments of 40 px | OK |

## 7. Hook, pronunciation, copy

| Item | Finding | Verdict |
|---|---|---|
| Hook honesty | Unchanged: true statement with "about"/"≈"; both promises are delivered | OK |
| Pronunciation | The phoneme list is unchanged from round 1 and reads correctly. My own phonemization of the 25 lines gives exactly the script's phoneme strings (25 of 25), and the audio matches my synthesis of them (section 2). | OK |
| Title (YouTube, TikTok, Instagram) | "If the Sun Were 1 Inch Away, a Light-Year Would Be About a MILE": matches the video's "about" | OK |
| Description | Paragraphs 1–2 unchanged and correct. Paragraph 3 now correct. Sources line unchanged; every attribution was verified in round 1. 1,800 characters, 10 hashtags. | OK |
| Tags, pinned comment, TikTok and Instagram captions | Nothing beyond the video | OK |
| `script_for_check.md` | Length line says 70.6 s, which matches. The loop row now matches the video. | OK |

## Required fix

**Video, about 15.3–16.6 s ("ALMOST IDENTICAL" card): the header reads "63.360 vs 63.241".**

- What is wrong: the small line "63,360 vs 63,241" sits directly above the big line "ALMOST IDENTICAL". Once the big line reaches full size, its dark outline covers everything below the small line's baseline. The tail of each comma is hidden, and what is left is a dot the size of a period.
- Measurement: the visible part of each comma is 7–8 px tall next to 39-px digits. At 15.13 s, during the entry animation and before the big line covers it, the same comma is 13 px tall next to 31-px digits, so a full comma at final size is about 16 px. The period in "<1.5-HOUR WALK" at 45.9 s is about the same size as the cut commas.
- Why it matters: this is the card that states the video's central comparison, and for about 1.3 s its header shows both numbers with what reads as a decimal point. The large counters below it show "63,360" and "63,241" correctly at the same time.
- Change: on this card, raise the small line "63,360 vs 63,241" by at least 12 px, or draw it in front of the big line's outline, so that both commas are complete for the whole card. It must read "63,360 vs 63,241" from 15.1 s to 16.6 s. As a check, each comma should be about 16 px tall in the frame at 16.0 s; it is 7–8 px now.
- Scope: no other header in the video has a character that goes below the baseline. I checked all 25 cards at native resolution; every other header, caption, pill, label and footer reads correctly.

Only the video needs a re-render. `copy.md`, `thumbnail.jpg`, `script_for_check.md` and the narration can stay as they are.

## Optional suggestions (none of these causes the FAIL)

1. Loop card timing: "ALL BECAUSE OF / 1 INCH" fades out between 69.80 and 70.00 s, while the narrator is still saying "…one inch" (the line ends at 70.22 s). Holding the card about 0.3 s longer would keep text and voice together.
2. Loop seam: the last frame has no footer, and frame 0 has "Sun speck & 1-inch gap to scale · ruler is illustration", so the footer pops in when the Short loops.
3. Sun speck: draw the core as an anti-aliased 4.5-px disc (it is about 5.5 px), and say "glow added for visibility", since the glow is about 11 Sun-diameters wide.
4. Labels cut by the frame edge during two transitions: "VOYAGER 1" slides in from the right and is cut for about 0.1 s (24.17–24.27 s); "REAL SUN–EARTH: 93 MILLION MILES" slides off the left while fading (64.1–64.3 s).
5. The inset circle covers the "t" of "too small to see", and the Earth inset's leader line crosses "EARTH" (16.6–21.1 s).
6. The Sun and Earth insets use very different magnifications (about 70× and 4,900×). Each carries its real size, so it is not wrong.
7. ≈1,000× bar: an on-screen note such as "each segment = 50×" would match the description.
8. Shorts interface: the footers at y ≈ 1860 px, and the "NEPTUNE" label (to x = 997 px) and "VOYAGER 1" label (to x = 1030 px) at y ≈ 1010 px, sit where the Shorts buttons and caption usually cover the picture.
9. `script_for_check.md`: the "hook" and "promise" rows still list captions that are not rendered, and the "Fixed overlays" line does not mention the new "1 INCH" bracket label.
10. Voyager is date-sensitive: 14.4 ft today and growing about 0.3 ft per year.

## Limits of this check

- Sources were fetched in round 1 earlier today and not fetched again, because no claim changed.
- JPL Horizons was blocked by the network proxy and the Wikipedia Voyager 1 page could not be fetched, so Voyager's 5 December distance from the Sun is derived from NASA's and EarthSky's published light-day dates.
- The reference audio for the narration checks was synthesized with the Kokoro model installed on this machine (`/root/kokoro`), using the voice and speed stated in the script. I wrote those files only to my scratchpad.
- The round-1 audio I kept was a 16-kHz copy, so I did not repeat the 1-kHz ending test on it. On that copy, 9 lines ended with an abrupt step of 9–17 dB within 1 ms; the largest such step in round 2 is 7 dB.
- NASA Imagine gives two Andromeda figures: 2.5 million ly on the M31 page (cited above) and 2.3 million ly on its Local Group page (https://imagine.gsfc.nasa.gov/features/cosmic/local_group_info.html).
- "(link in bio)" in the Instagram caption was not verified.

Round-2 result: FAIL (superseded by round 3 below).

## Round 3 (final)

Checked the re-rendered `light-year-one-mile.mp4` (file time 11:40) against the round-2 render. `copy.md`, `thumbnail.jpg` and `script_for_check.md` are unchanged since round 2 (same size and modification time).

| Item | Finding | Verdict |
|---|---|---|
| Required fix: header read "63.360 vs 63.241" | The header line is gone. From 15.10 to 16.57 s the card shows "ALMOST IDENTICAL", "only 0.2% apart · a pure coincidence", "INCHES IN A MILE 63,360", "EARTH–SUN DISTANCES IN A LIGHT-YEAR 63,241" and "≈ THE SAME NUMBER". Both large numbers have complete commas. I ran a colour test for header text on all 57 native-resolution frames from 14.9 to 16.8 s and viewed 16 of them: no frame of the card has any header text. | Fixed |
| Loop card (optional 1 from round 2) | "ALL BECAUSE OF / 1 INCH" is at full strength from 69.10 to 70.13 s, which covers the spoken line (69.16–70.22 s). It has faded out by 70.30 s. The hook title fades in from 70.30 s and is at full strength from 70.50 s. No frame shows both. | OK |
| Last frame | Equals frame 0 except that the footer is absent (optional 2 from round 2 still applies) | OK |
| Frame at 0 s and 1.0 s | Bit-identical to round 2: full hook with "≈" and the "1 INCH" label | OK |
| Length | ffprobe: 70.600 s (2,118 frames at 30 fps); audio 70.571 s. Required 61.0–75.0 s. | OK |
| Audio | Sample-for-sample identical to round 2, so the narration, word-ending and no-sound-effect results stand | OK |
| Regression | I compared all 2,118 frames with round 2 at quarter resolution. The only frames that differ are 15.10–16.57 s and 69.87 s to the end, both in the title area only. At native resolution, 49 of 52 sampled frames are bit-identical to round 2; the other three are the two changes above. I also viewed 24 frames across both re-rendered ranges. | OK |

No required fixes remain.

Optional, documentation only: the "match" row of `script_for_check.md` still lists "63,360 vs 63,241 / ALMOST IDENTICAL" as the on-screen text; the video now shows "ALMOST IDENTICAL" only. Optional items 2–10 from round 2 still apply.

Limits are as in round 2. Sources were not fetched again, because no claim changed.

VERDICT: PASS
