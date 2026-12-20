# 2026-12-02 (Wednesday long-form) — How Many Times Can You Cut the Universe in Half?

Using vidIQ: credits are 0 until Dec 22, 2026 (balance checked, free), so no paid lookups. Topic chosen by Michael (Dec 1, 22:43 ET): "Do one like this" with a link to Quantum Slice's "Cutting the Universe in Half Until the Planck Length" (youtu.be/eKRdjG4Cwoc, a 16:9 long-form). It fits the channel's #1 format (size/scale LADDERS: asteroid ladder long-form 16K YouTube / 15.8K TikTok) and Wednesday is long-form day.

Topic shortlist: requested by Michael, so no scoring round. Overlap check: "Powers of Ten: The ENTIRE Scale of the Universe" (long-form, before Nov 6) and "You vs. The Smallest Thing in the Universe" (Short) covered the same range as a powers-of-ten zoom. This video is a different format and question: a halving ladder with a live cut counter, answering "how many cuts?" (≈205), with new twists (you are less than halfway; proton → Planck is as many cuts as universe → Earth).

Test: requested-format remake (halving ladder) + live CUT counter HUD with the total hidden ("?") until the reveal + two honest twists + one-word comment pick.

## Sourced facts (each with ≥2 independent sources where possible)
| Claim | Value used | Sources |
|---|---|---|
| Observable universe diameter | about 93 billion light-years | Britannica "observable universe" ("approximately 93 billion light-years in diameter"); Astronomy.com "How immense is the universe" ("approximately 93 billion light-years") |
| Laniakea supercluster (our home supercluster) | about 500 million light-years across; ~100,000 galaxies | Univ. of Hawaiʻi news (500 M ly, 100,000 galaxies) https://manoa.hawaii.edu/news/article.php?aId=6711 ; Physics Today (520 M ly) ; Tully et al. 2014, Nature 513, 71 |
| Milky Way diameter | about 100,000 light-years | NASA Imagine the Universe ("about 100,000 light years") https://imagine.gsfc.nasa.gov/features/cosmic/milkyway_info.html ; Chandra/Harvard "our galaxy" |
| Nearest star, Proxima Centauri | 4.24 light-years | NASA Sun facts (4.24 ly) https://science.nasa.gov/sun/facts/ ; ESO eso1629 ("just over four light-years") |
| Neptune's orbit | 30.07 AU from the Sun (diameter ≈ 60 AU) | NASA Neptune fact sheet (semimajor axis 30.069 AU) ; NASA planetary data |
| Sun | radius 695,700 km (≈1.39 million km wide) | NASA Sun fact sheet (vol. mean radius 695,700 km) ; NASA Sun facts ("about 1.4 million km") |
| Earth | mean radius 6,371 km (12,742 km wide) | NASA Earth fact sheet ; (standard value) |
| A person | 1.7 m, illustrative adult height | illustrative, not a statistic |
| Red blood cell | about 7.8 µm across | Britannica "blood: red cells" (≈7.8 µm) ; BioNumbers 108239 (7.7 µm) |
| Flu virus | about 80–120 nm (≈100 nm) | Boston University influenza agent sheet (80–120 nm) ; BioNumbers 101585 (85–120 nm) |
| Atom | hydrogen ≈ 0.1 nm wide (2 × Bohr radius 0.0529 nm); typical atoms 1–2 Å radius | Britannica "atom" (radius 1–2 Å) ; CODATA Bohr radius |
| Nucleus vs atom (hydrogen) | like a grain of sand in a football field (ratio ≈63,000 → 1.6 mm on 100 m; fact-check corrected Britannica's marble, which is for heavier atoms) | derived (compute.py) |
| Proton | charge radius 0.841 fm (≈1.7 fm wide) | PDG 2024 (0.84075 fm, CODATA 2022) https://pdglive.lbl.gov/view/S016CR ; Physics World (0.8406 fm) |
| Planck length | 1.616 × 10⁻³⁵ m | CODATA 2018 1.616255e-35 ; Caltech constants table (1.61605e-35) ; OEIS A078300 (1.6162e-35) ; Fermilab Today 2013 (1.6e-35) |
| Planck length is not proven to be the smallest length; current laws may not hold there; it is the best estimate of a minimum length until a theory of quantum gravity | — | Fermilab Today, "Planck length, minimal length?" (Nov 1, 2013) ; Big Think "What is the smallest possible distance in the universe?" |

## Derived (compute.py → compute_output.txt)
- Cuts to go from the universe's width down to the Planck length: log2(8.80e26 m / 1.616e-35 m) = 205.08 → **about 205 cuts** (after 205 cuts the piece is 1.71e-35 m, just above it; the 206th goes below). Robust to inputs: 90–94 bn ly or Planck 1.6e-35 → 205.0–205.1.
- Cut at which the piece is as wide as: Laniakea ≈ 7.5 (≈8), Milky Way ≈ 19.8 (≈20), Sun→Proxima ≈ 34.4 (≈34), Neptune's orbit ≈ 46.5 (≈46–47), Sun ≈ 59.1 (≈59), Earth ≈ 65.9 (≈66), person ≈ 88.7 (≈89), red blood cell ≈ 106.5 (≈106), flu virus ≈ 112.8 (≈113), hydrogen atom ≈ 122.6 (≈123), proton ≈ 138.6 (≈139).
- First cut: piece = 46.5 billion light-years.
- A person is at cut ≈89 of ≈205: less than halfway. In powers of ten: person→universe 26.7, person→Planck 35.0, so a person is closer (in orders of magnitude) to the universe's size than to the Planck length.
- Proton → Planck ≈ 66.5 cuts; universe → Earth ≈ 65.9 cuts → about the same number of cuts (≈66).
- After the proton (cut ≈139), about two-thirds (67.6%) of the cuts are done; the last ≈66 cuts go past anything we have measured.
| Quarks and electrons have no measured size (point-like); collider limits: quarks not larger than ~10⁻²⁰ m (CMS/LHC); quarks and leptons smaller than ~0.001 of a proton | ~10⁻²⁰ m | CERN "CMS looks deep inside quarks" https://home.cern/cms-looks-deep-inside-quarks/ ; Fermilab Today "Smallest of the small" (Mar 9, 2012) |

- Deepest look by colliders ≈ 10⁻²⁰ m → cut ≈ 155.8 (≈156); ≈49 cuts are left below that, down to the Planck length (with Fermilab's 0.001-proton limit: cut ≈148.6).
| Sun's distance from the Milky Way's centre | about 26,000 light-years | NASA ; ESA (Gaia) — added from the fact-check |
