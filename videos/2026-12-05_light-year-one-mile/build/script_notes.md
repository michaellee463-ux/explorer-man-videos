# Script notes: Sun 1 inch away, light-year ≈ 1 mile (Short, 2026-12-05)

Script is in `build/lines.json`: 25 lines, each with exactly the five fields from the brief (`key`, `say`, `screen`, `sub`, `pause`). A `\n` in `screen` is the small grey top line plus the big line. One-off, statement hook, scale model on one unit pair (inch → mile).

## Title ideas (3)
1. **If the Sun Were 1 Inch Away, a Light-Year Would Be About 1 MILE 📏🌌** (recommended, 66 characters: same claim as frame 1 and the spoken hook, in the "If X were Y" pattern of the grain-of-sand Short)
2. If the Sun Were 1 Inch Away, You Could Outwalk LIGHT (at That Scale) 🚶💡 (71 characters: leads with the new mechanic; keep "at That Scale")
3. If the Sun Were 1 Inch Away, the Nearest Star Would Be About 4 MILES Away ⭐🚶 (76 characters: the classic version of this model; 4.24 miles)

Keep "93 billion" and "1,000×" out of the title, the thumbnail and the first line of the description: they are the answer to the mid-video guess. Keep "about" or "≈" next to the mile (it is 0.998 of one).

## Pinned-comment question (one line)
Was your guess close? YES or NO 👇 (tell me what you guessed)

Spoken (`ask`): "Was your guess close... yes or no?" On screen: CLOSE GUESS? / YES or NO.

## Word count and timing
- **204 spoken words** (Python: `sum(len(l["say"].split()) for l in lines)`; hyphenated numbers and "light-year" count as one word, 212 if hyphens are split). Target 185–205.
- Timed in memory with Kokoro am_puck at speed 1.0 through `tools/voice.py`, with the same 1,800-sample end trim as `tts.py` (no audio files written): speech 59.0 s + pauses 9.15 s = 68.2 s, **68.3 s** with 0.15 s of head and tail. Target 61–75 s. 3.46 words/s while speaking.
- Hook: first word at 0.0 s, line ends at 3.5 s. Second open loop (`promise`) at 4.0 s. Tease at 27.8 s (41%). The promise is paid at 36.4 s. The guess is answered at 59.9 s (88%). `reveal` runs 62.2–64.8 s (91–95%). Loop line: 0.70 s + 0.15 s.
- Pauses: 0.55 after the hook, 0.6 after the reveal, 0.15 after the loop line, 0.3–0.4 everywhere else.
- Pronunciation pass (`phonemes()`) on all 25 lines, no lexicon fix needed. Checked: light-year, both five-digit numbers, Earth-Sun, bacterium, Voyager One, Andromeda, "close" as the adjective (klˈoʊs).

## What I changed from the brief's beat list
1. **`promise` is new (4.0 s):** "At that scale, you could walk faster than light." It is the "light slower than you" mechanic from facts.md, used as a second open loop right after the hook and paid off at `walk`. To go back to the brief's order, delete the line (195 words, about 65.9 s).
2. **`tease` is a guess, not a claim:** "Guess how many miles wide the observable universe is." `universe` answers it, and `ask` calls it back, so the comment question follows from the video. Plain alternative: tease "Now the strange part... watch what light does here." (same 9 words) with ask "Does the universe feel smaller now... yes or no?" (2 words more).
3. **The share line sits after the star race** (45.3 s) instead of before Proxima: the joke is stronger once the walker has beaten light to a star, and a "send this" line costs fewer viewers later. In the brief's pattern it would be "Send this to someone who walks slower than you." (9 words).
4. **The reveal is three clips:** `setup` (the name), `universe` (the answer, ≈93 billion miles), `reveal` (≈1,000× the real Sun distance, 0.6 s pause, the one impact). The three "real" comparisons climb: real Earth ≈4×, real Moon ≈10×, real Sun ≈1,000×.
5. **`screen` is 5 words or fewer in total** (top line and big line together) on every line except `hook`, which copies the frame-1 text from the brief (4 + 5). What did not fit is in `sub` (all 9 words or fewer).

## Beat map
| Start (s) | Key | Job | facts.md row |
|---|---|---|---|
| 0.0 | `hook` | Statement hook, same words as frame 1 | 3 |
| 4.0 | `promise` | Second open loop: walk faster than light | 8, 9 |
| 6.5 | `why` | 63,360 inches in a mile | 2 |
| 10.2 | `lightyear` | 63,241 Earth–Sun distances in a light-year | 1 |
| 14.9 | `match` | The coincidence: almost identical | 3 |
| 16.3 | `sun` | The Sun is a speck | 4 |
| 18.7 | `earth` | Earth about the size of a bacterium | 5 |
| 20.7 | `neptune` | Neptune around 2.5 feet away | 6 |
| 22.9 | `voyager` | Voyager 1: about 49 years, roughly 14 feet | 7 |
| 27.8 | `tease` | Mid-way tease (41%): guess the universe in miles | 13, not answered |
| 31.2 | `light` | Light: one inch about every 8 minutes | 8 |
| 34.5 | `mileyear` | Roughly one mile a year | 8 |
| 36.4 | `walk` | You: that mile in about 20 minutes. Pays off `promise` | 9 |
| 39.1 | `proxima` | Next star just over 4 miles away | 10 |
| 41.6 | `race` | About 1.5 hours on foot, over 4 years for light | 10 |
| 45.3 | `share` | Share line | 9 |
| 47.4 | `milkyway` | Milky Way about 100,000 miles wide | 11 |
| 50.3 | `laps` | Roughly 4 times around the real Earth | 11 |
| 52.6 | `andromeda` | Andromeda about 2.5 million miles away | 12 |
| 55.5 | `moon` | Around 10 times the real Moon distance | 12 |
| 58.2 | `setup` | Names the last stop | 13 |
| 59.9 | `universe` | The answer (88%): about 93 billion miles wide | 13 |
| 62.2 | `reveal` | BIG REVEAL (91%): roughly 1,000× the real Sun distance | 13 |
| 65.4 | `ask` | One-word comment question | none |
| 67.3 | `loop` | 0.7 s outro that runs into the hook | none |

Loop check: "Remember..." + "If the Sun were one inch away, a light-year would be about one mile." reads as one sentence.

## Self-check: every number against facts.md
| Key | Spoken / on screen | facts.md | Match |
|---|---|---|---|
| `hook` | one inch, about one mile / ≈ 1 MILE | row 3: 0.9981 mi, 0.19% short | yes |
| `why` | sixty-three thousand, three hundred sixty / 63,360, 12 × 5,280 | row 2: 63,360 (12 × 5,280) | yes |
| `lightyear` | sixty-three thousand, two hundred forty-one / 63,241 | row 1: 63,241 (63,241.08) | yes |
| `match` | almost identical / 0.2% apart | row 3 and rounding note: 0.19%, 0.2% | yes |
| `sun` | a speck, like fine sand / ≈0.24 mm | row 4: 0.236 mm, a fine grain of sand | yes |
| `earth` | about the size of a bacterium / ≈2 micrometers, E. coli | row 5: 2.17 µm, E. coli ~2 µm long | yes |
| `neptune` | around two and a half feet / ≈2.5 feet, ≈30 inches | row 6: 30.07 in, 2.5 ft | yes |
| `voyager` | about forty-nine years, roughly fourteen feet / ≈49, ≈14 | row 7: ~49 years, 14.4 ft | yes |
| `light` | one inch about every eight minutes / ≈8 minutes, 8 min 19 s | row 8: 499 s | yes |
| `mileyear` | roughly one mile a year / ≈1 mile, 0.05 mm per second | row 8: 0.998 mi/yr, 0.05 mm/s | yes |
| `walk` | a mile in about twenty minutes / ≈20 minutes, 3 mph, ≈26,000× | row 9: 3 mph, 20 min, ~26,000× | yes |
| `proxima` | just over four miles / ≈4.2 miles, ≈4.2 light-years | row 10: 4.24 mi; 4.25 ly, 4.24 ly | yes, see flag |
| `race` | about an hour and a half, over four years / ≈1.4-hour, 4+, about 4.2 years | row 10: "an hour and a half", 1.4 h | yes, see flag |
| `milkyway` | about a hundred thousand miles / ≈100,000 miles, 100,000 light-years | row 11: 99,812 mi | yes |
| `laps` | roughly four times around the real Earth / ≈4×, 24,901 miles | row 11: 4.0×, 24,901 mi | yes |
| `andromeda` | about two and a half million miles / ≈2.5 million | row 12: ≈2.5 million | yes |
| `moon` | around ten times / ≈10×, 238,855 miles | row 12: 10.4×, 238,855 mi | yes |
| `universe` | about ninety-three billion miles / ≈93 billion | row 13: 92.8 bn mi | yes |
| `reveal` | roughly a thousand times / ≈1,000×, 93 million miles | row 13: 999×, 93 million miles | yes |

No number is spoken or shown that is not in facts.md. I also recomputed all of them from the exact constants, separately from compute.py; they agree.

## Flags for the build and the fact-check
- **Not in facts.md (no numbers, all in subs, safe to delete):** "the farthest planet" (Neptune), "our most distant spacecraft" (Voyager 1), "a pure coincidence" (the brief's own word).
- **4.2 for Proxima:** row 10 gives 4.25 ly and 4.24 ly from two sources. The subs say "≈4.2 light-years" and "about 4.2 years", which holds for both. The voice says "over four years".
- **1.4 against "an hour and a half":** the voice uses facts.md's wording; the screen prints the computed 1.4 h (4.24 miles at 3 mph is 85 minutes). If voice and screen should match, change the screen to "≈1.5-HOUR WALK", the brief's figure. Do not change the voice to "under".
- **Hedges, each matched to its number:** about ×9, roughly ×4 (14.4 ft, 0.998 mi a year, 4.008 laps, 998.6×), around ×2 (2.506 ft, 10.4×), "just over four miles" (4.24), "over four years" (4.25). The two five-digit numbers are said without a hedge: 63,360 is exact and 63,241 is 63,241.08.
- **"Walk faster than light" is always tied to the scale:** spoken "At that scale" (`promise`) and "At this scale" (`light`), on screen "AT THIS SCALE: OUTWALK LIGHT", and the subs say "this model's light". Keep one of those in view whenever "YOU WIN" is on screen.
- **Only distance is scaled, not time.** That is why light still needs 8 min 19 s for the inch and over four years to the next star.
- **"The next star"** is the spoken form; the sub says "nearest to the Sun".
- **Voyager is "away", not "has travelled":** 14.4 ft is its distance (173.1 AU). Its path length is not in facts.md.
- **What can and cannot be drawn to scale (the checker measures drawings):**
  - Sun speck against the inch: 0.236 mm to 25.4 mm is 1 to 107. With the inch at 900 px the Sun is 8.4 px, a plain anti-aliased disc with nothing touching it.
  - Earth is 2.2 µm, 0.08 px at that framing: a marker, tagged "dot enlarged".
  - Light at this scale moves 0.05 mm a second, so in the 3 s of `light` it covers 0.6% of the inch. A pulse that visibly crosses the inch needs a "sped up" tag.
  - Walker against light is 26,000 to 1. No shared bar can be to scale: use two timers, or tag it "not to scale".
  - `laps`: four turns round the Earth (4.008), tagged "diagram".
  - `moon`: on a bar, the real Moon sits 9.6% of the way along.
  - `reveal`: the real Earth–Sun distance is 1/999 of the bar, about 1 px in 1,000. Say so on screen.
- **Pinned chip:** "OBSERVABLE UNIVERSE = ? MILES" from `tease` until `universe`, where it flips to ≈93 BILLION.
- **Lines over 3 s need a change of picture mid-line:** `hook` (inch, then mile marker), `why` and `lightyear` (digits count up, then the two numbers line up), `voyager` (≈49 years, then the 14-foot mark), `light` (the pulse), `race` (the walker arrives while light has barely left).
- **Symbols in `screen` and `sub`:** beyond plain punctuation only ≈ × · and the en dash, all present in Inter Black and Poppins Bold (checked against the font files). No arrows.
- **Voice:** two questions only, "Why a mile?" (a wh-question, so a falling pitch is right) and the `ask`, written "... yes or no?" as on Dec 3.
- **Audio:** no sound cues in the script, no whoosh (standing rule), one impact on `reveal` at most.
- **Suggested test line for learnings.md:** statement hook plus a "walk faster than light" promise at 4 s (paid at 36 s), a mid-video guess whose answer is the reveal and whose callback is the one-word comment question, and three climbing "real" comparisons (Earth, Moon, Sun).
