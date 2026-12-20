# Facts: "How Long Would It Take to WALK Around Every Planet… and the Sun?" (Short, 2026-11-29)

**Using vidIQ:** every paid vidIQ call failed with "Not enough credits" (0 credits; the channel-videos, outliers, trending and keyword calls were not run), so today runs on Metricool. Metricool's TikTok per-post data (Nov 10–22) shows the **asteroid size-ladder long-form at 15,742 views / 56 shares**, about 15× the next post (grain of sand 1,078, Voyager 1,071, Starship size 845, Jupiter What If 676), with ocean, biology and health posts last (152–264). YouTube channel totals: subscribers 29 → 3,920 (Nov 19 → 28). Metricool's YouTube per-video fields came back empty again. **Choice made because of it:** another **ladder**, rung by rung and to scale, on a human-scale unit (walking), as a Short and in the overdue series slot (How Long #2).

## Topic shortlist (Fable max subagent; criteria 1–10: shock · hook · demand · visual · scale fit · repeat-safety/verifiability → /60)
| Topic | Total | Note |
|---|---|---|
| **Walk around every planet and the Sun (How Long #2)** | **50** | proven ladder format + human-scale unit; new core comparison (circumferences, not distances) |
| Valles Marineris as long as the USA | 46 | third US-map / Mars-feature Short |
| How heavy is a cloud | 41 | off-niche; non-space Shorts flopped |
| Europa has more water than Earth | 41 | reuses the water-ball visual; inferred ocean |
| Great Red Spot shrinking | 39 | "centuries old" is shaky |
| Drive a car straight up | 39 | repeats How Long #1's car device |
| Venus day longer than its year | 36 | overused fact |
| Saturn would float | 36 | overused; needs caveats |

**Pick:** walking around each world's equator. It passes the no-repeat check: How Long #1 (Nov 7) drove to the Moon, Sun and Proxima, which are distances to things, not laps around them. Every number is verifiable.

## Assumptions (stated on screen and in the description)
- Walking pace **5 km/h (about 3 mph)**, nonstop (no sleep, no breaks), once around the **equator**.
  - 1.4 m/s (5.0 km/h; 3.1 mph) is "the typical walking speed": https://www.wikiwand.com/en/articles/Walking_pace (mirror of Wikipedia "Walking pace").
  - "The average walking speed for adults is about 3 miles per hour": https://www.healthline.com/health/exercise-fitness/average-walking-speed
- Earth has oceans, so the narration says "if a road circled the equator". The giant planets and the Sun have no solid surface, so the narration says "No solid ground, so we're only counting the distance" and "If you could stand on it".

## Sizes (equatorial diameters)
| Body | Diameter km (NASA NSSDC) | JPL SSD equatorial radius ×2 | Circumference (compute.py) |
|---|---|---|---|
| Pluto | 2,376 | 2,376.6 | 7,464 km |
| Moon | 3,475 | (NSSDC Moon fact sheet; JPL planets table has no Moon) | 10,921 km (~6,800 mi; 2π × 1,738.1 km) |
| Mercury | 4,879 | 4,881.1 | 15,328 km |
| Mars | 6,792 | 6,792.4 | 21,338 km (~13,300 mi) |
| Venus | 12,104 | 12,103.6 | 38,026 km |
| Earth | 12,756 | 12,756.3 | 40,075 km (~24,900 mi; 2π × 6,378.1 km equatorial radius) |
| Neptune | 49,528 | 49,528 | 155,597 km |
| Uranus | 51,118 | 51,118 | 160,592 km |
| Saturn | 120,536 | 120,536 | 378,675 km |
| Jupiter | 142,984 | 142,984 | 449,197 km (~279,000 mi) = 11.2 Earth laps |
| Sun | radius 696,000 km | (NASA Sun fact sheet, HyperPhysics) | 4,373,097 km ≈ **4.37 million km** (~2.7 million mi) = **109** Earth laps; Space.com: "about 2,715,396 miles (4,370,006 km)" |

Sources: https://nssdc.gsfc.nasa.gov/planetary/factsheet/index.html · https://ssd.jpl.nasa.gov/planets/phys_par.html · https://radiojove.gsfc.nasa.gov/education/sun/basics/material/sunfacts.htm (volumetric mean radius 696,000 km) · https://www.space.com/17001-how-big-is-the-sun-size-of-the-sun.html · https://hyperphysics.gsu.edu/hbase/solar/sun.html ("The radius of the sun at 696,000 km is 109 times the Earth's radius").

## Walk times at 5 km/h nonstop (compute.py → compute_output.txt)
| Body | Days | Said / shown |
|---|---|---|
| Pluto | 62.2 | "sixty-two days" / 62 DAYS |
| Moon | 91.0 | "ninety-one days, about three months" |
| Mercury | 127.7 (4.2 mo) | "about four months" / 128 DAYS |
| Mars | 177.8 (5.8 mo) | "almost six" (months) / 178 DAYS |
| Venus | 316.9 | "three hundred seventeen days" |
| Earth | 334.0 (11.0 mo, 0.91 yr) | "three hundred thirty-four days… just under a year" |
| Neptune | 3.55 yr | "over three and a half years" / 3.6 YEARS |
| Uranus | 3.66 yr | "over three and a half years" / 3.7 YEARS |
| Saturn | 8.64 yr | "over eight and a half years" / 8.6 YEARS |
| Jupiter | 10.25 yr | "about ten years" / 10.2 YEARS |
| Sun | 99.77 yr (103.3 yr at exactly 3 mph) | "about one hundred years" / ≈100 YEARS |

- Earth's 334-day walk is **0.92%** of the Sun's 36,442-day lap → "less than one percent of the lap".
- Light (299,792.458 km/s) covers 4.373 million km in **14.6 s** → "about fifteen seconds".
- "Most people would not live long enough to finish": a lap takes about 100 years, and the world's life expectancy at birth is about 73 years (UN World Population Prospects 2024; WHO), far below 100 → true for most people.
- HUD "SUN LAP" bar = that world's walk time ÷ the Sun's lap time (e.g., Jupiter 10.3%).

## Visual notes
- Planet strips and the Sun/Jupiter/Earth view are drawn to true relative scale (diameters above). Saturn's spacing allows for its rings. The close-up "hero" planets are not to scale (labelled "SIZES TO SCALE" only on the strip). The walker is not to scale (labelled on frame 0).
- 3D planets: Blender (bpy 5.3, Cycles CPU) procedural renders for the Moon, Mars, Earth, Jupiter, Saturn and the Sun; Pluto, Mercury, Venus, Uranus and Neptune are procedural numpy spheres with the same lighting. These are illustrations, not photos.

## Fix round 1 (independent fact-check)
- On-screen circumferences now use 2π × equatorial radius (JPL/NSSDC): Pluto 7,466 km, Moon 10,921, Mercury 15,334, Mars 21,339, Venus 38,025, Earth 40,075 (was π × rounded diameter, 1–6 km off). Day counts unchanged (62, 91, 128, 178, 317, 334).
- The tease frame now shows Earth drawn to scale with the Sun (29 px vs a 3,200 px Sun), labelled "EARTH & SUN TO SCALE". The old strip is fully hidden.
- The HUD now lands exactly on each card's value (Neptune 3.6 YEARS). The SUN LAP bar holds at Jupiter's 10% until the reveal. "JUST UNDER 1 YEAR" on screen became "ABOUT 11 MONTHS" (the voice still says "just under a year").
- "walker not to scale" was added to the Sun view and the thumbnail. Audio was normalized to about −15.6 LUFS, peak −1.4 dBFS.
- Life expectancy sources: UN WPP 2024 (73.3 yr) https://population.un.org/WPP/Publications/Files/WPP2024_Key-Messages.pdf ; WHO 2024 (71.4 yr) https://www.who.int/news/item/24-05-2024-covid-19-eliminated-a-decade-of-progress-in-global-level-of-life-expectancy
