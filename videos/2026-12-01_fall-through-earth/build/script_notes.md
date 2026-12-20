# Script notes: How long to fall through the Earth (Short, 2026-12-01)

Script is in `build/lines.json`: 23 lines, each with `key`, `say`, `pause`, `screen`, `sub`, `visual`. A `\n` inside `screen` is a line break (hook: line 2 is the biggest text). Series: How Long Would It Take To… #3.

## Title options (3)
1. **How Long Would It Take to Fall Through the Earth? 🌍🕳️** (recommended: the same words as frame 1 and the spoken hook, in the series pattern, with the answer kept out of the title)
2. How Long to Fall Through the Earth? Textbooks Were Off for Decades 🌍⏱️
3. Falling 12,742 km Straight Through the Earth Takes HOW Long? 🌍🕳️

Keep 38 and 42 out of the title and the thumbnail text. Either number gives away the cliffhanger.

## One-word comment question
- Spoken (key `ask`): "Would you jump... yes or no?"
- On screen: **WOULD YOU JUMP? YES or NO** (sub: comment one word)
- Description and pinned comment: Would you jump? YES or NO 👇 One word.

## Word count and timing
- **201 spoken words** (whitespace count; 205 if the four hyphenated numbers are split).
- Measured with Kokoro am_puck at speed 1.0 through `tools/voice.py`, with the same end trim as `tts.py`: speech 56.6 s + pauses 8.45 s = **65.0 s** (target 61–75 s).
- This script ran at 3.55 words/s while speaking and 3.1 words/s with pauses included.
- The spoken hook ends at 2.0 s. The tease starts at 27.0 s (42%). The reveal starts at 49.3 s (76%). The loop line is 1.0 s plus a 0.3 s pause.
- Pauses: 0.3–0.4 s between lines, 0.55 s after the hook, 0.6 s after the reveal.
- Pronunciation pass (`phonemes()`) done on all 23 lines. No lexicon fixes needed.

## Beat map
Seven beats build to the reveal, two follow it.

| Start (s) | Key | Job | facts.md row |
|---|---|---|---|
| 0.0 | `hook` | Cliffhanger question, first word at 0.0 s | 1 (on screen) |
| 2.5 | `rules` | Beat 1: the thought experiment (pole to pole, no air, no heat) | Assumptions |
| 5.4 | `jump` | The fall starts, HUD on | Assumptions |
| 6.3 | `kola` | Beat 2: deepest hole ever drilled, about 12 km | 2 |
| 10.4 | `togo` | About 12,700 km to go | 1, 2 |
| 13.3 | `free` | Beat 3: you keep speeding up and feel weightless | 3 |
| 16.1 | `weird` | Beat 4: gravity gets stronger at first | 4 |
| 19.9 | `edge` | About 9% stronger at the edge of the core | 4 (HUD: 5) |
| 23.6 | `clock` | About 13 minutes in, under a quarter of the way through | 5 (1 and 4 for the quarter) |
| 27.0 | `tease` | Mid-way tease (42% in): the textbook answer is off | 10 |
| 31.8 | `center` | Beat 5: almost 10 km every second at the center | 6 |
| 35.3 | `iss` | Faster than the space station | 6 |
| 37.0 | `heat` | Beat 6: the real center is about as hot as the Sun's surface | 7 |
| 40.1 | `back` | Beat 7: past the center, gravity pulls backward | 8 |
| 42.6 | `arrive` | Far side at zero speed | 8 |
| 45.8 | `grab` | Grab the edge or fall all the way back | 13 |
| 48.1 | `setup` | Asks the hook question again | none |
| 49.3 | `reveal` | BIG REVEAL: about 38 minutes | 9 |
| 51.0 | `twist` | Twist: textbooks said 42 for nearly half a century | 10 |
| 54.1 | `bonus` | Bonus: any straight tunnel, about 38 to 42 minutes | 11 |
| 59.7 | `share` | Share line | none |
| 62.1 | `ask` | One-word comment question | none |
| 63.8 | `loop` | 1.0 s outro that runs into the hook | none |

- Loop check: "Now ask a friend..." + "How long would it take to fall through the Earth?" reads as one sentence. The last shot settles into the frame-1 composition.
- Visual idea behind the `visual` lines: one continuous fall. A dot moves down the tunnel on the cutaway while a close view shows the person, and the HUD runs distance, speed and gravity live. A "FALL TIME = ?" chip stays pinned from `jump` to `reveal`.
- `kola`, `weird`, `tease` and `bonus` change picture mid-line (each `visual` names the cue word), so nothing sits unchanged for more than about 3 s.

## Flags for the build and the fact-check
- **Fall time stays locked until the reveal.** The only time shown early is the ≈13 MIN split at the core's edge (row 5). A running clock would read about 19 min at the center (compute_output) and hand viewers the answer halfway through. If a running clock is wanted, blank it from `tease` to `reveal`.
- **+9% belongs to the edge of the core only** (`edge`). The HUD gravity readout has to fall to 0 at the center (facts.md honesty note), so `center` shows GRAVITY 0. That zero is on the HUD and not narrated, because it isn't a numbered row.
- **HUD values come from compute.py's PREM run, nothing eyeballed.** Anchors: `jump` 0 km, 0 km/s, 1.00 g. `edge` ≈2,900 km, ≈7.6 km/s, 1.09 g. `center` 6,371 km (mean radius, NASA line in Sources), ≈9.9 km/s, 0 g. `arrive` 12,742 km, 0 km/s.
- **Three bits of wording are arithmetic on table rows, not rows themselves:**
  - "not even a quarter of the way through": 2,891 ÷ 12,742 = 22.7% (rows 1 and 4).
  - "about twelve thousand seven hundred to go": 12,742 − 12 = 12,730 km (rows 1 and 2).
  - "≈9,400 °F" in the `heat` sub: the Space.com quote in Sources gives 9,392 °F (row 7 lists only °C).
- **Textbook wording:** "left that dense core out" is plain language for row 10's "assumes the same density all the way through". "An answer that's off" means 42 min 12 s against 38 min 11 s. The 42 is right for an evenly dense Earth, and the script doesn't call the maths wrong. Softer fallback if the fact-check wants one: "and taught a different answer."
- **Labels:** the 'THOUGHT EXPERIMENT' tag is pinned from `rules`. The `rules` sub carries the fact sheet's "real heat and pressure would destroy anyone". The `jump` sub carries "time-lapse · person not to scale" (38 minutes of fall play in about 40 s).
- **`kola` is a depth comparison.** The Kola hole isn't at the pole, so the borehole is drawn beside the tunnel with "shown for scale", as a hairline, and the magnified inset is tagged "not to scale" (facts.md Drawing scale).
- **`jump`:** facts.md times start from rest. Draw a step off the rim, not a running leap.
- **`bonus`:** only the two tags the Klotz quote supports (short trips ≈42 MIN, through the center ≈38 MIN). No city names and no time on any particular route (honesty note).
- **To scale:** Earth's layers at true radii (inner core 0.192 R, outer core 0.546 R) and the two speed bars in `iss`. Not to scale: the person, the tunnel's width, the Kola inset.
- **Not used:** row 12 (half an orbit) and the 76-minute round trip in row 13. Showing 76 would give away 38 before the reveal, so `grab` only says you fall all the way back.
- **On screen only, not spoken:** 12,742 km, 12,262 m, 0.1%, 2,900 km, 1.09 g, 7.6 km/s, 9.9 km/s, 36,000 km/h, 22,000 mph, 7.7–7.8 km/s, 5,200 °C, 9,400 °F, 38 min 11 s.
- **Symbols in `screen` and `sub`:** only ≈ · + % ° : ? / and the en dash. All of them are in both Inter Black and Poppins Bold (checked against the font files). No arrows or check marks in the text fields: Poppins Bold has neither glyph.
- **Voice:** the hook and `setup` are "how long" questions. The only yes/no question is `ask`, written as "yes or no" so am_puck's falling pitch fits it.
- **Audio:** the script has no sound cues (standing rule: no whoosh or transition sounds).
- **Last pause:** 0.3 s, the low end of the range asked for. A shorter one gives a tighter loop.
- **Optional:** a faint second dot for the textbook Earth that falls beside you from `tease` and reaches the far side at 42 min 12 s, about 4 minutes after you. It makes `twist` readable without sound. Its positions have to come from compute.py's uniform-density model.
