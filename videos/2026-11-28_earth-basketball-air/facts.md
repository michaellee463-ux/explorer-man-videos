# Facts — "If Earth Were a Basketball, How Thick Would the Air Be?" (Short, 2026-11-28)

**Using the data:** public counts (Explorerman Studio analytics still not reachable in vidIQ) show the to-scale everyday-object model is still the runaway winner — grain of sand 11,982 views / 1,047 likes (8.7%), 5.9× breakout and still gaining ~140 views/h; asteroid size-ladder long-form 14,076 (142×). Every other recent Short sits on the 1,300–1,600 plateau with 1.5–4% likes. So today = the same format (a familiar object — a basketball — as the scale) applied to a new question (how thin the air and oceans are), plus a niche outlier this week ("If Earth Were a Basketball 🏀🌍", 28K views, 14× breakout, Nov 23).

## Topic shortlist (score /10: shock · 2-second hook · proven demand · visual payoff · fit → total)
| Topic | Shock | Hook | Demand | Visual | Fit | Total |
|---|---|---|---|---|---|---|
| **Earth as a basketball: how thick is the air (and oceans, Everest, space)** | 9 | 9 | 9 (niche outlier 14× this week; our #1 format) | 9 | 10 | **46** |
| Neutron-star teaspoon vs Everest | 9 | 8 | 7 | 6 | 8 | 38 (too close to sugar-cube video) |
| If the Sun were a basketball (where's Earth / nearest star) | 8 | 8 | 9 | 8 | 10 | 43 (near-duplicate of grain-of-sand scale model) |
| Geminids preview (Dec 13–14) | 6 | 6 | 7 | 7 | 6 | 32 (Leonids done; too early) |
| How many Moons fit in Earth | 6 | 8 | 8 | 7 | 9 | 38 (overlaps Moon-vs-USA, Nov 27) |
| Deepest hole vs Earth on a globe | 7 | 7 | 6 | 7 | 8 | 35 (Kola covered in long-form Nov 11) |

Pick: the basketball atmosphere model — highest score, passes the no-repeat check (no earlier video was about the thickness of the atmosphere/oceans; the grain-of-sand Short used a 1 mm Earth for distances to planets/stars, not layer thickness), every number verifiable.

## Scale
| Claim | Value | Sources |
|---|---|---|
| Official size-7 (NBA/men's) basketball circumference 29.5 in → diameter 9.39 in = **23.85 cm (≈24 cm)** | computed | https://www.spalding.com/sizeguide/basketball ; https://www.dickssportinggoods.com/p/spalding-neverflat-nba-official-replica-basketball-29-5-20splmnbrplcnvrflbkb |
| Earth's mean diameter **12,742 km** (mean radius 6,371 km) | | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html ; https://www.britannica.com/place/Earth |
| Scale ≈ **1 : 53 million**; 1 km on Earth = 0.0187 mm on the ball | compute.py | — |

## Heights and depths (on the ball, from compute.py)
| Claim in video | Earth value | On ball | Sources |
|---|---|---|---|
| Everest = bump ~0.17 mm, "about two sheets of paper tall" | 8,848.86 m | 0.166 mm (2 sheets = 0.10–0.20 mm) | https://www.guinnessworldrecords.com/world-records/highest-mountain.html ; https://www.britannica.com/place/Mount-Everest |
| Deepest spot in the ocean = scratch ~0.2 mm deep | Challenger Deep ≈ 10,935 m | 0.205 mm | https://oceanservice.noaa.gov/facts/oceandepth.html ; https://www.britannica.com/place/Challenger-Deep |
| All the oceans, on average, a film about as thin as a human hair | mean depth 3,682 m | 0.069 mm (hair ≈ 0.017–0.18 mm, typical ~0.07) | https://oceanservice.noaa.gov/facts/oceandepth.html ; https://www.nist.gov/pml/owm/how-deep-are-earths-oceans ; hair: https://hypertextbook.com/facts/1999/BrianLey.shtml |
| Passenger jets cruise about 11 km up → 0.2 mm | ~35,000 ft = 10.7 km | 0.200 mm | https://www.faa.gov ; https://www.britannica.com/technology/airplane (typical airliner cruise 30,000–40,000 ft) |
| Space begins 100 km up → less than 2 mm, thinner than a nickel | Kármán line 100 km | 1.87 mm; US nickel 1.95 mm thick | https://www.space.com/karman-line-where-does-space-begin ; https://www.britannica.com/science/Karman-line ; nickel: https://www.usmint.gov/learn/coins-and-medals/circulating-coins/nickel |
| Space station orbits less than 1 cm above the ball | ISS ~400–420 km | 7.5–7.9 mm | https://www.nasa.gov/international-space-station/space-station-facts-and-figures/ ; https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/International_Space_Station |
| 90% of all the air lies below ~0.3 mm | ~90% of the atmosphere's mass below 16 km | 0.30 mm | https://theweatherprediction.com/basic_weather_questions/atmosphere_height.html ; US Standard Atmosphere (compute.py: p(16 km)/p0 = 0.102 → 89.8% below) |
| Half of all the air is in a layer about as thin as one sheet of paper | ~50% of the atmosphere's mass below 5.5 km (500 hPa level) | 0.103 mm; copy paper 0.05–0.10 mm | https://theweatherprediction.com/basic_weather_questions/atmosphere_height.html ; https://meted.ucar.edu/ams/wim_2014/2b.html ; compute.py standard atmosphere: 50.2% below 5.5 km; paper: https://hypertextbook.com/facts/2001/JuliaSherlis.shtml |
| "Almost every breath you've ever taken came from that one paper-thin layer" | People breathe the air around them; almost everyone lives far below 5.5 km (highest permanent towns ~5,100 m) | — | https://www.britannica.com/place/La-Rinconada (highest settlement) |
| On-screen: "To scale, the air is thinner than this line" (3 px arc on a ~780 px Earth) | half the air = 0.103/238.5 × 780 ≈ 0.34 px | — | compute.py |

Wording kept honest: "about two sheets", "about as thin as a hair", "about as thin as one sheet of paper" (0.103 mm vs 0.05–0.10 mm paper), "less than two millimeters", "less than one centimeter". Icons for the jet and the ISS are marked "not to scale"; every height, depth, paper, hair and nickel thickness in the zoomed views is drawn to scale.
