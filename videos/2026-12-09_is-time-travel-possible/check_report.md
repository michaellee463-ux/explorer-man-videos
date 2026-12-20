# Independent fact-check: Is Time Travel Possible? (Explorer Man long-form, Wed 2026-12-09)

Step B, done by a checker who did not make the video. Checked: `is-time-travel-possible.mp4`, `thumbnail.jpg`, `script_for_check.md`, `phonemes.txt`, `copy.md`. I did my own research first; `facts.md`, `qc_report.md` and `build/` were read only afterwards, as a cross-check. Nothing was edited, posted or committed. This file is the only file I wrote.

## Verdict: FAIL (one required fix, a render defect; no factual error found)

- Every number, date, name, quote and citation in the video and the copy checked out against my own sources and my own Python.
- One on-screen defect must be fixed before posting: two text lines are drawn on top of each other under the time-stretch chart (about 1:17 to 1:23).
- The fix is a one-line layout change and a re-render of that one beat. It changes no audio and no timing, so the chapters stay valid. With it fixed I expect a PASS; the re-check only needs frames from 1:16 to 1:24.

## Required fixes

1. **Overprinted text under the time-stretch chart**
   - Where: the video, 1:17.0 to 1:23.1 (76.97 s to 83.07 s: every frame in which the chart "HOW MUCH TIME STRETCHES" is on screen). Cause: `build/scenes_a.py`, `sc_tease2()`, lines 375 and 381.
   - What is wrong: the x-axis label `SPEED, AS A SHARE OF LIGHT SPEED` and the note `exact curve from special relativity (to scale)` are both drawn centred on the same point (x 570, y 962 px), so they overprint each other. The note cannot be read and the axis label looks smeared. `script_for_check.md` lists both strings as on-screen text.
   - Correct result: the same two strings, wording unchanged, each on its own line. One way: leave the axis label where it is and draw the note as a subtitle under the chart title, for example `text(im, (ox + 10, 300), 'exact curve from special relativity (to scale)', 20, DIM, SEMI, 'lm', stroke=0)`. That area (x 210 to 640, y 288 to 310) is empty in the current render; the curve only reaches that height near x 936.
   - Source: none needed. The wording and the curve are correct (time stretch 1.155, 2.294 and 7.089 at 50%, 90% and 99% of light speed; the curve traced from the frame matches the formula within about 1 px).
   - Re-check after the fix: one frame at 1:20. Both lines readable, nothing else moved, audio and duration unchanged.

## Optional suggestions (not blocking)

1. **"Every way" is not literally exhaustive (recommended, cheap in the description).**
   - `copy.md`, YouTube description, first paragraph: `Here is every known way to travel through time, from proven to maybe impossible, and what physics says in 2026.` → `Here are the main known ways to travel through time, from proven to maybe impossible, and what physics says in 2026.`
   - The video says the same at 0:10 to 0:14.8 (on screen `EVERY WAY TO TRAVEL THROUGH TIME`; spoken "Here's every way to travel through time"). I did not make this a required fix: the bar on screen immediately lists what is covered, the hook is delivered, and the verdict line is carefully scoped ("every design we've looked at"). If you re-voice anyway: `THE MAIN WAYS TO TRAVEL THROUGH TIME` / "Here are the main ways to travel through time". Re-voicing changes that clip's length, so either keep the next line starting at 14.80 s or re-derive all timings and chapters.
   - Why: other published proposals are not in the video, for example rotating black holes, van Stockum dust and the "Roman ring" (https://en.wikipedia.org/wiki/Time_travel) and the Misner, Deutsch-Politzer and Taub-NUT spacetimes (https://plato.stanford.edu/archives/sum2019/entries/time-machine/).
2. **The Large Hadron Collider is switched off right now.** Run 3 ended in June 2026 and Long Shutdown 3 began on 29 June 2026, expected to last up to four years (https://home.cern/science/long-shutdown-3/ ; https://cerncourier.com/a/the-lhc-completes-its-third-run/). "Protons reach 99.999999%" is still true of the machine, so the video can stay. Suggested description bullet: `• Protons in the Large Hadron Collider reach 99.999999% of light speed (6.8 TeV, 2022–2026 run; it is now paused for an upgrade): one second for them is about two hours for us.`
   - With suggestions 1 and 2 applied the description is 4,873 characters / 4,929 bytes (limit 5,000).
3. **Two British spellings on screen; everything else is US spelling** (CENTER, TRAVELERS, TRAVELED, millimeter, behavior).
   - Caption 1:51.7 to 2:01.5 (`build/scenes_b.py` line 31): `colour change exaggerated` → `color change exaggerated`.
   - Caption 3:28.3 to 3:35.8 (`build/scenes_b.py` line 274): `only publicised it afterward` → `only publicized it afterward`.
4. **Double marking at 0:39 to 0:41.** The big text reads `−59 BILLIONTHS OF A SECOND BEHIND`: the minus sign and "BEHIND" say the same thing twice. Cleaner: `59 BILLIONTHS OF A SECOND BEHIND` (the small line already gives "measured: −59 ± 10 flying east · +273 ± 7 flying west").
5. **Ship illustration, 1:34 to 1:46.** The engine flame points back toward the Milky Way for the whole trip, although the caption says "accelerating for the first half, braking for the second". The route is labelled "not to scale" and the ship is an illustration, so this is cosmetic.
6. **Process.** The maker's QC did not catch the overprint. A check for two always-visible `text()` calls landing on the same box would have.

## What I checked, and how

- Format with ffprobe; loudness with ffmpeg ebur128.
- 572 frames extracted (one every 0.5 s). The whole video viewed as contact sheets at 2 s spacing, twice, plus the frames at each chapter stamp, around every key number and across the cross-fades. Every caption strip and dense panel also read at full resolution.
- Every spoken and on-screen number and claim, by my own web searches and page reads (two sources where they exist) and my own Python for all math.
- To-scale claims, by measuring pixels in the frames (circle fits, a log fit to the ladder, tracing the curve).
- Sound, by spectrograms and band-energy analysis of the audio track, then the mix code.
- Narration, without being able to listen: I re-synthesised all 33 lines with the same Kokoro voice from the phoneme strings in `script_for_check.md` and located each one inside the mp4's audio.

**Limits.** I could not listen to the audio or run speech recognition (no recogniser is installed here, and installing one was not permitted). So "pronunciation" means: the phonemes are right, and the audio is provably the voice's rendering of exactly those phonemes. I cannot judge tone, pacing feel or small synthesis glitches by ear.

## Format, sound and narration

| Check | Result |
|---|---|
| Video | h264 High, 1920x1080, yuv420p, 30 fps, 285.97 s = 4:46.0 (rule: 3 to 6 min). OK |
| Audio | AAC-LC 48 kHz mono, -16.6 LUFS, true peak -1.0 dBFS. OK |
| Thumbnail | 1280x720 JPEG, 163 KB. Text: "IS IT ACTUALLY POSSIBLE? / TIME TRAVEL / FUTURE ✓ / PAST ?" plus "wormhole: illustration (hypothetical)". Honest, no typo. OK |
| First and last words | First audible speech at 0.09 s; last word ends 284.7 s; video ends 285.97 s. Nothing cut off. OK |
| Whoosh / riser / transition sounds | None found. No high-frequency burst lasts 0.30 s or more anywhere (longest 0.24 to 0.26 s, all sibilants); all 70 pauses are high-frequency-silent with an even bed level; spectrograms show no sweeps. `build/audio.py` contains only narration, a synthesised drone bed and one boom. OK |
| Impact sounds | Exactly one sustained low impact, 105.02 to 105.83 s, on "2.5 million years" (1:45). OK |
| Narration = script | 33 of 33 lines found in the mp4 at the script's start times. Correlation of my re-synthesised clip with the mp4 audio: 0.988 to 0.998 for 32 lines, 0.862 for the reveal line (the impact sits on top of it); 0.15 at most at wrong positions. Each clip matched over its full length, so no line is truncated. OK |
| Words = phonemes | Phonemising each "Says" line with the voice model's own tokenizer reproduces the listed phoneme string exactly, 33 of 33. OK |
| Pronunciation (from phonemes) | Gödel ɡˈɜːdəl, Kononenko kˌɑːnənˈɛŋkoʊ, Oleg ˈoʊləɡ, Andromeda ændɹˈɑːmɪdə, Hadron hˈædɹən, Thorne θˈɔːɹn, Hawking hˈɔːkɪŋ, chronology kɹənˈɑːlədʒi, "one g" wˈʌn dʒˈiː, GPS dʒˌiːpˌiːˈɛs, record (noun) ɹˈɛkɚd, minutes mˈɪnɪts, mouths mˈaʊðz, "99.999999" spoken with six nines after the point. No heteronym errors. OK |
| Voice | am_puck, speed 1.02 (rule: 1.05 or less). OK |

## Chapters

All nine stamps are the whole second at or just before the first word of the chapter. YouTube rules are met (first at 0:00, ascending, each at least 10 s; shortest is 12 s). The progress-bar ticks in the video sit at the same times.

| Stamp | Chapter | First audible word | Note |
|---|---|---|---|
| 0:00 | Is time travel possible? | 0.09 s | title on screen from frame 0 |
| 0:14 | Why your head ages faster than your feet | 14.86 s | stamp catches the last 0.15 s of the previous word |
| 0:53 | How far into the future can you go? | 53.88 s | same, 0.15 s |
| 2:05 | Can you go back? | 125.30 s | in the pause |
| 2:17 | The wormhole time machine | 137.09 s | in the pause; cross-fade on screen |
| 2:48 | The catch that changes everything | 168.67 s | catches the last 0.15 s of the previous word |
| 3:01 | Cylinders, cosmic strings and warp drives | 182.01 s | loosest: catches the last 0.4 s of the previous sentence; 3:02 would clip the first word, so 3:01 is right |
| 3:18 | Hawking's party and the paradoxes | 198.48 s | in the pause |
| 4:15 | The verdict | 255.64 s | in the pause |

HUD pills: FUTURE turns to "✓ PROVEN" at about 2:03, PAST turns to "NOBODY KNOWS" at about 4:29, as the script says. The end-card clock reads 4:42 at 4:42 and 4:44 at 4:44.

## To-scale claims (measured in the frames)

| Claim | Measured | Expected | Result |
|---|---|---|---|
| GPS diagram: GPS orbit / Earth | ring radius 353.5 px; Earth disc 85 to 86.5 px → 4.09 to 4.16 | 4.17 (26,560 km / 6,371 km) | to scale within about 2% |
| GPS diagram: ISS orbit / Earth | ring radius 90.0 px → 1.04 to 1.06 | 1.064 (408 km altitude) | to scale within 1 to 2 px |
| Time-jump ladder | straight-line fit of tick position against log10(seconds): 31.16 px per factor of ten, residuals 0.34 px or less. Rung dots sit at 61 ns, 0.0046 s, 0.0271 s, 2.006 h, 2.37 million years | 59 ns, 0.0045 s, 0.027 s, 2 h, 2.5 million years | each within about 1 px. True log scale |
| Time-stretch curve | traced 1.249, 1.402, 1.683, 3.25 at 60%, 70%, 80%, 95%; marker dots 1.16, 2.30, 7.09 | 1.250, 1.400, 1.667, 3.203; 1.155, 2.294, 7.089 | matches the formula |
| Wormhole recipe direction | step in at mouth B (traveled, clock 1 year), walk out at mouth A (stayed home, 10 years) → "9 years in the past" | this is the correct direction; numbers are labelled as examples | OK |

Everything else is labelled on screen as an illustration or "not to scale", and the description's "TO SCALE / ILLUSTRATION" paragraph matches what is on screen.

## Claims and numbers

| # | Video / copy says | What I found | Sources |
|---|---|---|---|
| 1 | NIST, 2010: a clock raised 33 cm ticked measurably faster; about 90 billionths of a second per 79 years per foot | NIST: "33 centimeters, or about 1 foot"; "approximately 90 billionths of a second over a 79-year lifetime". Python: g·h/c² over 79 years = 89.8 ns for 33 cm | https://www.nist.gov/news-events/news/2010/09/nist-pair-aluminum-atomic-clocks-reveal-einsteins-relativity-personal |
| 2 | Best clocks resolve the effect across 1 millimeter (JILA / NIST, 2022, Nature, strontium) | Bothwell et al., "Resolving the gravitational redshift across a millimetre-scale atomic sample", Nature 602, Feb 2022. Python: 1.09 × 10⁻¹⁹ per mm | https://www.nist.gov/node/1717226 · https://www.colorado.edu/jila/2022/02/16/jila-atomic-clocks-measure-einsteins-general-relativity-millimeter-scale |
| 3 | 1971, Hafele & Keating: clocks flown east came home 59 billionths of a second behind; measured −59 ± 10 east, +273 ± 7 west; four cesium clocks on scheduled passenger flights, compared with U.S. Naval Observatory clocks; Science, 1972 | Exactly so: −59 ± 10 ns (predicted −40 ± 23), +273 ± 7 ns (predicted +275 ± 21) | https://en.wikipedia.org/wiki/Hafele%E2%80%93Keating_experiment · https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html |
| 4 | GPS clocks run 38 millionths of a second fast per day (−7 speed, +45 gravity); uncorrected, distance measurements drift about 11 km a day; satellites are built to cancel it | Python: −7.21 + 45.72 = +38.5 µs/day; 38 µs × c = 11.39 km. Pogge: −7, +45, +38, "about 10 kilometers each day". GPS World: 38 µs/day, ranges off by 11 km, clocks set to 10.22999999543 MHz before launch | https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps · https://www.gpsworld.com/inside-the-box-gps-and-relativity/ |
| 5 | Space station: about 5 miles every second | NASA: "traveling at a speed of five miles per second". Python: 4.76 mi/s at 408 km | https://www.nasa.gov/international-space-station/space-station-facts-and-figures/ |
| 6 | Six months on the station: about 0.005 s (caption: our estimate 0.0045 s, speed effect minus weaker-gravity effect) | Python: net rate −2.85 × 10⁻¹⁰ → 4.47 to 4.52 ms per six months for 400 to 420 km (5.16 ms from speed alone) | own calculation from NASA speed and altitude |
| 7 | Oleg Kononenko: 1,111 days in orbit, the record; about 0.03 s (caption: 0.027 s) | NASA: "an all-time record 1,111 days in orbit" (exact total 1,110 d 14 h 57 min). No flight since; next planned 2027, so still the record. Python: 27.2 to 27.5 ms | https://www.nasa.gov/blogs/spacestation/2024/09/23/soyuz-lands-returning-dyson-two-crewmates-back-to-earth · https://en.wikipedia.org/wiki/Oleg_Kononenko |
| 8 | Chart labels 50%: 1.15×, 90%: 2.3×, 99%: 7.1× | 1.1547, 2.2942, 7.0888 | Python |
| 9 | LHC protons reach 99.999999% of light speed; at 6.8 TeV time is stretched about 7,250 times; 1 second ≈ 2 hours | CERN: nominal proton energy 6.8 TeV, collisions 13.6 TeV. Python: stretch factor 7,247, speed 99.9999990% of c, 1 s → 2.013 h | https://home.cern/resources/faqs/facts-and-figures-about-lhc · https://atlas.cern/Updates/Press-Statement/Run3-first-collisions |
| 10 | A ship holding 1 g reaches Andromeda (2.5 million light-years) in under 30 years of ship time (≈ 29), accelerating half way and braking half way; 2.5 million years pass on Earth; no known engine could do this | Physics FAQ formula T = (2c/a)·acosh(a·d/2c² + 1) and its table (2,000,000 light-years → 28 years). Python: 28.60 years for 2.5 million light-years; Earth time 2.5 million years + 1.94 years. NASA: Andromeda "2.5 million light-years" | https://math.ucr.edu/home/baez/physics/Relativity/SR/Rocket/rocket.html · https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-31/ |
| 11 | 2018: light of star S2 stretched as it passed the Milky Way's central black hole, as Einstein predicted (ESO / GRAVITY) | ESO, 26 Jul 2018: measurements "clearly reveal an effect called gravitational redshift", "in excellent agreement with the predictions of general relativity" | https://www.eso.org/public/news/eso1825/ · https://www.mpe.mpg.de/6930756/news20180726 |
| 12 | 1949: Gödel found solutions with paths that loop into their own past; it describes a rotating universe, which ours is not | Gödel, Rev. Mod. Phys. 21, 447 (1949). SEP: closed timelike curves "produced by rotating matter (as in Gödel 1949's spacetime)". Our universe shows no such rotation: CMB limits put vorticity at (σ_V/H)₀ < 4.7 × 10⁻¹¹ and disfavour anisotropic expansion at 121,000:1 (Saadeh et al., Phys. Rev. Lett. 117, 131302) | https://plato.stanford.edu/entries/time-travel-phys/ · https://en.wikipedia.org/wiki/Time_travel · https://arxiv.org/abs/1605.07178 |
| 13 | 1988: Kip Thorne and colleagues showed how a wormhole could become a time machine (Morris, Thorne & Yurtsever, PRL) | Phys. Rev. Lett. 61, 1446 (1988) | https://link.aps.org/doi/10.1103/PhysRevLett.61.1446 |
| 14 | Catch 1: holding a wormhole open needs negative energy; quantum physics allows it but seems to strictly limit it. Quote: "the same laws of physics that allow the existence of this negative energy also appear to limit its behavior" | Quote is verbatim (Ford & Roman) | https://www.scientificamerican.com/article/negative-energy-wormholes-and-warp/ |
| 15 | Catch 2: a wormhole time machine cannot take you back to before it was first built; "maybe that's why we've never met a tourist from the future" | Davies: "The one restriction is that the astronaut could not return to a time before the wormhole was first built." Sagan: "maybe backward time travel is possible, but only up to the moment that time travel is invented". The script's "maybe" is the right strength | https://www.scientificamerican.com/article/how-to-build-a-time-machine-2006-02/ · https://www.pbs.org/wgbh/nova/time/sagan.html |
| 16 | Spinning cylinder must be infinitely long (Tipler, 1974) | Tipler, "Rotating cylinders and the possibility of global causality violation", Phys. Rev. D 9, 2203 (1974); his solution is for an infinite cylinder; Hawking argued a finite one needs negative energy | https://en.wikipedia.org/wiki/Tipler_cylinder |
| 17 | Cosmic strings (Gott, 1991, "two strings passing each other"); never detected | Gott, "Closed timelike curves produced by pairs of moving cosmic strings: Exact solutions", Phys. Rev. Lett. 66, 1126 (1991). No detection to date: the LIGO-Virgo-KAGRA search "does not yield a detection" (Phys. Rev. Lett. 126, 241102); a 2026 CMB analysis: "No statistically significant evidence for defects is found" | https://scilit.com/publications/08b87bb9ccaaefac2e53ee6513be68e7 · https://arxiv.org/abs/2101.12248 · https://arxiv.org/abs/2602.20050 |
| 18 | Faster-than-light warp drive needs negative energy (Alcubierre, 1994); a 2024 design avoids it but only by staying slower than light (Fuchs et al.) | Alcubierre, Class. Quantum Grav. 11, L73 (1994). Fuchs, Helmerich, Bobrick, Sellers, Melcher & Martire, "Constant Velocity Physical Warp Drive Solution", Class. Quantum Grav. 41, 095013 (2024): "a constant-velocity subluminal warp drive that satisfies all of the energy conditions" | https://ui.adsabs.harvard.edu/abs/1994CQGra..11L..73A/abstract · https://arxiv.org/abs/2405.02709 |
| 19 | Hawking, 1992: chronology protection, a conjecture, not proven. Quote: "It seems the back reaction would prevent closed timelike curves from appearing" | Phys. Rev. D 46, 603 (1992); quote is verbatim from the abstract | https://ui.adsabs.harvard.edu/abs/1992PhRvD..46..603H/abstract |
| 20 | 28 June 2009, Cambridge: Hawking's party for time travelers; invitations sent afterward; nobody came | 28 June 2009, Gonville and Caius College, Cambridge; invitations went out only after the party; no one came. The card on screen is labelled "wording paraphrased" | https://en.wikipedia.org/wiki/Hawking%27s_time_traveller_party · https://atlasobscura.com/articles/stephen-hawking-time-travelers-party · https://www.discovermagazine.com/the-sciences/stephen-hawkings-time-travel-party-did-it-happen-how-would-we-know |
| 21 | 1991, Echeverria, Klinkhammer & Thorne: billiard ball sent back to hit itself; consistent "glancing blow" outcomes for a large class of shots, not a proof for every case | Phys. Rev. D 44, 1077 (1991). SEP: they "found a large class of initial trajectories that have consistent 'glancing blow' continuations, and found none that do not (but their search was not completely general)" | https://plato.stanford.edu/entries/time-travel-phys/ · https://en.wikipedia.org/wiki/Novikov_self-consistency_principle |
| 22 | A recent study: on a closed time loop everything resets, including memories (L. Gavassino, "Life on a closed timelike curve", Class. Quantum Grav. 42, 015002) | Exists: arXiv:2405.18640, journal reference Class. Quantum Grav. 42, 015002, DOI 10.1088/1361-6382/ad98df. Abstract: "the memories of an observer inside the spaceship are necessarily erased by the end of the journey". The caption's "theory, for a ship on a closed loop" is the right scope | https://www.arxiv.org/abs/2405.18640 |
| 23 | October 2026: a new paper, not yet peer reviewed, claims to prove that whole families of solutions can never contain a time loop; not proven for our universe (H. Zhang, arXiv:2610.33706; Kundt and Robinson–Trautman spacetimes, under stated conditions) | Exists: Hongsheng Zhang, "A no-go theorem for closed timelike curves in globally null-foliated spacetimes", arXiv:2610.33706, submitted 27 Oct 2026, v2 18 Nov 2026, no journal reference listed. It rules out closed timelike curves in Kundt and Robinson–Trautman spacetimes only where the null coordinate is globally single valued; the abstract itself notes that the Misner, Ori and Ahmed constructions, which use a periodic identification, do contain them. It makes no claim about the real universe (Zhang, quoted by ScienceAlert: "What it does not do is tell us whether nature permits any of this. That remains open."). ScienceAlert, 3 Nov 2026: "The research has not yet been peer-reviewed". So "claimed to prove", "PREPRINT · NOT YET PEER REVIEWED", "(under stated conditions)" and "nobody has proven that for our universe" are accurate and not overstated | https://arxiv.org/abs/2610.33706 · https://sciencealert.com/just-3-lines-of-math-rule-out-time-travel-in-many-possible-universes-physicist-says · https://thedebrief.org/time-travel-into-the-past-may-be-impossible-and-this-simple-mathematical-discovery-reveals-why/ |
| 24 | A final answer will take a theory of quantum gravity, and we don't have one | Thorne: "The fates of all time machines are held tightly in the grip of the laws of quantum gravity." SEP says the same | https://plus.maths.org/latestnews/sep-dec09/timetravel/2pdf/index.html/op.pdf · https://plato.stanford.edu/archives/sum2019/entries/time-machine/ |
| 25 | Verdict: future yes, proven and measured; past: no known law forbids it, every design looked at needs something never found, nobody knows | Consistent with all of the above. Scoped honestly | as above |

## Hook, title and currency

- Hook ("Into the future... yes. It's already been done") and title ("The Future: PROVEN. The Past: There's a Catch") are honest. The catch is real and paid off at 2:48; the video ends on "nobody knows". Not clickbait.
- 2026 currency: the October 2026 preprint is included and labelled correctly; the Kononenko record still stands; cosmic strings are still undetected; the LHC note is suggestion 2 above. "In October" (spoken) is clear in December 2026 and the screen says "OCTOBER 2026".
- Uncertainty is stated where it exists: "A CONJECTURE · NOT PROVEN", "not a proof for every case", "PREPRINT · NOT YET PEER REVIEWED", "NOBODY KNOWS".

## Copy (`copy.md`)

| Item | Result |
|---|---|
| Title | 72 characters, no "<" or ">". OK |
| Description | 4,810 characters / 4,864 bytes (limit 5,000; 136 bytes spare). Chapters present. Ends with the comment question, then the hashtags. Every fact in it matches the table above. OK |
| Hashtags | 10 (rule: 8 to 10). OK |
| Tags | 15 tags, 311 characters. OK |
| TikTok caption | 580 characters; 8 topic hashtags + #sciencetok #learnontiktok #explorerman; no #shorts. OK |
| Instagram caption | 569 characters; 8 topic hashtags + #science #space #explorerman (11 total); no #shorts. OK |
| Pinned comment | one line, one-word question. OK |
| Sources line | every item exists and is used as described. OK |

## Notes for step C

- After the fix, the audio track and the duration should be unchanged; if they are, chapters, voice check and everything in this report except the 1:17 to 1:23 beat still hold.
- The description has only 136 bytes of headroom. Count bytes after any edit.
- `script_for_check.md` does not list two on-screen strings that are in the video and are accurate: the kicker "SPECIAL + GENERAL RELATIVITY" (0:17 to 0:19) and the caption "illustration: gravity drawn as a dent in a grid · tick rates hugely exaggerated". No action needed.
