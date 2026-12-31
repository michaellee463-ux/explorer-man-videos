# Facts: what the universe does in the 60 seconds of the New Year ball drop (Short, Thursday 2026-12-31)

- **Topic:** Claude's pick (Michael's queue is empty). Three candidates:
  1. **What the universe does in the 60 seconds of the New Year ball drop: CHOSEN.** It is New Year's Eve, so everybody is about to watch exactly this minute; a real 60-second clock is a natural reason to stay until the end; and big live numbers and scale jumps are this channel's proven winners.
  2. Earth is closest to the Sun around January 2-3, and yet it is winter: good myth-buster, but a small picture and a weaker reason to share.
  3. If the Sun were the Times Square ball, how far away would Earth and Pluto be? Too close to the grain-of-sand and one-inch models we already posted.
- **Angle:** one real minute, eight counters, all counting live from the moment the ball starts to move. The last number (the Sun's energy) is announced at the halfway point and locked behind "??,???,??? YEARS" until the end.
- **Using vidIQ:** 95 credits at the start, one 5-credit keyword lookup used (90 left, renews Jan 22, 2027). "new year's eve" has about 840,000 searches a month (up 269 %), "ball drop" 378,000 (up 103 %), "times square ball drop" 62,000. So the title carries "New Year's Eve" and "Ball Drop".
- **Metricool (Dec 1 to 31):** YouTube Shorts hold viewers for 20 to 41 s on average, whatever their length. Best views: Moon narrower than the USA 1,297; basketball air 851 (36 s); light-year = 1 mile 830 (41 s, the best hold); three-body 619. Scale comparisons with one clear number still win.
- **Test of the day (pacing / retention):** a real 60-second countdown clock and a falling-ball progress rail on screen for the whole video, every counter live, and the last number locked until the end. Compare the average view duration with 20-41 s for the December Shorts on 2027-01-03.

All derived numbers: `compute.py`, output in `compute_output.txt`. Every source below was opened on Dec 31, 2026.

| Claim in the video | Value | Sources |
|---|---|---|
| The New Year's Eve ball takes 60 seconds to drop (from 11:59:00 pm) | 60 s, 139 ft pole, ball 12.5 ft wide | https://www.timessquarenyc.org/nyc/nye-faq/index.aspx ; https://secretnyc.co/times-square-ball-drop-new-years-eve-guide-2027/ |
| Light needs just over one second to the Moon | 384,400 km / 299,792.458 km/s = 1.28 s (1.21 to 1.35 s between the closest and the farthest Moon) | average distance: https://science.nasa.gov/moon/facts/ ; https://www.rmg.co.uk/stories/space-astronomy/how-far-away-moon |
| In 60 seconds: 47 times farther, 11 million miles | 17.99 million km = 11.18 million mi = 46.8 Moon distances (44 to 50) | compute.py |
| Your body builds about 120 million new red blood cells | "more than 2 million cells per second" x 60 | https://openstax.org/books/anatomy-and-physiology/pages/18-3-erythrocytes ; BioNumbers 102746 (2 x 10^6 a second, from Chen et al., PNAS 2009, PMID 19805084) |
| Thousands of trillions of neutrinos fly through you | "About 100 trillion neutrinos pass through your body each second" -> 6,000 trillion; DOE: "tens of trillions" -> about 3,000 trillion at 50 trillion a second | https://icecube.wisc.edu/about-us/facts ; https://www.energy.gov/node/4450270 |
| At midnight they come up through the Earth | the Sun is 72 degrees below New York's horizon at 00:00 on Jan 1, 2027 | PyEphem (computed) |
| About 250 babies are born | 132 million births in 2025, 132.5 million in 2026 -> 251 to 252 a minute | https://ourworldindata.org/births-and-deaths ; https://www.populationpyramids.org/world-birth-rate (UN World Population Prospects 2024) |
| A star no more than 20 miles wide spins almost 43,000 times | PSR J1748-2446ad: 716 turns a second, radius under 16 km (if lighter than 2 Suns) -> width under 32 km = 19.9 mi; 716.35 x 60 = 42,981 | Hessels et al. 2006: https://ar5iv.labs.arxiv.org/html/astro-ph/0601337 ; https://mcgill.ca/newsroom/node/14444 |
| It is still the fastest known | a 2026 web search found no confirmed faster one (4U 1820-30 would only tie it, unconfirmed) | https://en.wikipedia.org/wiki/PSR_J1748%E2%88%922446ad |
| One monster black hole swallows about 200 Earths' worth of gas | J0529-4351: "the equivalent of one Sun per day" = 231 Earths a minute; 2026 re-measurement about 335 Suns a year = 212 a minute; published range 280 to 490 Suns a year = 177 to 310 | https://eso.org/public/news/eso2402/ ; https://arxiv.org/abs/2609.00278 ; mass still debated, about 17-19 billion (single-epoch) or 0.8 billion Suns (GRAVITY+): https://arxiv.org/abs/2509.13911 |
| We see it as it was 12 billion years ago | "it has taken over 12 billion years for its light to reach us" | https://eso.org/public/news/eso2402/ |
| By a rough estimate, around 2,000 stars explode | about 30 a second (Plait) to 40 a second (Astronomy magazine) -> 1,800 to 2,400; other estimates run from 1 to 130 or more a second | https://badastronomy.beehiiv.com/p/ban-447-wait-how-many-supernova-explode ; https://astronomy.com/science/how-many-supernovae-explode-each-second-in-the-universe ; https://www.iflscience.com/how-many-supernovae-are-happening-in-the-universe-every-second-more-than-you-think-79246 |
| In 60 seconds the Sun gives off enough energy for all of humanity for more than 35 million years | 382.8 x 10^24 J/s x 60 = 2.30 x 10^28 J; world energy use in 2025: just over 600 EJ (Energy Institute) or 655 EJ (IEA, total energy supply) -> 38.3 or 35.07 million years, so "more than 35 million" holds with both; the live counter uses 600 EJ and carries "≈" | https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html ; OpenStax Astronomy 16.2 ; https://www.energyinst.org/__data/assets/pdf_file/0004/1822009/Statistical-Review-of-World-Energy-2026-Summary-version.pdf ; https://www.iea.org/reports/global-energy-review-2026/global-trends ; IEA table, World 634 / 646 / 655 EJ: https://adiconsum.it/wp-content/uploads/2026/04/GlobalEnergyReview2026.pdf |

## Where scientists disagree or don't know
- **Supernovae:** nobody counts them all. The estimate depends on how many small, faint galaxies there are and how fast they made stars. The video says "by our best rough estimate" and the counter carries "≈" and "ROUGH ESTIMATE".
- **The black hole:** its mass is debated: 17 to 19 billion Suns from its light (2024), about 0.8 billion from the motion of its gas (GRAVITY+, 2025); a September 2026 paper keeps the first as its reference value and calls the second "an equally plausible alternative". Its feeding rate is known only to within a factor of about two. The video says "about two hundred".
- **Neutrinos:** published figures run from "tens of trillions" to "about 100 trillion" a second, depending on the body area used. The video says "thousands of trillions".
- **Size of the pulsar:** under 16 km radius if it is lighter than two Suns. The video says "no more than twenty miles wide".

## What is drawn to scale, what is illustration
- To scale: the clock (real seconds), the ball's place on its 139 ft pole, the light pulse from Earth to the Moon (true distance, sizes and speed, average Moon distance), the bar with 47 Moon distances, the light needed for each baby (one light per birth, placed by city population), Earth next to the Sun, the pulsar's turns (shown exactly 716 times slower).
- Real pictures: NASA Blue Marble and night lights on the globe, the Moon from NASA's Lunar Reconnaissance Orbiter camera map, shown in about tonight's phase (36 % lit).
- Illustration: the city, blood cells, the person and the neutrino streaks, the pulsar's surface and beams, the black hole (light bending computed for a non-spinning black hole; it eats gas, not planets), galaxies and flashes, the Sun's surface.
- On New Year's Eve 2026 the Moon is still below New York's horizon at midnight (it rises at about 1:45 a.m.), so the light race is about distance, not a line of sight. Said in the description.
