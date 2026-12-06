# Facts — How Long Would It Take To #4: "If Earth Stopped Orbiting, How Long Until We Hit the Sun?" (2026-12-06)

Using vidIQ: 0 credits (renews Dec 22), so no paid lookups; topic chosen from Metricool analytics (brand 7928588) + web trend searches.

## Topic choice
Shortlist and scores: build/topic_shortlist.md (1 fall into the Sun 44/50 · 2 cloud weighs 100 elephants 39 · 6 What If Moon disappeared 39 · 3 You vs tardigrade 32 · 4 Geminids 30 · 5 Dec 23 supermoon 28).
Fable 5.2 pick: #1. Reason: the only candidate that is both the due series entry (last series Dec 3) and a planet ladder, the channel's top format (asteroid ladder 28,313 YT views; grain of sand 22,866); cloud is off-niche (biology/ocean/health sit at 50–180 views); Moon-disappeared relies on modelled tilt claims. Lead with the ladder (How Long #3's locked '?' got 110 views at 1.5 days).

## Claims (≥2 independent sources each; all derived numbers computed in compute.py → compute_output.txt)
| # | Claim (as said/shown) | Value used | Sources |
|---|---|---|---|
| 1 | Earth orbits the Sun at about 67,000 mph (about 30 km/s), almost entirely sideways | 29.78 km/s = 66,627 mph (computed from GM☉ and 1 AU) | NASA "It's Surprisingly Hard to Go to the Sun" (2018) https://www.nasa.gov/solar-system/its-surprisingly-hard-to-go-to-the-sun/ ; Universe Today https://www.universetoday.com/139766/... ; NASA NSSDCA Earth fact sheet (29.78 km/s) |
| 2 | Earth is always falling toward the Sun; its sideways speed makes it keep missing | qualitative (orbit = free fall) | West Texas A&M Univ., C. S. Baird https://wtamu.edu/~cbaird/sq/2013/07/01/why-doesnt-the-earth-fall-down/ ; Smithsonian NASM How Things Fly https://howthingsfly.si.edu/ask-an-explainer/why-does-earth-not-fall-sun-we-fall-earth ; NASA (above: "cancel that sideways motion") |
| 3 | Stop Earth dead in its orbit and it falls in about 65 days | 64.56 days to the Sun's surface (point-mass free fall from 1 AU, t = P/(4√2) to centre 64.57 d) | Universe Today (Dr. Rothstein: "about 65 days") https://www.universetoday.com/129801/earth-stopped-orbiting-sun/ ; Smithsonian ("about 64 days", from Aatish Bhatia / Wired) https://www.smithsonianmag.com/smart-news/if-earths-orbit-stopped-we-would-have-about-month-contemplate-our-doom-180953781/ ; compute.py |
| 4 | Day 1 Earth falls only ~22,000 km (under two Earth-widths, Earth 12,742 km) | 22,135 km | compute.py (½·g·t², g = 0.00593 m/s²); Earth diameter NASA fact sheet |
| 5 | Crosses Venus's orbit ~day 41, halfway ~day 53, Mercury's orbit ~day 57 | 41.2 / 52.8 / 57.0 | Universe Today 129801 ("41 days… day 57"); compute.py |
| 6 | Sunlight ~6.7× stronger at Mercury's orbit | (1/0.387)² = 6.7 | compute.py; NASA Mercury fact sheet (solar irradiance 9,082 W/m² vs 1,361 = 6.67×) |
| 7 | Hits the Sun at about 616 km/s (about 1.4 million mph) | 616.2 km/s = 1,378,485 mph | compute.py (v = √(2GM(1/R☉ − 1/AU))); matches the Sun's surface escape speed 617.7 km/s (NASA Sun fact sheet) |
| 8 | Planet fall times (from mean distance, to the Sun): Mercury ~15½ d, Venus ~40 d, Mars ~4 months (121 d), Jupiter ~2.1 yr, Saturn ~5.2 yr, Neptune ~29 yr | 15.5 / 39.7 / 121.4 d / 2.10 / 5.24 / 29.15 yr | semi-major axes & periods: NASA NSSDCA Planetary Fact Sheet; JPL SSD planetary elements; formula check vs Universe Today Earth figure; compute.py |
| 9 | NASA: it takes 55 times more energy to go to the Sun than to Mars | 55× (NASA's figure) | NASA (2018 Parker article, above); Universe Today 139766 ("55 times as much energy") |
| 10 | The last day: 24 h before impact the Sun looks ~5° wide ("almost 10×" today's 0.53° Sun: exactly 9.2×), 1 h before ~36° ("a fifth of the sky": 36.2/180 = 0.20 horizon to horizon) | 4.93° / 36.2° | compute.py (Sun radius 695,700 km, IAU nominal / NASA) |

## Caveats to state (description)
- Thought experiment: Earth (and only Earth) stops dead; point-mass model, ignoring that the Sun's tides and heat would start tearing Earth apart in the final minutes. Times are to the Sun's visible surface; 'about' everywhere.
- Fall times for other planets use each planet's mean distance (their orbits are slightly elliptical).
- Do NOT claim oceans boil away (intercepted sunlight over the fall ≈1.8e25 J ≪ 5e26 J needed just to heat the oceans to boiling).
- Do NOT say the Moon falls with us (only if it stops too).
- 'Orbiting', not 'spinning' (What If #2 was spin).
- Sizes in Blender shots: the opening Earth-vs-Sun close approach is to scale (Earth = 1/109 of the Sun's width); orbit maps show distances to scale with enlarged planet dots.
| 11 | To hit the Sun you must cancel most of the 67,000 mph sideways speed | 26.92 of 29.78 km/s (90%) to graze the surface | compute.py; NASA 2018 (Parker needed to shed ~53,000 mph to skim the corona) |
| 12 | Uranus not shown in the ladder (14.9 yr in compute_output.txt) | — | — |
