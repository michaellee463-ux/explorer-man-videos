# Script notes: How long to fall into the Sun (Short, 2026-12-06)

Script is in `build/lines.json`: 27 lines, each with exactly the five fields from the brief (`key`, `say`, `screen`, `sub`, `pause`). A `\n` in `screen` is the small grey top line plus the big line. The 24 required keys are there in the required order. Three lines were added between them: `sideways`, `earthlock` and `cancel`. Series: How Long Would It Take To #4, cliffhanger answered at 71%.

## Title ideas (3, each 70 characters or fewer)
1. **If Earth Stopped Orbiting, How Long Until We Hit the Sun? ☀️🌍** (61 characters; recommended: the premise is in the title, so nobody reads it as a forecast, and the answer stays hidden)
2. How Long Would It Take Earth to Fall Into the Sun? ☀️⏱️ (55 characters; the series pattern, and almost word for word the spoken hook)
3. Earth Is Falling Toward the Sun Right Now… It Just Keeps Missing ☀️ (67 characters; the statement version, built on line 2; use it whole, never cropped to its first half)

Keep "65", "two months" and "1.4 million" out of the title, the thumbnail and the first line of the description. They are the reveal.

## Pinned-comment question (one line)
Did you guess DAYS, MONTHS or YEARS? One word 👇

Spoken (`ask`): "Your guess: days, months, or years?" On screen: YOUR GUESS? / DAYS · MONTHS · YEARS. The guess is planted at 20 s by `earthlock` ("Earth... guess now."), so the question at the end is a callback.

## Word count and timing
- **197 spoken words** (Python: `sum(len(l["say"].split()) for l in lines)`). It is 204 if the seven hyphenated numbers are split, so both ways of counting are inside 190–205.
- Timed in memory with Kokoro am_puck at speed 1.0 through `tools/voice.py`, with clip lengths taken the way the Dec 5 `tts.py` takes them (only true silence stripped, nothing cut from the end; no audio files written): speech 60.5 s + pauses 9.4 s = 69.9 s, **70.1 s** with the 0.15 s of head and tail that `base.py` adds. Target 61–75 s.
- This script speaks at 3.25 words/s, not the 3.4–3.5 in the brief: seven hyphenated numbers count as one word each, and 27 short clips each carry their own margins. So 197 words land near 70 s. Do not add words without taking some out.
- Pauses: 0.55 after the hook, 0.6 after the reveal, 0.15 after the loop line, 0.3–0.4 everywhere else.
- Pronunciation pass (`phonemes()`) on all 27 lines, no lexicon fix needed. Checked: NASA (said as a word), Venus's, Mercury's, sideways, canceling, width, fifth, every number.

| Start (s) | Key | Job | facts.md row |
|---|---|---|---|
| 0.0 | `hook` | Question, ends at 2.1 s | 1 (on screen) |
| 2.6 | `falling` | Second hook: it is falling right now and keeps missing | 2 |
| 5.1 | `sideways` | Why: about 67,000 mph sideways | 1 |
| 9.2 | `stop` | The thought experiment: Earth stops dead | 3, caveats |
| 11.1 | `day1` | Slow start: day one, under two Earth-widths | 4 |
| 14.0 | `ladder` | Same stop for another planet | 8, caveats |
| 15.9 | `mercury` | First rung | 8 |
| 18.2 | `venus` | | 8 |
| 19.9 | `earthlock` | Earth's rung stays locked: guess now | none |
| 21.2 | `mars` | | 8 |
| 22.8 | `jupiter` | | 8 |
| 24.4 | `saturn` | | 8 |
| 25.9 | `neptune` | Last rung | 8 |
| 28.1 | `tease` | Mid-way tease (40%): Earth's number, and why the Sun is hard to reach | 9, not answered |
| 32.3 | `earthfall` | Earth's fall begins | 3 |
| 33.6 | `venuscross` | Around day 41 | 5 |
| 36.6 | `halfway` | Halfway only about day 53 | 5 |
| 39.0 | `mercurycross` | Day 57, almost 7 times the sunlight | 5, 6 |
| 43.2 | `lastday` | One day left | 10 |
| 46.6 | `lasthour` | One hour left | 10 |
| 49.3 | `reveal` | BIG REVEAL (71%): about 65 days | 3 |
| 52.1 | `speed` | About 1.4 million mph (ends at 54.3 s, 78%) | 7 |
| 54.7 | `cancel` | The hard part: canceling that sideways speed | 9 (NASA's reason) |
| 57.7 | `nasa` | Second payoff (83%): 55 times more energy than Mars | 9 |
| 62.8 | `share` | Share line, word for word from the brief | none |
| 66.8 | `ask` | One-word comment question, the brief's words | none |
| 68.7 | `loop` | 1.05 s outro that runs into the hook | none |

Loop check: "Now ask a friend..." + "How long would Earth take to fall into the Sun?" reads as one sentence.

## Self-check: every number against facts.md
| Key | Spoken / on screen | facts.md (exact value in compute_output.txt) | Match |
|---|---|---|---|
| `hook` | screen ≈67,000 MPH → 0 | row 1: about 67,000 mph (66,627) | yes |
| `sideways` | about sixty-seven thousand miles an hour / ≈67,000 MPH; sub about 30 km every second, almost entirely sideways | row 1: 29.78 km/s = 66,627 mph, almost entirely sideways | yes |
| `day1` | less than twice its own width / UNDER 2 EARTH-WIDTHS; sub about 22,000 km, Earth 12,742 km | row 4: 22,135 km; Earth 12,742 km (1.74 widths) | yes |
| `mercury` | about fifteen and a half days / ≈15½ DAYS | row 8: 15.5 (15.54) | yes |
| `venus` | almost forty / ≈40 DAYS | row 8: 39.7 (39.71) | yes |
| `mars` | around four months / ≈4 MONTHS; sub about 121 days | row 8: 121.4 d (3.99 months) | yes |
| `jupiter` | about two years / ≈2.1 YEARS | row 8: 2.10 yr | yes |
| `saturn` | over five / ≈5.2 YEARS | row 8: 5.24 yr | yes |
| `neptune` | about twenty-nine years / ≈29 YEARS | row 8: 29.15 yr | yes |
| `venuscross` | around day forty-one / ≈DAY 41 | row 5: 41.2 (41.16) | yes |
| `halfway` | about day fifty-three / ≈DAY 53; sub half the distance still to go | row 5: 52.8 (52.84, at 0.5 of the Earth–Sun distance) | yes |
| `mercurycross` | day fifty-seven / DAY 57; almost seven times the sunlight / ≈6.7×; sub almost 7 times as strong | rows 5 and 6: 57.0 (56.99); 6.7 (6.67) | yes |
| `lastday` | one day left / 24H LEFT; almost ten times as wide; ≈5° | row 10: 4.9°, "≈10 full Suns" | yes, see departure 2 (exact ratio 9.2) |
| `lasthour` | one hour left / 1H LEFT; ≈36°; a fifth of the sky | row 10: 36.2° (36.2 ÷ 180 = 20.1%) | yes, arithmetic on the row, see departure 1 |
| `reveal` | about sixty-five days / ≈65; sub 64.56 days, just over 2 months | row 3: 64.56 d (2.12 months) | yes |
| `speed` | about one point four million miles an hour / ≈1.4 MILLION MPH; sub about 616 km/s | row 7: 616.2 km/s = 1,378,485 mph | yes |
| `cancel` | screen CANCEL MOST OF ≈67,000 MPH | row 1 for the number; "most of" is explained in the flags | yes, see flag |
| `nasa` | fifty-five times more energy / 55× | row 9: 55× (NASA's own figure) | yes |

No number is spoken or shown that is not in this table. I recomputed every row from the constants, separately from compute.py; all agree. I also re-read the NASA page and the Universe Today page today (stored copies): "It takes 55 times more energy to go to the Sun than it does to go to Mars", "about 67,000 miles per hour — almost entirely sideways", "The only way to get to the Sun is to cancel that sideways motion", "about 65 days", "41 days to cross the orbit of Venus, and on day 57, we'd cross the orbit of Mercury".

## Where the script departs from the brief (each one for accuracy)
1. **"A third of the sky" is not used.** 36.2° is a fifth of the 180° from horizon to horizon (20.1%), 40% of the way from the horizon to straight overhead, and about 5% of the visible sky by area. Nothing makes it a third, and facts.md does not say a third. The voice says "it spans a fifth of the sky", the sub says "horizon to horizon", and the big text is the facts.md number, ≈36°.
2. **"10 Suns wide" became "almost ten times as wide".** Row 10's "≈10 full Suns" matches the rounded 5° ÷ 0.5°. The exact figures are 4.93° ÷ 0.533° = 9.2. "Almost ten" is true; a flat "10×" or ten drawn discs would overstate. The big text is ≈5°.
3. **"About 7× stronger" became "almost seven times the sunlight"** (6.67×). That wording also avoids the "times stronger" / "times as strong" ambiguity.
4. **"One of the hardest places to reach" is not used.** It is not in facts.md. The tease uses NASA's own words, "surprisingly hard".
5. **The impact speed is spoken in mph only,** the unit of the hook's 67,000 mph, so the two can be compared by ear (1,378,485 ÷ 66,627 = 20.7, about 21 times as fast; that ratio is not spoken or shown). 616 km/s is in the sub.
6. **"≈" was added to the frame-1 speed** (66,627 mph is not 67,000).
7. **`ladder` says "another planet", not "every planet".** Uranus is not in row 8, so the ladder skips it (see flags).
8. **The kicker is two lines.** `cancel` gives the reason and `nasa` gives the figure in a sentence close to NASA's own. The brief's "that's why" is carried by the order.
9. `hook` screen is the brief's frame-1 text (5 words on the grey line, 3 on the big line). Every other `screen` is 5 words or fewer in total, and every `sub` is 9 or fewer.

## Flags for the build and the fact-check
- **Keep the answer locked until `reveal`.** A running DAY counter is fine up to day 57. From `lastday` on, show only "24H LEFT" and "1H LEFT": a counter reading 63.6 or 64.5 gives the answer away. Never show "days left" before the reveal (41 + 23.4, 53 + 11.7 and 57 + 7.6 all add up to 64.6).
- **The frame-1 chip already says DAYS.** That half-answers "days, months or years". If the guess should stay fully open, label it "TIME UNTIL IMPACT: ?" and change the `reveal` top line to match. I kept the brief's wording.
- **Show the ladder strip early.** The first spoken rung lands at 15.9 s, because four required lines come first. Pin the strip with Earth's rung locked from about 5 s so the ladder leads on screen.
- **Lines over 3 s need a change of picture mid-line:** `sideways` (3.8 s), `tease` (3.8), `mercurycross` (3.8: orbit crossing, then the sunlight readout), `lastday` (3.1), `nasa` (4.7: the 67,000 mph arrow shrinking, then the 55× bars), `share` (3.6).
- **Readout anchors, all from compute_output.txt, nothing eyeballed.** Speeds, sunlight factors and Sun widths along the way are in compute_output.txt only, not in the facts.md table.

| Moment | Days elapsed | Speed (km/s) | Sunlight | Sun's width |
|---|---|---|---|---|
| `day1` | 1 | 0.51 | ×1.00 | 0.53° |
| `venuscross` | 41.16 | 26.05 | ×1.9 | 0.74° |
| `halfway` | 52.84 | 42.12 | ×4.0 | 1.07° |
| `mercurycross` | 56.99 | 53.00 | ×6.7 | 1.38° |
| `lastday` (24 h left) | hide | 121 | ×85 | 4.9° |
| `lasthour` (1 h left) | hide | 342 | ×4,468 | 36.2° |
| `reveal` | 64.56 | 616.2 | | |

- **To scale or tagged.** Frame 1: Earth is 1/109 of the Sun's width. Orbit map: distances to scale, planet dots enlarged (the `earthfall` sub says so). `lastday`: today's Sun beside it must be 1/9.2 of its width, not 1/10. `lasthour`: on a horizon-to-horizon arc the Sun covers 20% of it.
- **Day counting.** "Day N" means N days elapsed, as in compute_output.txt (41.16, 52.84, 56.99). "Day one" is the first 24 hours.
- **`cancel` says MOST OF on screen.** A direct hit needs about 90% of the sideways speed gone (26.92 of 29.78 km/s in compute_output.txt). NASA's phrase is "cancel that sideways motion". The voice gives no amount.
- **`cancel` must cut back to the sideways arrow.** It follows the 1.4 million mph line, so "that sideways speed" has to land on the ≈67,000 MPH arrow from `sideways`, not on the impact speed. The `screen` text does this; the picture should too.
- **NASA's 55× is quoted, not derived.** compute_output.txt has other ratios (83.6 and 102.3, a different measure). Do not show them.
- **Uranus** is in compute_output.txt (14.9 years) but not in row 8 or the brief, so it is neither spoken nor shown. If the strip lists all planets, add it to facts.md first.
- **Sourcing note for row 2.** The Universe Today page (129801), as I read it today (twice), has no "falling but missing" or "sideways" sentence; it says 30 km/s is the speed that counteracts the Sun's pull. NASA's page supports the idea ("the same fact that keeps Earth from plunging into the Sun") but does not use those words either. Two sources that say it outright, as fetched today (re-check before citing them):
  - West Texas A&M University, Christopher S. Baird (Associate Professor of Physics), "Why doesn't the earth fall down?", July 1, 2013: "Because of this sideways momentum, the earth is continually falling towards the sun and missing it." https://wtamu.edu/~cbaird/sq/2013/07/01/why-doesnt-the-earth-fall-down/
  - Smithsonian National Air and Space Museum, How Things Fly, Ask an Explainer: "Techincally, we are falling towards the sun, but we keep missing" (spelling as on the page). https://howthingsfly.si.edu/ask-an-explainer/why-does-earth-not-fall-sun-we-fall-earth
- **The script follows the planet only.** It makes no claim about anything on Earth's surface. Universe Today 129801 notes that in a sudden stop, things on Earth's leading side "would fly off into space". If the description wants to close that door, the caveat could say that Earth and everything on it stops together. The Moon stays out of it, as facts.md says.
- **Not in facts.md, no numbers, safe to delete:** the subs "an orbit is a fall that keeps missing", "it crosses the orbit, not the planet" and "a rocket leaves Earth already moving sideways that fast".
- **"Impact"** means reaching the Sun's visible surface in the point-mass model (`speed` sub). The description should carry facts.md's caveat about tides and heat in the final minutes.
- **Never in the script, keep out of the pictures too:** boiling oceans, the Moon falling with Earth, the word "spinning".
- **Symbols.** `screen` uses → and ½ (hook and `mercury`), plus ≈ × ° ·. All render in Inter Black (checked by drawing them). `sub` uses only · and plain punctuation (including the slash in km/s). Poppins Bold is not installed on this machine at the path the Dec 5 `base.py` uses, so I could not check the · in it.
- **Voice.** Two questions only: the hook (a "how long" question) and `ask` (a list ending in "or years").
- **Audio.** No sound cues in the script, no whoosh (standing rule), one impact on `reveal` at most.
- **Suggested test line for learnings.md:** planet ladder with Earth's rung locked and a spoken "guess now" on the locked rung (20 s), answer at 71%, then a second payoff teased at 40% (why the Sun is hard to reach, NASA's 55×) and a "trash into the Sun" share line.

## Swap lines, if wanted
- Hook with "hit": "How long would Earth take to hit the Sun?" (9 words, 1.7 s).
- Impact speed in km/s: "At about six hundred sixteen kilometers every second." (8 words, 3.1 s; total 196 words).
- `lasthour` with the span spelled out: "One hour left: it stretches a fifth of the way across the sky." (13 words, 3.3 s; total 200 words).
- `lasthour` on the facts.md number alone, if "a fifth" is not wanted: "One hour left: it's about thirty-six degrees across." (8 words, 2.8 s; total 195 words). Change the sub to match; the big text already says ≈36°.
- `lastday`, if "almost ten" is judged generous: "about nine times as wide". Nine is not in facts.md, so row 10 would need 9.2 added first.
- To save 1.3 s: delete `earthlock` (194 words). The strip still shows the locked rung.
