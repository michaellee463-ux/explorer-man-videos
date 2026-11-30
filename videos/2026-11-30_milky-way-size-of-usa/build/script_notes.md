# Script notes: Milky Way as wide as the USA (Short, 2026-11-30)

Script is in `build/lines.json`: 19 lines, each with `key`, `say`, `pause`, `screen`, `sub`, `visual`. A `\n` inside `screen` is a line break (hook only: line 2 is the biggest text).

## Title options (3)
1. **If the Milky Way Were as Wide as the USA, the Sun Would Be Smaller Than a RED BLOOD CELL 🌌🤯** (recommended: same claim as frame 1 and the spoken hook, same "If X were Y" pattern as the grain-of-sand Short; 91 characters)
2. Shrink the Milky Way to the Width of the USA… Earth Is Smaller Than a FLU VIRUS 🌌🦠
3. If the Milky Way Were the Size of the USA, Neptune's Orbit Would Be as Wide as a GOLF BALL ⛳🌌

"As wide as / width of" is the exact wording: the galaxy's roughly 100,000 light-year diameter is mapped onto the roughly 4,500 km coast-to-coast width. "The size of the USA" (option 3 and the working title) is looser, so the description has to state that basis if it's used.

## One-word comment question
- Spoken (key `ask`): "Which blew your mind: virus... or universe? Comment one word."
- On screen: **VIRUS or UNIVERSE?** (sub: comment one word)
- Description and pinned comment: Which blew your mind more: VIRUS or UNIVERSE? One word 👇

## Word count and timing
- **200 spoken words** (whitespace count; 203 if hyphenated words are split).
- Measured with Kokoro am_puck at speed 1.0 through `tools/voice.py`, with the same end trim as `tts.py`: speech 59.2 s + pauses 7.95 s = **67.2 s** (target 61–75 s).
- This script ran at 3.4 words/s while speaking and 3.0 words/s with pauses included. At 3.0, anything under about 185 words lands below 61 s.
- Pronunciation pass (`phonemes()`) done on all 19 lines. No lexicon fixes needed.

## Beat map
| Start (s) | Key | Job | facts.md row |
|---|---|---|---|
| 0.0 | `hook` | Statement hook: Sun smaller than a red blood cell ("and the Sun" starts about 3.1 s in) | 1, 2, 3 |
| 6.8 | `earth` | Beat 2: Earth smaller than a flu virus | 4 |
| 9.0 | `gap` | Beat 3: less than 1 mm from the Sun | 5 |
| 11.7 | `golf` | Beat 4: solar system out to Neptune, about a golf ball wide | 6 |
| 16.0 | `scale` | Beat 5: 1 light-year = 45 m, said as light taking a whole year to cross it | Scale |
| 20.3 | `star` | Beat 6: nearest star about two football fields away | 7 |
| 23.9 | `tease` | Mid-way tease (36% in) | none |
| 27.2 | `radio` | Beat 7: every radio signal ever sent, a bubble about 10 km across | 8 |
| 33.6 | `dot` | Back on the map: the bubble is one dot | 8 |
| 34.9 | `cross` | Beat 8: light needs about 100,000 years to cross the galaxy | 1 |
| 38.8 | `andromeda` | Beat 9: Andromeda about 25 USA-widths away | 9 |
| 45.6 | `neighbor` | Raises the stakes before the reveal | 9 |
| 47.0 | `setup` | Names the last rung, 0.6 s of silence | 10 |
| 49.6 | `reveal` | BIG REVEAL: from the real Sun almost to the real Neptune | 10 |
| 54.9 | `real` | Callback to the golf ball: the real distance, not the model | 10 |
| 57.4 | `billion` | The number: over 4 billion km (4.19) | 10 |
| 59.4 | `share` | Share line | none |
| 62.1 | `ask` | One-word A/B comment question | none |
| 65.8 | `loop` | 1.1 s outro that runs into the hook | none |

- Loop check: "It all starts when you..." + "Shrink the Milky Way to the width of the United States..." reads as one sentence. The last shot settles into the frame-1 composition.
- Camera idea behind the `visual` lines: one dive in (map to Sun to Earth), then one continuous pull-back (1 mm, golf ball, 45 m, two football fields, 10 km bubble, the map, 25 maps, the real solar system). A pinned ladder HUD keeps "OBSERVABLE UNIVERSE = ?" on screen from the tease to the reveal.

## Flags for the build and the fact-check
- **To-scale labels:** only on the four things facts.md lists (galaxy width over the map, Sun vs red blood cell, Earth vs flu virus, golf ball with the orbits). The football fields, the 10 km bubble, the 25-map row and the real solar-system line get a "to scale" tag only if the render really draws them that way. The galaxy and Andromeda pictures are illustrations (tag on screen whenever one shows). Andromeda's own size isn't in facts.md, so don't draw it as to scale.
- **Wording strength kept from facts.md:** "smaller than" (Sun 0.86× a red blood cell, Earth 0.5–0.7× a flu virus), "about" (golf ball, 45 m, football fields, 10 km, 100,000 years, 25 widths), "almost" (93% of the way to Neptune), "over four billion kilometers" (4.19 billion).
- **Two lines restate the scale and add no new number:** `scale` (1 light-year = 45 m) and `cross` (Milky Way about 100,000 light-years across, so light needs about 100,000 years to cross it).
- **Precise wording choices:** "red blood cell", never just "blood cell" (platelets and white cells are other sizes). "Nearest star to our Sun". "Solar system, out to Neptune". "Nearest big galaxy". "Entire observable universe", never "the universe".
- **Reveal geometry:** the model universe's full width (28 AU) is laid from the real Sun and stops at 93% of the way to Neptune (30.07 AU). It isn't centered on the Sun, and it isn't "as big as Neptune's orbit" (that is 60 AU across).
- **One visual-only number:** the dot's spot on the map, about 1,100–1,200 km from the galaxy's center, comes from compute_output (Sun 25,000–27,000 light-years from the galactic centre). It isn't in the facts.md table, so use it for placement only and keep it off the screen.
- **Basis:** every number uses the facts.md scale (4,500 km, 1 light-year = 45 m). compute_output shows the wording still holds at 4,509 km and 4,648 km.
- **On screen only, not spoken:** 4,500 km, Proxima Centauri, 2.5 million and 93 billion light-years, 4.2 billion km as a figure.
- **Symbols in `screen` and `sub`:** only < = ≈ · and the en dash. All of them are in both Inter Black and Poppins Bold (checked against the font files). No arrows on purpose: Poppins Bold has no → glyph. It has no ✓ either, so draw the HUD check marks as shapes or in Inter Black.
- **Voice:** the script has one question, a "which" question in `ask`. No yes/no or fragment questions, because am_puck's pitch falls on those.
- **Audio:** no whoosh or transition sounds (standing rule). One impact on `reveal` at most.
- **Last pause:** 0.3 s, the low end of the 0.3–0.6 range asked for. The Nov 29 Short used 0.1 s there, which gives a tighter loop.
