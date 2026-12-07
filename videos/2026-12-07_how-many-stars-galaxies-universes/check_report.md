# Independent fact-check (step B) — Explorer Man Short, 2026-12-07

"How Many Stars, Galaxies… and UNIVERSES Are There?"

Checked by an independent subagent (Claude Fable 5.2, max effort) on 2026-12-07. I formed my verdict from the mp4, thumbnail, script_for_check.md, phonemes.txt, narration.txt and copy.md, with my own web searches and Python. I read facts.md and qc_report.md only afterwards, to compare (section 11). I changed nothing in the repo except this file, and posted nothing.

## VERDICT: FIX NEEDED — copy only (1 required fix, one word)

The video, its audio and the thumbnail pass as they are. No re-render is needed. One sentence in the YouTube description is not strictly true and must be changed before posting.

### Required fix

1. **copy.md, "YouTube description", first sentence (line 7).**
   - Wrong: "Every dot in a Hubble deep field is an entire galaxy."
   - Why: in the real Hubble deep fields a few of the dots are stars in our own galaxy. NASA and ESA say of the Hubble Ultra Deep Field: "the region is so empty that only a handful of stars within the Milky Way galaxy can be seen in the image."
   - Correct text: "Almost every dot in a Hubble deep field is an entire galaxy."
   - Sources: https://svs.gsfc.nasa.gov/30946 and https://esahubble.org/images/heic0406a/
   - The rest of line 7 ("So how many stars, galaxies… and universes are there?") stays.
   - Video: no change. At 0.00–2.09 s the spoken line is "Every dot **here** is an entire galaxy" and the headline is "EVERY DOT = A GALAXY", over the video's own drawing, which is labelled "illustration of Hubble's Ultra Deep Field · 10,000 galaxies drawn" and contains only galaxies (section 6). That is true of what is on screen.
   - The sentence is not in the title, TikTok caption, Instagram caption or pinned comment, so nothing else changes.

With this edit made exactly as written, my verdict is PASS. Nothing else needs a second look.

### Optional, not blocking

- a) Description, Gaia sentence: many headlines say "2.8 billion". That is the full release (stars and other objects, in our galaxy and beyond); the main catalogue is about 2 billion, and ESA's own title is "two-billion-star map". The copy is right. To head off comments you could add: "(The full release lists 2.8 billion stars and other objects; the main catalogue is about 2 billion.)" Source: https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond
- b) Description: "Illustrations made in Blender, not photos" is loosely worded. The 3D scenes and the galaxy sprites are Blender renders; the deep-field layout, the night-sky stars, the gold "mapped" dots, the grid, bars and digits are drawn in code. "Illustrations, not photos (3D scenes rendered in Blender)" would be exact. The honesty point ("not photos") is correct either way.
- c) TikTok and Instagram captions: the hook block is four short sentences; the run's format asks for a 1–2 sentence hook. Format only; every claim in it is correct.
- d) Cosmetic, 22.66–24.7 s: the comma in "DEC 2, 2026" is partly covered by the outline of the big line below it and reads like "DEC 2. 2026". It is clean at 19.4–22.6 s. No factual effect.
- e) 45.5–47.1 s caption "about 2 million times the age of the universe": the exact figure is 2.3 million. "About 2 million" is an acceptable rounding.

## 1. Files checked

| File | sha256 |
|---|---|
| how-many-stars-galaxies-universes.mp4 | edc57a660a788766fb5ee25f18e4c71f17cee6db2c751ba172265bde05fc5ef3 |
| thumbnail.jpg | bd35e2db366b1b5b47a4fb10452d1f25e998226b0047c8f51552c14bd303f0f2 |
| copy.md | 38e3a5a9c4db3d179b545a9554f14477e73b91f373fc5a2da35e020cee798fc5 |

This check applies to these exact files. If the mp4 or thumbnail is rebuilt, it no longer applies.

## 2. Format and length

| Check | Result |
|---|---|
| Duration (ffprobe) | 67.966667 s video, 67.966 s audio. Inside 61.0–75.0 s. Pass |
| Picture | 1080x1920, h264, yuv420p, 30 fps, 2039 frames. Pass |
| Audio | AAC, 48 kHz, mono |
| Thumbnail | 1080x1920 JPEG. Pass |
| Black or frozen frames | No black frames and no frozen video (ffmpeg blackdetect; freezedetect at −70 dB). A looser detector (−50 dB) flags five holds of 1.1–2.2 s on a nearly still picture (7.0–9.2 s night sky, 20.3–21.8 s, 25.1–26.3 s grid, 31.0–32.5 s Moon, 48.7–49.7 s). These are intended holds, not a glitch |
| Loop | Last frame matches frame 0 (correlation 0.992) |
| Frame 0 and 1.0 s | "EVERY DOT = A GALAXY" is big on screen from frame 0, with the four-row "?" strip |

## 3. Narration: words, pronunciation, ending

- I transcribed the mp4 audio with an independent speech recogniser (Whisper small.en through sherpa-onnx). All 22 lines came back as scripted. Examples: "Europe's Gaia mission just released its biggest star map yet, about 2 billion stars. That's roughly 1%." / "altogether up to a septillion stars, one with 24 zeros." / "So the honest count of universes is one that we know of."
- One transcript quirk: the recogniser wrote "says $2 trillion". That is its number formatting, not a spoken word. The phonemes sent to the voice are "tˈuː tɹˈɪliən" (two trillion).
- Phoneme strings: all 22 lines read correctly. Checked in particular Gaia (ɡˈaɪə), septillion (sɛptˈɪliən), multiverse (mˈʌltɪvˌɜːs), Hubble (hˈʌbəl), physicists (fˈɪzɪsˌɪsts), astronomers, universes, twenty sixteen.
- 203 spoken words in 22 lines.
- Start: first speech at 0.05 s.
- End: the last word ("word") ends at about 67.45 s. The audio ends at 67.97 s, so about 0.5 s of music bed follows it. The narration is not cut off.

## 4. Sound: no whoosh or transition effects

I cannot listen, so this rests on measurements.

- Between narration lines there is only the low, tonal music bed (energy below 1 kHz). In every gap the 4–12 kHz band stays at −61.6 dB or lower (most gaps −81 to −89 dB), against −25 to −50 dB during speech. A whoosh, swish or riser is broadband noise or a sweep and would show there. None does. The three highest gap readings (−61.6, −69.1 and −73.5 dB, at 59.4, 49.8 and 2.5 s) are the "s" that starts the next line ("So", "Some", "So").
- No noise-like event of 200 ms or longer outside speech. No rising or falling sweeps in zoomed spectrograms.
- Exactly one low impact, at 44.0–45.0 s (46 and 92 Hz), on the "UP TO 1 SEPTILLION" reveal. That is allowed.
- A short low thump at 30.60 s is the "p" of "patch" in the voice clip itself (it is in build/aud_10.wav before mixing). It is not an added effect.
- The mp4 audio is identical to build/mix.wav (correlation 1.0, lag 0). build/audio.py makes narration + a sine drone bed + that one impact and has no whoosh code. build/mix_info.json records "whoosh_or_transition_effects": 0.

## 5. Claims, spoken and on screen

All timings are from the video. "OK" means the claim matches the source I opened.

| Time (s) | Claim (spoken / on screen) | Result | Source |
|---|---|---|---|
| 0.0–2.1 | "Every dot here is an entire galaxy" / EVERY DOT = A GALAXY / "illustration of Hubble's Ultra Deep Field · 10,000 galaxies drawn" | OK for the drawing on screen (only galaxies drawn). The real image also has a handful of foreground stars: see the required fix for the description | https://svs.gsfc.nasa.gov/30946 |
| 6.0–9.2 | "your eyes can see a few thousand stars" / "about 9,000 in the whole sky · about half are above you at once" / "4,548 STARS DRAWN" | OK: 9,096 stars to magnitude 6.5, 4,548 above the horizon at once | https://skyandtelescope.org/astronomy-blogs/how-many-stars-night-sky-09172014/ |
| 9.3–12.7 | Milky Way "one hundred to four hundred billion" stars | OK: standard range; estimated from the galaxy's mass | https://asd.gsfc.nasa.gov/blueshift/?p=7791 ; https://science.nasa.gov/universe/stars/ |
| 9.3–12.7 | "YOU ARE HERE · about halfway out" | OK: Sun about 25,000–26,000 light-years from the centre of a disk about 100,000 light-years across | https://imagine.gsfc.nasa.gov/science/objects/milkyway1.html |
| 12.8–16.3 | "over three thousand years" / "100 billion seconds = 3,169 years · 400 billion = 12,675 years" | OK (recomputed, section 7) | own calculation |
| 16.4–19.3 | "Nobody knows exactly, because we're stuck inside it" / "estimated from the galaxy's mass, not counted" | OK | https://asd.gsfc.nasa.gov/blueshift/?p=7791 |
| 19.4–24.7 | "Europe's Gaia mission just released its biggest star map yet: about two billion stars" / "GAIA'S NEW MAP · DEC 2, 2026" / "Data Release 4 · 66 months of data" / counter to 2,000,000,000 | OK: released 2 Dec 2026; ESA title "Gaia unveils two-billion-star map of our galaxy and beyond"; "nearly two billion stars in our galaxy"; "Gathered over 66 months"; "the most extensive survey of our galaxy and its surroundings"; main table gaia_source has 2,000,033,276 rows | https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond ; https://www.cosmos.esa.int/web/gaia/dr4 ; https://cnes.fr/en/node/2995 |
| 24.7–26.1 | "That's roughly one percent" / "2 billion of 100–400 billion = 0.5 to 2% · ESA: about 1%" / 1 IN EVERY 100 STARS | OK: ESA: "Two billion stars amounts to about 1 percent of the stars populating the Milky Way"; DLR: about one percent of our galaxy | https://www.esa.int/Science_Exploration/Space_Science/Gaia/Gaia_factsheet ; https://www.dlr.de/de/aktuelles/nachrichten/2026/weltraumteleskop-gaia-ermoeglicht-bislang-groessten-sternenkatalog |
| 30.4–35.7 | "a patch of sky a tenth the width of the Moon, Hubble found about ten thousand galaxies" / "Hubble Ultra Deep Field, 2004" | OK: "estimated 10,000 galaxies", "just one-tenth the diameter of the full moon"; paper: "an 11 square minute-of-arc region", "at least 10,000 objects" | https://www.nasa.gov/home/hqnews/2004/mar/HQ_04086_Hubble_UDF.html ; https://arxiv.org/abs/astro-ph/0607632 |
| 35.7–38.6 | "Cover the whole sky, and that's up to two hundred billion" / "scaled up, Hubble's counts give 100–200 billion" | OK: my own scale-up gives 135 billion (section 7); NASA and ESA give 100 to 200 billion for the pre-2016 estimate | https://esahubble.org/news/heic1620/ ; https://www.space.com/25303-how-many-galaxies-are-in-the-universe.html |
| 38.7–41.1 | "a twenty sixteen study says two trillion" / "it adds small, faint galaxies no telescope has seen yet" | OK: Conselice et al. 2016, 2.0 (+0.7, −0.6) x 10^12 galaxies; NASA: "at least 10 times more", about 90% too faint and too far to see yet | https://arxiv.org/abs/1607.03909v2 ; https://science.nasa.gov/missions/hubble/hubble-reveals-observable-universe-contains-10-times-more-galaxies-than-previously-thought |
| 41.3–42.7 | "Astronomers still debate it" / STILL DEBATED / 10× APART / "it depends on how small a galaxy you count" | OK and current (section 9) | https://www.skyatnightmagazine.com/space-science/how-many-galaxies-in-universe ; https://noirlab.edu/public/announcements/ann24023 |
| 43.0–47.1 | "Up to a septillion stars. A one, with twenty-four zeros" / "NASA: up to 10²⁴ · ESA: 10²² to 10²⁴" | OK: NASA: "up to one septillion stars – that's a one followed by 24 zeros"; ESA: 10^22 to 10^24 | https://science.nasa.gov/universe/stars/ ; https://www.esa.int/Our_Activities/Space_Science/Herschel/How_many_stars_are_there_in_the_Universe |
| 45.5–47.1 | "counting them at one a second: about 2 million times the age of the universe" | OK as a rounding: exact 2.3 million | own calculation |
| 47.6–49.6 | "that's just the universe we can see" / "light from farther away hasn't reached us yet" / "illustration · not to scale" | OK: standard definition of the observable universe | https://www.space.com/25303-how-many-galaxies-are-in-the-universe.html |
| 49.8–54.2 | "Some theories say ours is one bubble among countless others: a multiverse" / "an idea from some inflation theories · never observed" / "IDEA · NOT OBSERVED · ARTIST'S CONCEPT" | OK: eternal inflation, hypothetical | https://www.britannica.com/science/multiverse ; https://scientificamerican.com/article/heres-why-we-might-live-in-a-multiverse |
| 54.4–59.3 | "zero direct evidence, and physicists argue whether it can even be tested" / "searches for signs of other universes have found nothing so far" / DIRECT EVIDENCE: 0 | OK: "nothing has been directly observed that suggests it actually exists"; "Scientists argue about whether the multiverse is even an empirically testable theory"; bubble-collision searches: "We find no detectable signal" | https://www.nationalgeographic.com/science/article/what-is-the-multiverse ; https://arxiv.org/abs/1305.1964 ; https://ui.adsabs.harvard.edu/abs/2011PhRvL.107g1301F ; https://www.nature.com/news/scientific-method-defend-the-integrity-of-physics-1.16535 ; https://www.livescience.com/multiverse |
| 59.4–62.8 | "the honest count of universes is one... that we know of" | OK: an honest answer to the title question | — |
| whole video | Strip: 100–400 BILLION / 200 BILLION – 2 TRILLION? / UP TO 1 SEPTILLION / 1 …THAT WE KNOW OF | OK: matches the rows above | — |

## 6. "To scale" drawings, measured in the video frames

| Drawing | Time (s) | Measured | Result |
|---|---|---|---|
| Hubble's patch beside the full Moon ("to scale") | 30.4–32.5 | Moon disc 560 px wide; patch square 56 px (outline 54 px inside, 62 px outside). Ratio 0.10. Real value: the field is about 3.3 arcminutes across and the Moon 29.4–33.5 arcminutes, so 0.10–0.11 | Pass |
| "10 PATCHES = 1 MOON WIDTH" ruler | 31.5–32.5 | Ten 56 px squares, 560 px in all, the same width as the Moon disc | Pass |
| 200 billion vs 2 trillion bars ("bars to scale, 1 : 10") | 38.7–42.7 | 80 px and 800 px, same height. Ratio 10.0 | Pass |
| "1 IN EVERY 100 STARS" grid | 24.7–26.3 | 10 x 10 dots, 99 plain and 1 lit | Pass |
| The number written out | 44.0–47.1 | 1,000,000,000, / 000,000,000, / 000,000 = a 1 and 24 zeros; counter ends at "ZEROS: 24" | Pass |
| Deep field, "10,000 galaxies drawn" | 0.0–6.0, 33–38.7, 63.5–end | The build places exactly 10,000 galaxy sprites and no stars; my own count of separate blobs in the picture is 9,100–10,300; enlarged crops show spirals, edge-on discs, ellipticals and irregulars only | Pass |
| Night sky, "4,548 STARS DRAWN" | 6.0–9.3 | I re-ran the placement: 4,548 positions, all above the horizon, and every one is lit in the star layer, with nothing lit anywhere else. About 4,100–4,400 are separately visible because close pairs merge | Pass |
| "COUNTED SO FAR" counter | 12.8–16.3 | Goes up by 1 each real second (1, 2, 3, 4) | Pass |
| Sun marker "about halfway out" | 9.3–12.7 | At 0.50 of the disc radius | Pass |
| Observable-universe ball | 47.6–49.8 | Labelled "illustration · not to scale" | Honest |
| Multiverse bubbles | 49.8–62.8 | Labelled "IDEA · NOT OBSERVED · ARTIST'S CONCEPT" and "never observed" | Honest |
| "PATCHES IN VIEW" tiles | 35.7–38.7 | Counter 1 to 100, labelled "illustration: the same patch, repeated". The real whole sky would need about 13.5 million patches; the video does not claim otherwise | Honest |

Small notes that need no fix: at frame 0 the deep-field picture is zoomed 1.045x, so about 92% of the 10,000 drawn galaxies are inside the frame at that moment (all are in frame at 35.3–35.7 s). The Moon surface and the Milky Way are generic illustrations and are labelled as illustrations.

## 7. Math, recomputed in Python

| Figure in the video or copy | My result |
|---|---|
| 100 billion seconds = 3,169 years | 3,168.8 years |
| 400 billion seconds = 12,675 years | 12,675.2 years |
| 2 billion of 100–400 billion = 0.5 to 2% | 0.50% to 2.00% |
| Patch = one-tenth of the Moon's width | 0.099 to 0.115, depending on the Moon's distance; 0.107 for an average Moon |
| Whole sky from the patch = 100–200 billion | Sky = 148,510,660 square arcminutes = 13.5 million patches of 11 square arcminutes. Times 10,000 = 135 billion. Using the deeper XDF count (5,500 in 4.6 square arcminutes) = 178 billion |
| 2 trillion vs 200 billion = 10x | 10.0 |
| A septillion seconds = about 2 million times the age of the universe | 3.17 x 10^16 years = 2.30 million x 13.8 billion years |
| About 9,000 naked-eye stars, half above you | 9,096 / 2 = 4,548 |
| A 1 with 24 zeros | 10^24, digits counted: 24 zeros |

## 8. Hook, title and thumbnail honesty

- Hook (0–6 s): true of the drawing on screen, labelled as an illustration from frame 0. The question "how many stars, galaxies and universes" is answered in the video.
- Tease (26.3–29.2 s, "the last number in this video? Nobody knows it"): paid off truthfully at 59.4–62.8 s ("one… that we know of").
- Title: a question the video answers. No false promise.
- Thumbnail: "STARS? GALAXIES? AND… HOW MANY UNIVERSES?", "THE LAST NUMBER: NOBODY KNOWS IT", and at the bottom "other universes: artist's concept · none has ever been observed". Honest. No clickbait.

## 9. Up-to-date status (as of 2026-12-07)

- Gaia: Data Release 4 came out on 2 December 2026 (ESA release of that date). About 2 billion Milky Way stars in the main catalogue, 2.8 billion sources in all, 66 months of data. "Just released" and "biggest star map yet" are current and correct.
- Galaxy count: still open. The 2016 figure of 2 trillion includes small, faint galaxies not yet seen. The 2021 New Horizons release carries a correction that its result does "not place a constraint on the total number of galaxies", and the 2024 New Horizons result found the background light consistent with known galaxies. BBC Sky at Night (2 Feb 2026) gives 100–200 billion as a lower limit and says 2 trillion "may be an overestimate". My searches found no newer total. "Astronomers still debate it" is the right framing. Sources: https://science.nasa.gov/missions/hubble/new-horizons-spacecraft-answers-question-how-dark-is-space/ ; https://noirlab.edu/public/announcements/ann24023 ; https://www.skyatnightmagazine.com/space-science/how-many-galaxies-in-universe
- Multiverse: still a hypothesis with no observational evidence. My searches found no 2025–2026 detection claim. The video calls it an idea, says there is zero direct evidence, and says physicists disagree on whether it can be tested. That is honest and current.

## 10. Copy vs video

- Title, TikTok caption, Instagram caption, hashtags, tags, pinned comment: every claim matches the video and the sources above.
- YouTube description: every number matches the video and the sources (about 9,000 stars over the whole sky; 100 to 400 billion; over 3,000 years; Gaia DR4 on December 2, 2026, about 2 billion stars, roughly 1%; one-tenth of the Moon; about 10,000 galaxies; 100 to 200 billion; about 2 trillion (Conselice and colleagues, 2016); up to a septillion, 10²² to 10²⁴; no direct evidence for a multiverse). The "To scale" paragraph matches my measurements in section 6. The one error is the first sentence (required fix 1).
- The sources named in the description exist and say what they are cited for. I opened each of them, including Beckwith et al. 2006, Live Science and Scientific American.
- Format: the description ends with the comment question and 10 hashtags including #shorts. The TikTok and Instagram captions have 10 hashtags each, no #shorts, and are 411 and 401 characters long (limit 2,200).

## 11. Comparison with the maker's files (read only after my verdict)

facts.md, compute_output.txt and qc_report.md agree with my findings on every number, source and measurement. Two things were new from this check: the maker's notes do not mention the foreground stars in the real Hubble image (hence the required fix), and the maker's QC had no speech-recognition pass (I ran one; it matches the script).

## 12. Limits of this check

- I cannot listen to audio. Pronunciation rests on the phoneme strings and an independent speech-recognition transcript. The "no whoosh" finding rests on spectral measurements and the mix script.
- The 10,000 galaxies and 4,548 stars were verified from the build code and the picture layers. They cannot be counted exactly in compressed video frames.
- Some web pages came back as stored copies; the Gaia release facts were confirmed on pages retrieved today and on ESA, CNES and DLR pages dated 2 December 2026.
- Not checked (outside the brief): posting settings, media URLs and the repo's commit state.

---

## Follow-up note from the posting step (step C, 2026-12-07; not written by the checker)

Everything above this line is the independent checker's report, unchanged.

- Required fix 1 applied exactly as written: the YouTube description in copy.md now begins "Almost every dot in a Hubble deep field is an entire galaxy."
- Optional item a) applied to the description, with ESA's own "about": "(The full release lists about 2.8 billion stars and other objects in all; the main catalogue is about 2 billion.)" Checked again on ESA's Gaia DR4 page before adding ("about 2.8 billion sources in total"; gaia_source "a high-quality subset of about 2 billion", 2,000,033,276 rows).
- Optional items b) to e): left as they are.
- The mp4 and thumbnail were not rebuilt (sha256 unchanged: edc57a66…5ef3 and bd35e2db…f0f2). Title, TikTok caption, Instagram caption, hashtags, tags and pinned comment are unchanged.
- copy.md after these two edits: sha256 8cded74f842b3b47876392a6e2145dd5265b041b41976bdfbbf2253ab9c8e496
