# Independent fact-check — "What If the Sun Vanished?" (Short, 2026-12-03)

**Current result: PASS (Round 2, at the end of this file). Round 1 result, recorded below: FAIL — 3 required fixes (1 drawing, 1 set of labels, 1 hashtag). Every spoken line and every number passed in Round 1; nothing needed re-recording.**

Checked independently. Not opened: facts.md, compute.py, compute_output.txt, build/script_notes.md.

## How it was checked

- **Video** (md5 bf974909…): ffprobe; 34 full-resolution frames read by eye (0.0 s, 1.0 s, every 2 s, 63.5 s); 318 frames at 5 fps for contact sheets and pixel measurements; OCR at 1 fps to list every on-screen string; build/scenes.py and build/base.py read to confirm what was drawn (render code, not research notes).
- **Audio**: track decoded, band energy per 0.5 s, loudness, build/audio.py read. I cannot listen, so pronunciation is judged from the phonemes only.
- **Numbers**: my own Python, from c = 299,792.458 km/s (SI), 1 au = 149,597,870.7 km (IAU 2012), NASA fact sheets and JPL orbital elements.
- **Web sources fetched** (URLs in the table). One page was blocked (permission request timed out) and was not needed: https://science.nasa.gov/saturn/facts/

## Technical

| Item | Found | Verdict |
|---|---|---|
| Length | 63.637 s (1,909 frames at 30 fps); rule is 61.0–75.0 s | OK |
| Picture | 1080×1920, H.264, decodes with no errors | OK |
| Audio track | AAC mono 24 kHz, 63.66 s, peak 0.90, not silent | OK |
| Whoosh / transition effects | None. audio.py mixes narration + a sine-chord pad + one low impact (42 Hz decaying sine, 1.4 s) at the reveal, 49.59 s. Measured: one sub-70 Hz event at 49.5–50.5 s, about 39 dB above the rest; nothing else. learnings.md allows "an occasional impact on a big reveal at most" | OK |
| Thumbnail | 1080×1920; "WHAT IF THE SUN VANISHED? / YOU WOULDN'T KNOW FOR / ≈8 MINUTES"; no scale claim | OK |

## Claims

S = spoken, V = on screen (seconds), C = copy.md.

| # | Claim | Verdict | Check | Source |
|---|---|---|---|---|
| 1 | Hook: "If the Sun vanished right now, you wouldn't know for about eight minutes" (S, V 0–3.8, title, thumbnail, C) | OK | 1 au ÷ c = 499.005 s = 8 min 19.0 s. Today (3 Dec 2026) Earth is 0.9857 au from the Sun: 491.9 s = 8 min 12 s. Honest hook; "a thought experiment" is on frame 1 and in the description | IAU au: https://syrte.obspm.fr/IAU_resolutions/Sumredef_au.html · JPL elements: https://ssd.jpl.nasa.gov/planets/approx_pos.html |
| 2 | "8 min 19 s on average" (V 0–3.8 and 13.7–16.2, C) | OK | 499.005 s. Centre to centre, the usual convention (photosphere to Earth's surface is 8 min 17 s) | same |
| 3 | "always ≈8 minutes old (8 min 11 s to 8 min 27 s)" (V 3.9–7.7) | OK | Perihelion 147.095 M km → 490.66 s = 8 min 10.7 s; aphelion 152.100 M km → 507.35 s = 8 min 27.4 s | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html |
| 4 | "The sunlight you see right now left the Sun about eight minutes ago" (S, V) | OK | Follows from 1–3 | — |
| 5 | "Gravity travels at the speed of light too" (S, V 7.7–10.0, C) | OK | General relativity; confirmed for gravitational waves | https://arxiv.org/abs/1710.05834 |
| 6 | "measured in 2017 · equal to within a few parts in a quadrillion" (V) | OK | GW170817 + GRB 170817A (17 Aug 2017): gamma rays arrived 1.74 ± 0.05 s after the gravitational waves over more than 100 million light-years. Speed difference between −3×10⁻¹⁵ and +7×10⁻¹⁶ of c, i.e. −3 to +0.7 parts in 10¹⁵. ApJL 848 L13, as cited | https://arxiv.org/abs/1710.05834 · https://ligo.org/science-summaries/GW170817GRB/ |
| 7 | "For those eight minutes Earth keeps orbiting a Sun that isn't there" / "the Sun's pull takes ≈8 minutes to stop arriving, just like its light" (S, V 10.0–13.6, C) | OK | Standard answer to this thought experiment; follows from 5 | as 5 |
| 8 | "Then, without warning, daytime goes dark" / "≈8 minutes after the Sun vanished" (S, V 13.7–16.2) | OK | Nothing travels faster than the light itself | — |
| 9 | Clock "SUN GONE +m:ss" and the expanding ring "LAST SUNLIGHT" / "GRAVITY STOPS HERE TOO" (V 0.3–13.7) | OK | Ring radius ÷ orbit radius equals clock ÷ 492 s within 1% in every sampled frame (+3:31 → 0.43, +5:57 → 0.72, +7:10 → 0.87, +8:09 → 0.99). Last number shown is +8:11 (frame 412), then "+≈8 MIN" (frame 413 on). 492 s is today's light time (491.9 s) and sits inside the stated range | my measurement |
| 10 | "The Moon goes dark too, less than three seconds later" / "≈2.6 SECONDS LATER · a full Moon · the last sunlight has to reach it and bounce back" (S, V 16.2–19.3, C "seconds later") — the words | OK | 2 × 384,400 km ÷ c = 2.564 s. Over the Moon's whole distance range (356,400–406,700 km): 2.38–2.71 s, always under 3 s | https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html |
| 11 | The Moon as drawn in that scene (V 16.1–24.7) | **FIX 1** | Drawn on the Sun's side of Earth, 53° from the Sun's old spot and inside the orbit circle. That is a thin-crescent position, not a full Moon. See fix 1 | my measurement |
| 12 | "Earth stops curving and flies off in a straight line" / "no pull from the Sun, so nothing bends its path" (S, V 19.3–22.4, C) | OK | Cronin (MIT): "all the planets would fly off in the direction of their current travel". Drawn path is the tangent at the point where the ring arrived (slope 0.08 measured, 0.087 expected), in the direction of travel, counter-clockwise. The strongest pull from another planet (Jupiter at its closest) is about 1/16,000 of the Sun's | https://www.livescience.com/planet-earth/what-would-happen-to-earth-if-the-sun-suddenly-vanished |
| 13 | "about thirty kilometers every second" / "≈107,000 km/h · ≈66,600 mph · the speed it already orbits at" / chip "29.78 km/s · ≈107,000 km/h" (S, V 22.4–24.7, C) | OK | NASA mean orbital velocity 29.78 km/s (range 29.29–30.29). 29.78 × 3,600 = 107,208 km/h = 66,616 mph. Today's actual speed is 30.2 km/s (see optional d) | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html |
| 14 | "almost seven times the distance to the Moon every single day" / "≈2.6 million km a day · 6.7 ×" / "each segment = the Earth–Moon distance (384,400 km)" (S, V 24.8–28.9) | OK | 29.78 × 86,400 = 2,572,992 km = 6.69 × 384,400 km (6.58–6.81 over the year). Bar measured: 804 px = 6.70 segments of 120 px | NASA Earth and Moon fact sheets |
| 15 | "The Moon comes with us" / "Earth's gravity still holds it · 1.02 km/s orbit, 1.44 km/s needed to escape" (S, V 28.9–30.4, C) | OK | NASA mean lunar orbital velocity 1.022 km/s. Escape speed from Earth at 384,400 km: √(2 × 398,600 ÷ 384,400) = 1.440 km/s. Orbital energy is negative, so the Moon stays bound | https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html |
| 16 | "But hours after dark, you could still see sunlight" (S, V 30.4–34.5) | OK | Paid off honestly by rows 20–23: at least 2.2 hours | — |
| 17 | "without sunlight, plants stop making food" / "photosynthesis needs light" / "NO LIGHT = NO FOOD" (S, V 34.5–37.7) | OK | "Photosynthesis would halt immediately" | https://www.popsci.com/science/article/2013-07/if-sun-went-out-how-long-could-life-earth-survive/ |
| 18 | "Within about a week almost the whole world is below freezing" / "expert estimates run from days to a week" / "0 °C · 32 °F" (S, V 37.8–41.4, C) | OK | Summers (George Mason): "almost the whole world into subfreezing temperatures within just two to three days". Stevenson (Caltech): "Within days to a week, Earth's surface would cool to below the freezing point of salty water". Popular Science: "Within a week, the average global surface temperature would drop below 0°F". The video takes the slow end and attributes it on screen | Live Science and Popular Science links above · https://experts.caltech.edu/news/caltech-question-month-if-sun-ceased-exist-right-now-how-long-would-mankind-survive-would |
| 19 | "on that first night look for Saturn, if it's up" / "if Saturn is up in your night sky" (S, V 41.4–44.3) | OK | Honest condition. Today Saturn is 117° from the Sun, an evening object | my calculation, JPL elements |
| 20 | "Sunlight takes about eighty minutes just to reach it" / "≈80 MINUTES" (S, V 44.4–49.5, C) | OK | Mean distance 1,432.041 M km → 79.6 min (JPL 9.537 au → 79.3 min). Range 75.0–83.8 min. Today 78.3 min | https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html |
| 21 | "then has to bounce all the way back" / "then it reflects back across space to Earth" / "THEN BACK" (S, V) | OK | Saturn shines by reflected sunlight | — |
| 22 | Map: "distances to scale (Saturn ≈ 9.5× farther than Earth) · sizes not" (V 41.4–49.5, C) | OK | Measured: Sun y = 720, Earth y = 810, Saturn y = 1578.5. Sun–Earth 90 px, Sun–Saturn 858.5 px, ratio 9.54. Real 9.54 (JPL) to 9.57 (NASA) | my measurement |
| 23 | "Saturn would keep shining for more than two hours" / "OVER 2 HOURS" / "at least 2.2 hours after our sky goes dark" / chip "≥ 2.2 HOURS AFTER OUR SKY GOES DARK" / C "shortest case (Saturn opposite the Sun in our sky)" (S, V 49.6–54.2, C) | OK | See "Saturn calculation" below. Absolute floor 2.22–2.23 h; typical opposition 2.37 h; today 2.41 h | NASA Saturn and Earth fact sheets, JPL elements |
| 24 | "You'd be watching sunlight from a Sun that no longer exists" / "reflected sunlight that left before the Sun vanished" (S, V 54.2–57.7) | OK | Follows from 20–23 | — |
| 25 | Scale and illustration labels (V) | **FIX 2** | 24.7–41.4 s has no label at all; the planet is never called an illustration. See fix 2 | frames, OCR |
| 26 | YouTube title, description, tags, pinned comment, TikTok and Instagram captions (C) | OK, except row 27 | Every number matches the table above. Nothing overstated. "more than 2 hours" without the "if Saturn is up" condition (TikTok, Instagram) is still true as stated. Sources named in the description exist and say what is claimed | copy.md |
| 27 | YouTube hashtags (C) | **FIX 3** | 9 hashtags, no #explorerman. Standing rule: 10, ending with #explorerman | project rules |
| 28 | Instagram "(link in bio)" (C) | UNCERTAIN | I cannot see the Instagram bio | — |
| 29 | Pronunciation (phonemes, all 20 lines) | OK | All numbers are spelled out. "minutes" = mˈɪnɪts (the noun), "kilometers" = kɪlˈɑːmɪɾɚz, "Saturn" = sˈæɾɜːn, "orbiting", "vanished", "exists" all normal. No misread words found | script_for_check.md |
| 30 | script_for_check.md versus the screen | OK (note) | One difference: hook sub-caption on screen reads "light takes 8 min 19 s on average"; the script says "sunlight takes…". Same meaning in context | frames |

### Saturn calculation (row 23)

Time Saturn keeps shining after our sky goes dark = (Sun→Saturn + Saturn→Earth − Sun→Earth) ÷ c. At opposition this is 2 × (Saturn's distance − Earth's distance) ÷ c, and opposition is the shortest case because Saturn is then closest to Earth.

| Case | Distances (million km) | Result |
|---|---|---|
| Floor: Saturn at perihelion, Earth at aphelion (NASA) | 1,357.554 and 152.100 | 8,042 s = 2.23 h |
| Same with JPL elements (9.023 au and 1.0167 au) | — | 7,990 s = 2.22 h |
| Lowest value in a day-by-day scan, 1850–2050 (JPL elements) | — | 8,020 s = 2.23 h (Dec 1855) |
| Mean distances at opposition (NASA) | 1,432.041 and 149.598 | 8,556 s = 2.38 h |
| Saturn on the far side of the Sun (the longest case) | 1,357.554 to 1,506.527 | 2.52–2.79 h |
| Today, 3 Dec 2026 (Saturn 9.42 au from the Sun, 8.93 au from Earth) | — | 2.41 h |

Counted from the moment the Sun vanishes, add 8 minutes: at least 2.36 h. "More than two hours" and "at least 2.2 hours after our sky goes dark" both hold in every case.

## Required fixes

### Fix 1 — the "full Moon" is drawn on the wrong side of Earth (16.1–24.7 s)

- Caption: "a full Moon · the last sunlight has to reach it and bounce back". A full Moon is on the far side of Earth from the Sun.
- Drawing: Moon at (604, 1419), Earth at (509, 1479), Sun's old spot at (540, 1120). The Moon is 53° from the Sun's direction and 305 px from the Sun; Earth is 360 px from it.
- Consequences on the map's own scale: the "last sunlight" ring passed that spot at +6:57, 75 seconds before it reached Earth, so this Moon would already be dark. A Moon there is a 20%-lit crescent and would go dark about 0.5 s after Earth, not 2.6 s.
- Change in build/scenes.py line 106: `mx, my = ex + 95, ey - 60` → `mx, my = ex - 8, ey + 96`. That puts the Moon straight "below" Earth, directly away from the Sun's old spot and outside the old-orbit circle. The gold ring then ends at y ≈ 1609, clear of the label at y = 1640.
- Captions and narration stay as they are.

### Fix 2 — missing "illustration / not to scale" labels

- 24.7–41.4 s (16 seconds) has no label, although:
  - the Moon circles 1.5 Earth radii from Earth's centre (real: 60);
  - the Earth icon beside the distance bar is 90 px against 120 px segments (real: 4 px);
  - the planet has invented continents;
  - the whole globe, oceans included, frosts over in "about a week" (Summers says oceans could last "many years, maybe decades"; Stevenson says an ice cap would begin to form).
- The script's own visual notes call for "not to scale" and "illustration" tags in these scenes. Yesterday's video had the same finding ("procedural Earth needed an 'illustration' label").
- The orbit-map label "sizes not to scale · time sped up" also does not cover Earth's motion: it travels 25° of its orbit while the clock counts 8 minutes (real: 0.006°).

Exact changes:

1. build/scenes.py line 114: `'sizes not to scale · time sped up'` → `'illustration · not to scale · time sped up'`
2. build/scenes.py, close-up scenes moonstays, tease, plants, freeze: add `text(im, (540, 1640), 'illustration · not to scale', 30, GREY, POP_B, stroke=4, alpha=0.8)`
3. build/scenes.py, perday scene: add a line under the segment caption, `text(im, (540, cy + 185), 'Earth not to scale', 30, GREY, POP_B, stroke=4)`
4. copy.md, YouTube description. Replace
   "A thought experiment. Distances on the Sun–Earth–Saturn map are to scale; the sizes of the Sun, planets and Moon are illustrations, and time is sped up."
   with
   "A thought experiment. Distances on the Sun–Earth–Saturn map are to scale. Everything else is an illustration: the sizes of the Sun, planets and Moon, the Earth–Moon gap and Earth's motion along its orbit are not to scale, Earth's continents are artistic, and time is sped up."

### Fix 3 — YouTube hashtags (copy.md)

"#shorts #space #sun #whatif #saturn #astronomy #physics #solarsystem #science" → "#shorts #space #sun #whatif #saturn #astronomy #physics #solarsystem #science #explorerman"

## Optional (worth doing in the same re-render; none blocks posting)

a. **Earth's lit side faces away from the Sun** on the orbit map (0–13.7 s and 57.7–63.6 s). The Earth and Moon sprites are lit from the left; the Sun is up and to the right. Mirroring the sprite, or rotating it so the bright limb points at the Sun, fixes it.
b. **The Moon passes in front of Earth on both halves of its loop** (28.9–41.4 s). On the far half it should be hidden. scenes.py line 155 has `or True`; draw the Moon before the Earth sprite when `math.sin(ang) <= 0`.
c. Hook sub-caption: "light takes 8 min 19 s on average" → "sunlight takes 8 min 19 s on average", to match the script.
d. Speed chip: "29.78 km/s · ≈107,000 km/h" → "avg 29.78 km/s · ≈107,000 km/h". It is the yearly mean; on 3 December the speed is 30.2 km/s.
e. Map label reads as if cut off: "… · sizes not". Two lines would be clearer: "distances to scale: Saturn is ≈ 9.5× as far from the Sun as Earth" / "sizes not to scale".
f. Description sources list "Jupiter"; no Jupiter figure is used. Drop it.
g. Loudness is −21.4 LUFS integrated (true peak −0.9 dBFS). The 29 and 30 November Shorts were −15.6 LUFS, so this one plays about 6 LU quieter.
h. The YES button covers half of Earth at 60.7–62.4 s.
i. Thumbnail has no "illustration" tag (Earth is drawn a quarter of the Sun's width). It makes no scale claim, so this is a nicety.

Round 1 verdict: FAIL

---

# Round 2 — re-check of the re-render (saved 2026-12-03 11:14)

Scope: only the changed items, as asked. New mp4 md5 58c0a778…, new copy.md md5 c504475c…; thumbnail and script file unchanged. Frames read by eye at 0.0, 1.0, 13.0, 16.4, 17.0, 18.6, 19.2, 20, 22, 24, 24.6, 26, 28.4, 30, 32, 34, 36, 36.9, 38, 40, 41.2, 43, 47, 50, 52, 56, 57.6, 59, 61, 62, 62.3 and 63.4 s.

## The three required fixes

| # | Round 1 fix | Found in Round 2 | OK? |
|---|---|---|---|
| 1 | "Full Moon" on the wrong side of Earth | 16.1–24.7 s: Moon at (500, 1575), Earth at (508, 1477), Sun's old spot at (540, 1120). The Moon is now 180° from the Sun's direction and 458 px from the Sun (Earth: 360 px), which is full-Moon geometry and consistent with "the last sunlight has to reach it and bounce back". Lit with its gold ring until about 18 s, then dark. It rides below Earth during the fly-off and stays clear of the label | OK |
| 2 | Missing "illustration / not to scale" labels | Orbit map (0–24.7 s and 57.7–63.7 s): "illustration · not to scale · time sped up". Moon-distance bar (24.7–28.9 s): added "Earth not to scale". Close-ups (28.9–41.4 s): "illustration · not to scale". Description sentence replaced exactly as specified | OK |
| 3 | YouTube hashtags | 10 hashtags, ending with #explorerman | OK |

## Optional items that were also applied

| Item | Found | OK? |
|---|---|---|
| Earth's lit side on the orbit map | Sprite mirrored. At 0 s and in the closing loop the lit side now faces the Sun's side. At 13 s (Earth at the bottom of the orbit) the dark limb is side-on to the Sun instead of facing it. Improved; fine under the "illustration" label | OK |
| Moon passing in front of Earth on the far half of its loop | Hidden behind Earth at 34.0 and 40.0 s; at 41.2 s it emerges from behind the limb; in front only on the near half (30.0 s) | OK |
| Hook sub-caption | "a thought experiment · sunlight takes 8 min 19 s on average"; now matches the script | OK |
| Speed chip | "AVG 29.78 km/s · ≈107,000 km/h" | OK |
| Map label | "distances to scale (Saturn ≈ 9.5× farther than Earth) · sizes are not" | OK |
| Saturn close-up (49.6–57.7 s) | Labelled "illustration" | OK |
| YES / NO buttons | Moved to y = 1730; they no longer cover Earth | OK (see note 1) |
| Loudness | −16.2 LUFS integrated, true peak −1.4 dBFS (was −21.4 LUFS) | OK |
| Description sources | "Jupiter" removed | OK |

## Regression check

- **Length and format:** 63.667 s (1,910 frames at 30 fps), 1080×1920, decodes with no errors. Inside 61.0–75.0 s.
- **Audio:** same narration as Round 1 (waveform correlation 0.98, zero offset, about +6 dB overall with normal limiting on the loudest syllables). Still exactly one low impact, at 49.5 s; no new sounds. The track is now 48 kHz mono AAC.
- **copy.md:** only the three requested edits (description sentence, sources, hashtags). Title, tags, pinned comment, TikTok and Instagram captions are unchanged.
- **Unchanged scenes, numbers and narration** were not re-measured; the Round 1 results stand for them.

## Required fixes remaining

None.

## Optional (none applied, none blocking)

1. At 60.7–62.4 s the YES / NO buttons now touch the bottom of the label line above them (the descenders overlap the button edge by a few pixels). Everything is legible; moving the buttons down about 15 px would separate them.
2. Earth's lit side could be rotated to point exactly at the Sun instead of mirrored.
3. Thumbnail still has no "illustration" tag. It makes no scale claim.
4. Instagram "(link in bio)" is still unverified; I cannot see the bio.

VERDICT: PASS
