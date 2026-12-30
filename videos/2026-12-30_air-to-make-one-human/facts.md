# Facts: how much air do you need to make one human? (long-form, Wednesday 2026-12-30)

- **Topic:** Michael's queue (first line under Long-form): "This video will be about changing the air on earth into a human. The tagline will be how much air do you need to make one human? And the video will be about physically changing all the atoms in Air needed to make one human and if it's theoretically possible according to physics if we had such a machine. Include visualizations for each part of the video".
- **Angle:** two machines. Machine 1 only SORTS the atoms that are already in air: nitrogen, oxygen, hydrogen and carbon are 97 % of a body, and the carbon alone needs a 42 m cube of air. It gets stuck on the last 3 % (calcium, phosphorus, iron), which air does not have. Machine 2 CHANGES atoms (nuclear physics, first seen in 1919): then one bedroom of air is enough, at the price of about 48 Hiroshima bombs of energy. Does physics allow building a human atom by atom? No known law forbids it (Feynman), an exact copy is forbidden (no-cloning). Payoff: a working machine that turns air into humans already exists: plants.
- **Using vidIQ:** 110 credits at the start, one 5-credit keyword lookup used (105 left, renews Jan 22, 2027). People search "human body" (about 1.67 million a month), "oxygen" (1.86 million), "hydrogen" (2.05 million) and "human body facts" (260,000), but almost nobody searches "what are humans made of" (under 750). So the title carries the curiosity question (Michael's tagline) with HUMAN and AIR in it, and the first line of the description and the tags carry "human body" and "human body facts".
- **Metricool (Nov 28 to Dec 30):** the last long-forms keep viewers for about 30 s on average (Dec 23 Riemann 32 s, Dec 9 time travel 28 s, star sizes 12 s). Size comparisons and scale ladders are still the best performers.
- **Test of the day (pacing + hook):** a "HUMAN BUILT %" meter with the first real answer by 0:38, which stalls at 97 % (open loop) and only reaches 100 % at 1:59. Compare the average view duration with Dec 23 (32 s) and Dec 9 (28 s) on 2027-01-02. Also the first video made without Blender (three.js in headless Chromium).

All derived numbers: `compute.py`, output in `compute_output.txt`. Every source below was opened on Dec 30, 2026 unless marked.

## 1. What a person is made of
| Claim | Value | Sources |
|---|---|---|
| Elements in a 70 kg (154 lb) reference person | O 43, C 16, H 7, N 1.8 kg; Ca 1.0, P 0.78 kg, iron 4.2 g and others | Emsley (1998) and Bowen (1979) tables: https://www.knowledgedoor.com/2/elements_handbook/element_abundances_in_the_human_body.html ; https://en.wikipedia.org/wiki/Composition_of_the_human_body |
| O + C + H + N | 67.8 kg = 96.9 % ("97 %"); the rest 2.2 kg = 3.1 % | compute.py section 1 |
| Hydrogen is 62 % of your atoms | 62.2 % by count | compute.py; Wikipedia table gives 62 % |
| About 7 octillion atoms (7 followed by 27 zeros) | 6.7 x 10^27 | compute.py; Jefferson Lab / Wikipedia give about 7 x 10^27 |
| No calcium: no bones | 98 % of the body's calcium is in the bones | https://ods.od.nih.gov/factsheets/Calcium-HealthProfessional/ |
| No phosphorus: no DNA | phosphate links the backbone of DNA | https://nigms.nih.gov/node/144616 |
| No iron: blood can't carry oxygen | iron is "an essential component of hemoglobin, an erythrocyte protein that transfers oxygen from the lungs to the tissues"; most of an adult's 3 to 4 g of iron is in hemoglobin | https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/ |

Uncertainty: a real person has 13 to 16 kg of carbon depending on body fat (Wikipedia's 70 kg table says 18 % = 13 to 16 kg). With 13 kg the biggest cube would be about 39 m and 61,000 m3 instead of 42 m and 75,500 m3. Said in the description.

## 2. The air (20 °C / 68 °F, sea level, 50 % humidity)
| Claim | Value | Sources |
|---|---|---|
| Dry air: nitrogen 78.084 %, oxygen 20.946 %, argon 0.934 % | in 10,000 molecules: 7,808 / 2,095 / 93 / 4 CO2 | https://www.noaa.gov/jetstream/atmosphere |
| CO2 | 429.18 ppm (Mauna Loa, November 2026) = 4.3 in 10,000 ("about four") | https://gml.noaa.gov/ccgg/trends/ |
| Density 1.199 kg/m3, water vapour 8.6 g/m3, CO2 0.776 g/m3 | ideal gas law + Magnus formula | compute.py section 2 |

## 3. Machine 1: sorting. The cubes (drawn to scale)
| Element | Needed | Air needed | Cube | On screen |
|---|---|---|---|---|
| Nitrogen (N2) | 1.8 kg | 2.0 m3 | 1.26 m = 4.1 ft | "4 ft", up to the chest of a 1.75 m person (72 %) |
| Oxygen (O2) | 43 kg | 156 m3 | 5.38 m = 17.7 ft | "almost eighteen feet" |
| Hydrogen (water vapour, 50 % humidity) | 7 kg | 7,256 m3 | 19.4 m = 63.5 ft | "about six stories" (6.1 at 3.2 m) |
| Carbon (CO2) | 16 kg | 75,533 m3 (91 tonnes of air) | 42.3 m = 138.7 ft | "about 75,000 cubic meters" |

- The biggest cube contains enough of all four elements, so 75,500 m3 is the answer for machine 1.
- 92 % of the Statue of Liberty's height, heel/base to torch: 151 ft 1 in = 46.05 m: https://home.nps.gov/stli/learn/historyculture/statue-statistics.htm
- 30.2 Olympic pools of 2,500 m3 (50 x 25 m, "assuming a nominal depth of 2 m"): https://en.wikipedia.org/wiki/Olympic-size_swimming_pool (a 3 m deep pool would make it 20; the description says which depth is used).
- About 13 years of breathing: adults inhale 15.7 to 16.0 m3 a day (EPA Exposure Factors Handbook, ages 21 to 60): https://19january2021snapshot.epa.gov/sites/static/files/2015-09/documents/efh_highlights_chap6.pdf -> 12.9 to 13.2 years.

## 4. Machine 2: changing the atoms
| Claim | Value | Sources |
|---|---|---|
| The number of protons decides the element: 7 nitrogen, 8 oxygen, 20 calcium | atomic numbers | NIST: https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl |
| Your own weight in air is one bedroom | 70 kg = 58.4 m3 = 16 x 16 ft with an 8 ft ceiling; 1,294 times less air than machine 1 | compute.py section 4 |
| 1919: Rutherford reported breaking nitrogen atoms with alpha particles; oxygen was left behind | N-14 + He-4 -> O-17 + H-1 (oxygen seen in Blackett's 1924-25 photographs: 23,000 pictures, 8 forked tracks) | https://cerncourier.com/a/rutherford-transmutation-and-the-proton/ |
| Cosmic rays turn six or seven kilos of nitrogen into carbon(-14) a year, worldwide | 1.64 (modern) to 1.88 (long-term) atoms per cm2 per second = 6.1 to 7.0 kg a year | https://arxiv.org/abs/1206.6974 |
| About 48 Hiroshima bombs, even for a perfect machine | 10 % of a human's mass is hydrogen, whose nucleus is a free proton; pulling those protons out of nitrogen and oxygen nuclei costs binding energy, so rebuilding 70 kg of air into a human ADDS 33.5 g of mass (the extra protons alone would make it lighter: proton + electron 1.007825 u, neutron 1.008665 u); E = mc2 = 3.0 x 10^15 J = 0.72 megatons = 48 x 15 kilotons (0.84 TWh: about 14 minutes of the whole world's electricity, or 35 days of a 1 GW plant) | isotope masses NIST; 15 kt: https://www.osti.gov/opennet/manhattan-project-history/Events/1945/hiroshima.htm |

## 5. Does physics allow it?
| Claim | Value | Sources |
|---|---|---|
| IBM 1989: three letters, 35 atoms, 22 hours, two scientists (Don Eigler, Erhard Schweizer) | xenon atoms on nickel, September 1989 | https://www.ibm.com/history/nanotechnology ; https://en.wikipedia.org/wiki/IBM_(atoms) ; Nature 344, 524 (1990) doi:10.1038/344524a0 |
| At that speed: 36 trillion times the age of the universe | 7 x 10^27 atoms / 35 x 22 h = 5.0 x 10^23 years = 3.6 x 10^13 x 13.8 billion years | compute.py section 6 |
| Feynman, Dec 29, 1959 | "The principles of physics, as far as I can see, do not speak against the possibility of maneuvering things atom by atom." | https://s2.smu.edu/ee/smuphotonics/Nano/FeynmanPlentyofRoom.pdf |
| A perfect copy of an unknown quantum state is impossible | "one cannot make a perfect copy of an unknown quantum state" | https://physicstoday.aip.org/quick-study/the-no-cloning-theorem-1760088914499 ; Wootters & Zurek, Nature 299, 802 (1982) |
| Two atoms of the same kind are truly identical, so building a human does not need your "original" atoms | | https://profmattstrassler.com/articles-and-posts/particle-physics-basics/the-structure-of-matter/atoms/atoms-of-an-isotope-are-identical-literally/ |
| July 2026: first cell built from scratch that can grow and divide ("SpudCell", Kate Adamala's group, University of Minnesota); not alive | "The cell is not alive by any definition."; "They're cells but they're not alive."; bioRxiv preprint, July 2, 2026, not peer reviewed as of Dec 24, 2026; "can't survive without constant deliveries of food and ribosomes"; first divided by "mechanical extrusion through a membrane filter", its genetically encoded division has a lower yield (manuscript: https://biotic.org/research/spudcell/spudcell-manuscript.pdf) | https://www.quantamagazine.org/for-the-first-time-a-cell-built-from-scratch-grows-and-divides-20260701/ ; https://www.sciencenews.org/article/spudcells-synthetic-life-lab-made-cell ; https://www.bioscience.com.pk/en/subject/biology/scientists-create-a-36-gene-cell-that-can-reproduce-but-its-own-creator-refuses-to-call-it-alive |

"No known law of physics says no" is a statement about known laws, not a proof that it can be done; the video says we are nowhere close.

## 6. The machine that already exists
| Claim | Value | Sources |
|---|---|---|
| Plants take carbon dioxide from the air and use sunlight to turn it into food; plant mass comes mostly from air and water | | https://www.csun.edu/scied/2-longitudinal/plant_mass/index.htm |
| The carbon you breathe out is the carbon plants took from the air; people exhale about 2.3 lb of CO2 a day | 285 g of carbon a day -> 16 kg in 56 days ("about two months") | https://www.nrdc.org/stories/do-we-exhale-carbon |
| "Nearly every carbon atom in your body was once floating in the sky" | food chains start with photosynthesis (small exceptions: a little mineral carbon) | same |
| More than 3,000 carbon atoms a second turn back into nitrogen inside you | carbon-14 decays to nitrogen-14; 3.08 kBq in a 70 kg person (3,000 to 3,700 depending on how much carbon you carry) | https://hps.org/publicinformation/ate/faqs/faqradbods.html ; https://en.wikipedia.org/wiki/Carbon-14 ; compute.py |

## What is drawn to scale, what is illustration
- To scale: the person (1.75 m), the four air cubes, the Statue of Liberty (46 m, simplified), the house and buildings (3.2 m per floor), the 30 pools, the bedroom, the 10,000-molecule grid (exact counts), the "HUMAN BUILT" meter (filled by area), the 13-year calendar.
- Illustration: atoms drawn as balls (a real person has 7 x 10^27, the picture uses 130,000; colours follow the real shares), nuclei, the cosmic-ray shower, the IBM surface (35 atoms, positions simplified), the dividing cell, the breath and the plant flows.
