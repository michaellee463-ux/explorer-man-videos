# Script notes: Every planet as close as the Moon (Short, 2026-12-04)

Script is in `build/lines.json`: 23 lines, each with `key`, `say`, `pause`, `screen`, `sub`, `visual`. A `\n` inside `screen` is a line break and the last line is the biggest text. The hook is the only screen with three lines. One-off, statement hook, size ladder in our own sky.

## Title options (3)
1. **If Jupiter Were as Close as the Moon, It'd Look About 40× Wider 🪐🌕** (recommended, 66 characters: the "If X were Y" statement pattern of the grain-of-sand Short, with the same number as frame 1 and the spoken hook; Saturn's rings and the Sun stay hidden for the two payoffs)
2. If Jupiter Were as Close as the Moon 🪐🌕 Every Planet, to Scale (62 characters: sells the ladder format, no number)
3. Every Planet as Close as the Moon, to Scale 🪐☀️ The Sun Won't Fit (65 characters: puts the twist in the title; use it only if the payoff is wanted up front)

With options 1 and 2, keep "Sun", "inside" and "rings" out of the title and the thumbnail. They are the two payoffs. Write "about 40×" or "≈40×", never "40.7×" (see the first flag). "Wider" always means wider than the Moon. Do not write "(one can't go there)" after "every planet": the one that can't is the Sun, which is not a planet.

## Thumbnail text (2 short lines)
- Line 1 (small): JUPITER, AS CLOSE AS THE MOON
- Line 2 (big): ≈40× WIDER
- Picture: the frame-1 composition (Jupiter over the dark horizon, the tiny dashed MOON circle beside it). No Saturn, no Sun.

## One-word comment question
- Spoken (key `ask`): "Which planet would you pick as our moon? One word."
- On screen: **WHICH PLANET AS OUR MOON? ONE WORD** (sub: comment one word). The ladder strip carries a small 'PICK YOUR MOON' header from 5 s on, so viewers are choosing while the rungs go by.
- Description and pinned comment: Which planet would you pick as our moon? One word 👇
- Backup if a word pair is wanted: "JUPITER or SATURN?"

## Word count and timing
- **203 spoken words** (whitespace count; "seventy-five" and contractions count as one word). Target was 190–205.
- Measured with Kokoro am_puck at speed 1.0 through `tools/voice.py`, with the same end trim as the Dec 3 `tts.py`: speech 58.8 s + pauses 8.9 s = **67.7 s** (target 61–75 s). With the 0.15 s of head and tail that `base.py` adds: 67.9 s.
- 3.45 words/s while speaking, 3.0 words/s with pauses included.
- Hook: first word at 0.0 s. The premise ("as close as the Moon") is complete at 2.0 s, "forty" lands at about 3.4 s (the number is on screen from frame 0), and the line ends at 4.7 s. The second open loop ("isn't even the widest") starts at 5.3 s.
- The tease starts at 35.1 s (52%). The Sun is named at 50.1 s (74%). The reveal line runs from 54.3 s (80%) to 55.3 s (82%). The loop line is 0.97 s plus a 0.2 s pause.
- Pauses: 0.55 s after the hook, 0.6 s after the reveal, 0.2 s after the loop line, 0.35–0.4 s everywhere else.
- Pronunciation pass (`phonemes()`) done on all 23 lines. No lexicon fixes needed: "close" comes out as the adjective (klˈoʊs), "Uranus" uses the existing LEX entry (jˈʊɹənəs), "kilometers" is kɪlˈɑːmɪɾɚz as on Dec 3.
- This Kokoro build reports no timings (`K.has_timings` is False), so inside one clip an ellipsis only gives a pause of 0 to 0.27 s (measured on these lines). The beats that matter are therefore line breaks. That is why the Sun sequence is three short clips and the reveal line is only its five punch words: the big text, the diagram and the impact all land on "You'd be inside the Sun."

## Beat map
Nine beats build to the reveal. The hook is a statement with the number in it. Line 2 opens a second question (what is wider than Jupiter?) that pays off at 42 s; the tease opens the third (what can't go there?), and the reveal answers it.

| Start (s) | Key | Job | facts.md row |
|---|---|---|---|
| 0.0 | `hook` | Hook with the number, first word at 0.0 s | 4 (1 on screen) |
| 5.3 | `widest` | Second open loop: Jupiter is not the widest | 4, 7 |
| 7.4 | `rule` | The rule: every other planet, same distance, smallest first | 1, assumptions |
| 10.6 | `mercury` | Beat 1: about 1.4 Moons wide | 3, 4 (2 on screen) |
| 13.0 | `mars` | Beat 2: almost 2 | 3, 4 |
| 14.9 | `venus` | Beat 3: about 3.5 | 3, 4 |
| 16.7 | `neptune` | Beat 4: the jump to just over 14 | 3, 4 |
| 19.4 | `uranus` | Beat 5: almost 15 | 3, 4 |
| 21.2 | `jupiter` | Beat 6: Jupiter's rung, around 40 | 3, 4 |
| 23.0 | `twofists` | About two fists at arm's length | 6 |
| 26.7 | `area` | More sky than 1,600 full Moons | 5 |
| 29.8 | `mass` | Beat 7: we would effectively be its moon | 8 |
| 35.1 | `tease` | Mid-way tease (52% in): two left, the last one can't go there | 7, 9 (not named) |
| 39.7 | `saturn` | Beat 8: Saturn's globe is smaller than Jupiter | 3 |
| 42.0 | `rings` | The rings: about 75 Moons, edge to edge (pays off line 2) | 7 |
| 45.5 | `fourfists` | About four fists, almost halfway up the sky | 7 |
| 50.1 | `sun` | Beat 9: the last one is the Sun | 9 |
| 51.8 | `cant` | It can't go there; "At the Moon's distance..." | 9 |
| 54.3 | `reveal` | BIG REVEAL (80% in): you'd be inside the Sun | 9 |
| 55.9 | `orbit` | What it means: the Moon's whole orbit fits inside it | 9 |
| 61.6 | `share` | Share line | none |
| 63.8 | `ask` | One-word comment question | none |
| 66.6 | `loop` | 1.0 s outro that runs into the hook | none |

- Loop check: "Before you answer..." + "If Jupiter were as close as the Moon, it would look about forty times wider than the Moon." reads as one sentence. `loop` settles into the frame-1 composition.
- Visual idea behind the `visual` lines: one night-sky shot whose camera only ever pulls back, so every body keeps its true size against the dashed MOON circle. Three things stay pinned: the MOON circle, the "× MOON WIDTH" counter, and a ladder strip with two locked rungs. The first locked rung opens at 40 s (Saturn, with its rings in frame at 42 s), the second at 50 s (the Sun), and then the sky is replaced by the to-scale diagram.
- The bracket arrows of line 2 ('EVEN WIDER?') are paid off in `saturn`: at Jupiter's framing the rings run off both sides of the frame (they are 1.86 times Jupiter's width), and the pull-back in `rings` brings them in.
- Lines that change picture mid-line, so nothing sits still for more than about 3 s: `hook` (MOON circles step across Jupiter), `mass` (the Earth marker starts to circle on "its moon"), `tease` (rung tags, Jupiter sinks), `fourfists` (fists, then the upright span), `cant` (hard cut to the diagram on "At the Moon's distance"), `orbit` (the Sun glides, then the arrow, then the width bar).

## Viral-critic pass (what the strict pass found and what changed)
**Hook, first 2 s**
- Frame 1 has the picture, the premise and the number before a word is spoken. The spoken premise is complete at 2.0 s.
- "than the Moon" stays in the spoken hook. Without it, "forty times wider" can be heard as "wider than Jupiter looks now", which would be wrong. It costs 0.6 s.
- Draft 1 put the second open loop and the rule into one 4.4 s line under one screen text. They are now two lines, so "AND JUPITER ISN'T EVEN THE WIDEST" gets its own screen at 5.3 s, 0.55 s after the hook ends. The rule line gained "other" and "same distance" and lost "to scale", which is on screen. Mercury appears at 10.6 s.

**Dead spots**
- The second draft had 11 "about"s. The final has 7, and the other hedges (almost, just over, around, roughly) are each true to their number (see the hedge flag).
- Jupiter's rung was one 5.3 s line followed by two more on the same picture. It is now four beats with a different overlay each (rung, fists, highlight sweep, inset diagram), and the mass line ends on its punch ("its moon").
- Saturn opens at Jupiter's framing with the rings running off the frame, then pulls back. That gives two pictures instead of one.
- The reveal was one 3.5 s clip, and the voice ran through it with almost no pause (0.06 s at the ellipsis). It is now three clips with line pauses between them.
- A shorter `orbit` line ("with room to spare") was tried. It saved 2 s, but it moved the tease to 53% and the reveal to 83%, and left the diagram 3 s to be read. The number stays: it is spoken while the gap arrow is drawn.

**Clear without sound**
- Every rung's number is the biggest text on its screen. The fist text says AT ARM'S LENGTH, the area chip says (AREA), and the diagram labels Earth YOU ARE HERE.
- Lines were split where the big text would have given a punchline away early: the Jupiter rung and its fists, and the Sun sequence.

**Honesty**
- The spoken number for Saturn's globe is gone (see the first flag). The line now says only "smaller than Jupiter", with both diameters in the sub.
- "Every planet" became "every other planet".
- "Jupiter isn't even the widest" is paid off in plain words: Saturn's globe is smaller, and it is the rings that are wider.
- The area line has no countable grid of Moons, the fists are drawn to the sky's scale and not stretched to fit, and "almost halfway" is printed as 44%.

## Flags for the build and the fact-check
- **Three honest ways to size Jupiter against the Moon, all "about 40":** facts.md and compute.py give 40.7 (2·atan(r/d)). The plain ratio of the diameters in row 3 is 41.1, which is what the picture shows if sprites are scaled by their size in km. A globe's visible edge sits at asin(r/d), which gives 41.4 (my own check, not in facts.md). The sky area runs from 1,655 (facts.md) to about 1,710 the same way, and Saturn's globe from 34.4 (facts.md) to 34.8. So the script never prints or says 40.7, 1,655 or a Saturn-globe number. The screen says ≈40 and 1,600, the voice says "about forty" and "more than sixteen hundred", and those hold for all three. For the five smaller planets the methods agree to the digits shown (1.40, 1.95, 3.48, 14.2 to 14.3, 14.7).
- **Counter values:** 1, ≈1.4, ≈2, ≈3.5, ≈14, ≈15, ≈40, ≈75, then '?'. It snaps from one value to the next and never shows an eased in-between number (lesson of Dec 2). In `saturn` it shows no number.
- **Rings:** 75.6 Moons is the face-on figure (facts.md assumptions). Seen this close, tilted rings would look somewhat wider (my own estimate: up to about 80 Moons edge-on; not in facts.md and not used). The sub keeps facts.md's caveat, "tilt changes how wide they look". Draw the rings so that the tip-to-tip span of the main rings is 75.6 MOON circles, measured at the outer edge of the A ring and not at a glow.
- **"Almost halfway" (`fourfists`):** row 7 says about 44% (39.2° out of 90°). The sub prints "about 44%". If the fact-check finds "almost halfway" too generous, the swap is "That's about four fists... over forty percent of the way from the horizon to straight overhead." (4 more words and 0.7 s; drop "than Jupiter" from `saturn` to stay at 205 words) with "OVER 40% OF THE WAY UP" on screen.
- **Fists, to scale:** one fist is 10°, which is 19.3 MOON circles. Two fists are 20° against Jupiter's 21.1°, so they cover about 95% of its width. Four fists are 40° against the rings' 39.2°, so they overshoot by about 2%. Draw them that way.
- **The upright span in `fourfists`:** it is to scale only if the frame really holds 90° from the horizon to the STRAIGHT OVERHEAD marker at the sky's scale (the rings are then about 44% of that height). If it can't, use the small side gauge and tag it 'gauge not at sky scale'.
- **Area line:** no grid or tiling of Moon discs. Round discs can't tile Jupiter's disc, so a tiling would show fewer than 1,600 and contradict the text. The chip steps 400, 800, 1,200, 1,600 and stops on OVER 1,600.
- **Mass inset:** Jupiter's radius (71,492 km in compute_output.txt) is 18.6% of the 384,400 km gap. The balance point (1,206 km from Jupiter's centre) is 1.7% of Jupiter's radius, less than a pixel at inset size, so it is labelled in km and not drawn offset. Earth is a marker; its diameter is not in facts.md. This is the one line that is not about the view (row 8, allowed once), and "effectively" is both spoken and on screen.
- **Sun diagram, two placements, both from row 9:**
  - `cant` and `reveal`: the Sun is centred on the Moon's spot. Earth is 384,400 km from the centre of a ball with a radius of 695,700 km, so Earth is inside it.
  - `orbit`: the Sun is centred on Earth. The orbit ring sits 55% of the way out from the centre, 311,300 km inside the surface (≈311,000).
  - Size the Sun by its solid disc, never by its glow (lesson of Nov 30). Earth and the Moon are dots and tagged 'enlarged': at this scale they are too small to draw, and Earth's diameter is not in facts.md.
- **"About three hundred thousand kilometers to spare":** row 9 gives ≈311,000 km at the Moon's mean distance, and that is the number on the arrow. The Moon's real distance varies (from memory about 363,000 to 406,000 km, not in facts.md and not on screen); "about three hundred thousand" stays true across that range.
- **"Every other planet" is seven planets.** The ladder has eight rungs: the seven planets plus the Sun, which the voice calls "the last one" and never a planet. "Smallest first" is by width in the sky, with Saturn counted by its rings.
- **Hedges, each matched to its number:** about forty (40.7), about one point four (1.40), almost two (1.95), about three and a half (3.48), just over fourteen (14.2), almost fifteen (14.7), "about that wide" for two fists (2.11), more than sixteen hundred (1,655), roughly three hundred eighteen (317.83), about seventy-five (75.6), about four fists (3.92), almost halfway (44%), about three hundred thousand (311,300). "Times wider" is used only for Jupiter, where 40.7 fits both readings (40 times wider, 40 times as wide). The small planets use "Moons wide".
- **View only:** nothing in the script claims brightness, phases or tides. The planets are drawn fully lit, which the pinned tag covers ("landscape, colours, lighting and surface detail: illustration").
- **Labels, so nothing is unlabelled (lesson of Dec 3):** the pinned tag from frame 1 to `sun`; the diagram tag from `cant` to `orbit`; 'distance and Jupiter to scale · Earth is a marker' on the inset; 'icons, not to scale' on `ask`.
- **Small marks:** at the frame-1 framing the MOON circle is about 21 px wide (if Jupiter is 864 px). At the widest framing it is about 13 px (if the rings span 994 px). Keep the dashed ring and its pointer label readable (lesson of Dec 1).
- **Where facts.md's assumptions appear:** 384,400 km in the `hook` and `rule` subs and under the MOON circle; "we only compare the view" in the `rule` sub; "to scale with the Moon" and "illustration" in the pinned tag; the ring caveat in the `rings` sub; the fist rule ("rule of thumb, hands vary") in the `twofists` sub. The description should carry the same paragraph.
- **Not used from facts.md:** the Moon's 0.52° (row 2), "Saturn (planet) ~34×" as a number (row 4), and the per-planet sky areas that are only in compute_output.txt.
- **Symbols in `screen` and `sub`:** beyond plain punctuation, only ≈ × · ° and %. All are in both Inter Black and Poppins Bold (checked against the font files). No arrows: Poppins Bold has no → glyph.
- **Audio:** no whoosh or transition sounds anywhere (standing rule), including the fast pull-backs and the hard cut. One low impact, on `reveal`.
- **Share line:** "Send this to someone who loves the Moon." It is an affinity line, not the usual "someone who thinks…" line. Backup in the old pattern: "Send this to someone who thinks the Moon looks big." (10 words, 2.3 s).
- **Test for the learnings.md log:** a statement hook followed at 5 s by a second open loop that pays off before the main reveal (rings at 42 s, Sun at 54 s); a pinned ladder with two locked rungs; "hold up two fists" as a body-scale check the viewer can do; an affinity share line.
