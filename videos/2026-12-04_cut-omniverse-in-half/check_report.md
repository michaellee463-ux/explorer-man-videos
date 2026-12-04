# Independent check — Cutting the OMNIVERSE in Half Until the Planck Length (Dec 4, 2026)

Checker: a separate agent that did not see the build. It was given stills from the video, every word on screen, the thumbnail, the copy and the render code; it re-derived every number with its own Python, measured the to-scale pictures in pixels, and re-fetched the theory sources (Page, Tegmark, the Guth quotation, CERN). About 10 minutes per round. The builder's facts.md and compute.py were off limits to it.

## Round 1 (on the first full render): PASS WITH FIXES
No wrong number in any caption or read-out. Thirteen things to fix; all fixed, then the whole video was rendered again.

1. **Laniakea (cut 7) was drawn about 12% too long and ran off the right edge of the piece.** The picture's outline filled 0.90 of its image, not the 0.80 the compositor assumed. Fix: picture re-rendered with the outline centred and exactly 0.80 of the image, flow lines kept inside it. Now 520 million light-years = 515 px of the 720-px piece, wholly inside (measured 514 to 1033 px; the piece runs 330 to 1050).
2. **The gold "EVERYTHING WE CAN SEE" ring swelled to about twice the dot during each zoom** in the last theory cuts (the zoom was counted twice). Fix: ring = the dot plus a 12-px gap at all times.
3. **YOU ARE HERE at cut 0 sits 4.4% left of the true centre** (on purpose, so that no cut passes exactly through us). Fix: said in the description.
4. **"Each stop is the cut at which the object fits" was not true for cut 156** (10^-20 m is 104% of that piece). Fix: description reworded.
5. **Guth:** the 77-cut stretch starts at 2^77 = 1.5 × 10^23 times, not 10^23, and the source is a worked example. Fix: on screen "One inflation estimate" and "Alan Guth's worked example … larger"; the description explains 2^77.
6. **Illustration list incomplete** (Sun, red blood cell, DNA, Andromeda = the Milky Way drawing, symbolic quarks, decorative specks). Fix: description completed; the specks are dimmed at cut 33, where the caption says "almost nothing in between".
7. **"Cut in half":** each cut halves the width, then the kept half is re-framed as a square. Fix: said in the description.
8. **Faint square box around the Sun at cut 58** (the picture's glow did not reach zero at its border). Fix: glow fades to zero in a circle (Sun and atom pictures).
9. **"The smallest length in physics" was unhedged** (first frame, the 1:44 caption, social captions). Fix: "the smallest length physics can describe".
10. **Tegmark's second assumption was missing.** Fix: on screen "(If space is infinite and evenly filled with matter.)", and in the description.
11. **Page "disputed"** had no specific dispute behind it. Fix: "one speculative model".
12. **Cut 156:** "probed" → "directly probed".
13. **Copy:** American spelling throughout; sources added for 93 billion light-years, Everest and DNA; the answer (205) is no longer given away in the first paragraph, the chapter names or the social captions (last chapter is "The answer", the stops sit under "SPOILERS"); the small grey notes inside the pictures are larger.

Checked and correct in round 1: log2(93 bn ly ÷ Planck length) = 205.08; all 19 widths shown (cut 1 = 46.5 bn ly … cut 205 = 1.71 × 10^-35 m); 77 theory cuts (log2 10^23 = 76.4) from 1.41 × 10^34 ly; 744 bn ly at 74/77; "not even halfway" (88/205 = 43%); 49 more cuts after 156; proton about 60,000× smaller than the atom (58,800 to 62,900); 13.787 bn yr = 4.35 × 10^17 s; Neptune's orbit ÷ 2^77 = 60 pm, smaller than a hydrogen atom (106 pm); a googol halvings do not change the written tower 10^10^10^122; cuts to the Tegmark stop = 3.32 × 10^(10^122), a count with 10^122 digits; cuts from there to the Guth start = 3.32 × 10^115. Sources confirmed: Page (arXiv hep-th/0610199: "larger than 10^10^10^122 Mpc"), Tegmark (arXiv astro-ph/0302131: 10^(10^115) m to an identical Hubble volume), Guth ("at least 10^23 times larger than the observed universe", via a quotation of pp. 185–186), CERN (10^-20 m, CMS, April 2026). To-scale pictures measured within about 3% of the expected pixels at cuts 0, 14, 19, 33, 46, 58, 60, 65, 88, 106, 112, 118, 121; hydrogen dots sampled from the true 1s distribution; 14 chapters, all 10 s or longer.

Not re-fetched by the checker (compared with standard values only): the everyday measured sizes (Sun, Earth, Moon, Neptune, Proxima, Andromeda, Milky Way, Laniakea, Everest, red blood cell, flu virus, DNA, Bohr radius, proton, Planck length). Their sources are in facts.md.

## Round 2 (on the finished file): PASS WITH FIXES (copy only; the video needed no re-render)
The checker pulled 94 frames from the finished file itself, looked at all 63 stills, and confirmed every round-1 fix by measurement:
- Laniakea's outline runs from 514 to 1033 px (about 516 px line to line; 515 expected), complete, 17 px clear of the piece's right edge.
- The ring is the dot plus 24 to 27 px in every sampled frame, mid-zoom frames included (round 1: 197 px ring round an 88 px dot).
- The marker at cut 0 is 31.5 px = 4.4% left of centre, as the description now says. No box round the Sun (levels inside and outside the old box agree within 0.5 of 255).
- All eight reworded texts are on screen as written and fairly hedged. Grey notes 22 px. Specks at cut 33 dimmed.
- Copy: description under 5,000 bytes, exactly 10 hashtags ending #explorerman, 14 chapters (shortest 12 s) each matching its on-screen pill, spoiler list matches the stops, and no "205" before the SPOILERS line or in the social captions. "Toward one edge of Laniakea" re-checked online (University of Hawaiʻi, 2014: "resides in the outskirts").
- Every read-out number in the 63 stills recomputed and correct. Sound starts on the contact frame at 12 sampled cuts.

Two new items, both fixed after round 2:
- **N1 (copy):** "from the Sun down, objects are centered" is not what the video shows; they sit on the point the cuts close in on, left of centre. Now: "objects sit where the cuts close in, only to compare sizes."
- **N2 (video, rated optional):** the caption "49 more cuts… into the unknown." came up 6 frames after cut 157 and stayed while the counter ran to 200, so it was right only at cut 156. Now: "The last 49 cuts… into the unknown." (true for the whole run, cuts 157 to 205). The second half of the picture was rendered again and the join re-verified by the builder: frame count, even timestamps, and the full sync check below. The new caption was read off a frame pulled from the finished file.
- Also after round 2: the checker measured a true peak of +0.1 dBFS on the AAC soundtrack, so the mix's ceiling was lowered from −1.3 to −2.4 dBFS.

Seen and left as they are: at cut 46 Saturn's orbit line passes behind the JUPITER label (readable); the YOU ARE HERE label crosses Laniakea's outline (readable); the Guth caption says "wider" where the panel says "larger".

Not checked in round 2: every frame (94 pulled frames and 63 stills out of 8,725); sources were not fetched again; the sound was measured, not listened to; the thumbnail (unchanged since round 1).

## Sword, sound and file (measured on the finished file with build/sync_check.py)
- Picture: the cut line first appears on the contact frame for 426 of 428 cuts by the automatic test. The other two were looked at frame by frame and are also on the contact frame: frame 36 is the opening shot, where the blade starts frozen half-way through on purpose, and at frame 4149 bright Milky Way stars sit under the test strip.
- Sound: hit onset minus contact time over all 428 cuts: median −0.44 ms, worst −2.69 ms and +0.75 ms (one frame is 33.3 ms).
- Sound design: effects only, no narration (Michael's brief): a blade ring and thump on slow cuts, ticks when the cuts race, a soft thud as the half drops, a boom and bell at each stop, a 1.3-second fade to silence before the answer (the last half-second is below −50 dBFS) and one big hit on the reveal. No whoosh, swoosh or riser effects (standing rule). Measured on the finished file: −16.3 LUFS integrated, true peak −0.8 dBFS, no clipping.
- File: 1920 × 1080, 30 fps, 4:50.8 (8,725 frames), H.264 + AAC, 87.9 MB, colours encoded and tagged BT.709; timestamps evenly spaced across the three joined picture segments.
