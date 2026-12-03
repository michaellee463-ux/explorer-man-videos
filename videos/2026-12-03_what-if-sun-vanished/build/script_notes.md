# Script notes: What if the Sun vanished (Short, 2026-12-03)

Script is in `build/lines.json`: 20 lines, each with `key`, `say`, `pause`, `screen`, `sub`, `visual`. A `\n` inside `screen` is a line break and the last line is the biggest text. The hook is the only screen with three lines. Series: What If #7.

## Title options (3)
1. **What If the Sun Vanished? ☀️ You Wouldn't Know for About 8 Minutes** (recommended: the series pattern plus the same number as frame 1 and the spoken hook, with Saturn kept for the reveal; 66 characters)
2. If the Sun Vanished Right Now, You Wouldn't Know for About 8 Minutes ☀️🤯 (the spoken hook word for word, in the "If X…" statement pattern of the grain-of-sand Short; drops the series wording)
3. What If the Sun Vanished? 🪐 Saturn Would Still Be Shining 2 Hours Later (puts the reveal in the title; use it only if the payoff is wanted up front)

With options 1 and 2, keep "Saturn" and "2 hours" out of the title and the thumbnail text. They are the reveal. Write "about 8 minutes" or "≈8", never "8 minutes 20 seconds" (dropped in facts.md).

## One-word comment question
- Spoken (key `ask`): "Would you want to know... yes or no?"
- On screen: **WOULD YOU WANT TO KNOW? YES or NO** (sub: comment one word)
- Description and pinned comment: If the Sun vanished, would you want to know? YES or NO 👇 One word.
- Backup if a word pair is wanted instead of yes/no: "Which is scarier: DARK or COLD?" The yes/no version is in the script because it runs straight into the loop.

## Word count and timing
- **200 spoken words** (whitespace count, so a contraction such as "wouldn't" is one word; no hyphenated numbers). That is the top of the 175–200 range.
- Measured with Kokoro am_puck at speed 1.0 through `tools/voice.py`, with the same end trim as `tts.py`: speech 55.5 s + pauses 8.0 s = **63.5 s** (target 61–75 s). With the 0.15 s of head and tail that the last render.py added: 63.6 s.
- This script runs at 3.6 words/s while speaking and 3.15 words/s with pauses included. The words are short, so it is faster than the usual 3.4–3.5, and 200 words land only 2.5 s above the 61 s floor. Keep every pause as written. If the fact-check cuts words, put the time back.
- The spoken hook ends at 3.3 s. The tease starts at 30.4 s (48%). The reveal line runs from 49.6 s (78%) to 53.6 s, with "more than two hours" as its last words. The loop line is 0.8 s plus a 0.2 s pause.
- Pauses: 0.55 s after the hook, 0.6 s after the reveal, 0.2 s after the loop line, 0.35–0.4 s everywhere else.
- Pronunciation pass (`phonemes()`) done on all 20 lines. No lexicon fixes needed.

## Beat map
Nine beats build to the reveal. The hook is a statement with the number in it, and it leaves "then what?" open. The tease opens the second question (where is that sunlight?), and the reveal answers it.

| Start (s) | Key | Job | facts.md row |
|---|---|---|---|
| 0.0 | `hook` | Hook with the number, first word at 0.0 s | 2 |
| 3.8 | `light` | Beat 1: why. The sunlight you see left about 8 minutes ago | 1, 13 |
| 7.7 | `gravity` | Beat 2: gravity travels at light speed too | 3 |
| 10.0 | `orbit` | Earth keeps orbiting a Sun that isn't there | 3 |
| 13.6 | `dark` | Beat 3: daytime goes dark, no warning | 4, 2 |
| 16.2 | `moon` | Beat 4: the Moon goes dark under 3 s later | 4 |
| 19.3 | `straight` | Beat 5: Earth stops curving and leaves in a straight line | 5 |
| 22.4 | `speed` | About 30 km every second | 5 |
| 24.7 | `perday` | Almost 7 Moon distances every day | 6 |
| 28.9 | `moonstays` | Beat 6: the Moon comes along | 7 |
| 30.4 | `tease` | Mid-way tease (48% in): sunlight still visible hours after dark | 10, not named |
| 34.5 | `plants` | Beat 7: plants stop making food | 8 |
| 37.7 | `freeze` | Beat 8: below freezing within about a week | 9 |
| 41.4 | `pivot` | Beat 9: back to the first night, Saturn named, caveat spoken | 10 |
| 44.3 | `setup` | About 80 minutes out, then all the way back | 12, 10 |
| 49.6 | `reveal` | BIG REVEAL (78% in): Saturn keeps shining for more than two hours | 10 |
| 54.2 | `after` | What it means: sunlight from a Sun that no longer exists | 10 |
| 57.7 | `share` | Share line | none |
| 60.6 | `ask` | One-word comment question | none |
| 62.5 | `loop` | 0.8 s outro that runs into the hook | none |

- Loop check: "Think about it..." + "If the Sun vanished right now, you wouldn't know for about eight minutes." reads as one sentence. `ask` cuts back to the intact Sun and `loop` settles into the frame-1 composition.
- Visual idea behind the `visual` lines: one timeline on a pinned timer. The Sun snaps out in frame 1. The last light and the gravity front run down the map to Earth in time-lapse. Earth goes dark and leaves on a straight line. The counter jumps to days for the plants and the freeze, then rewinds to the first night for Saturn.
- The light-travel map appears three times: zoomed in on its first 8.3 light-minutes (`light` to `dark`), at full length (`setup`), and as an inset (`reveal` to `share`).
- Two things stay pinned to hold viewers: the timer "SINCE THE SUN VANISHED" from frame 1, and the locked chip "SUNLIGHT STILL IN YOUR SKY = ?" from `tease` to `reveal`.
- These lines change picture mid-line, so nothing sits still for more than about 3 s: `hook` (the Sun snaps out on "vanished"), `light` (the front slides), `orbit` (timer steps), `perday` (markers drop one by one), `tease` (ring and chip on "I'll show you where"), `freeze` (day counter), `setup` (the reflected front starts on "bounce"), `reveal` (the chip flips on "more than two hours").

## Flags for the build and the fact-check
- **The hook screen has three lines:** IF THE SUN VANISHED / YOU WOULDN'T KNOW FOR / ≈8 MINUTES. Two small lines, then the number as the biggest text in frame 1. The `headline()` helper in the Dec 1 render.py already draws it that way. If a layout needs two lines, merge the first two.
- **Two examples from the brief were changed, one for accuracy and one for length:**
  - Tease: "one thing in the night sky wouldn't go dark" is not true as worded. Stars keep shining, and Jupiter stays lit for over an hour too (row 11). The script says "hours after dark, you could still see sunlight", and nothing in it calls Saturn the only or the last thing lit.
  - Loop: "the Sun you're seeing right now is already eight minutes old" takes over 3 s, past the 1–2 s limit, and placed after the reveal it pulls the reveal below 75%. Row 13 is now line 2 (`light`), where it explains the hook.
- **Timer values come from compute_output.txt, nothing eyeballed:**
  - `dark`: 8:19 is the average (8 min 11 s to 8 min 27 s through the year, about 8 min 12 s in early December). Keep the sub's "on average" next to it.
  - `moon`: +2.6 s is a full Moon (2 × 384,400 km at light speed = 2.56 s).
  - `setup`: about 80 min on the "since the Sun vanished" timer (79.6 on average).
  - `reveal`: the clock is "since our sky went dark". Saturn stays lit for at least 133.5 min (2 h 13 min), and for 142.6 min (2 h 23 min) with Saturn opposite the Sun at average distances. On the "since the Sun vanished" timer those are about 2 h 22 min and 2 h 31 min.
  - The script never shows Saturn going dark. `share` holds it lit with the clock just past 2:10:00, which is true in every case. If a fade is wanted, put it at 2 h 23 min and tag it "typical".
- **Map:** "to scale" means distances only. Earth sits 10.4% of the way from the Sun's spot to Saturn and Jupiter 54% (8.3, 43 and 80 light-minutes). Planets are markers. Draw the last light as an edge, with the track glowing ahead of it and dark behind it, so Saturn is visibly still in sunlight after Earth is not.
- **Not to scale, and tagged in the `visual` lines:** frame 1 (Sun and Earth sizes and gap), `orbit` and `straight` (motion exaggerated), `moonstays`, and the magnified Saturn inset in `pivot`.
- **Wording that paraphrases a row or does arithmetic on it:**
  - "less than three seconds later" (`moon`): row 4 gives 2.56 s for a full Moon. Every other phase is shorter, so "less than three" holds whenever the Moon is up. The screen shows ≈2.6 with "a full Moon" in the sub. A full Moon at its farthest (about 406,700 km, a figure that is not in facts.md and is not on screen) still gives only 2.7 s.
  - "almost seven times the distance to the Moon" (`perday`): row 6 says "almost 7 trips to the Moon" (6.7 Earth–Moon distances). "Times the distance" cannot be read as round trips.
  - "without warning" (`dark`): row 2, nobody would know for about 8 minutes.
  - "those eight minutes" (`orbit`) has no "about" of its own. It points back to the "about eight minutes" said in `hook` and `light`.
  - "a Sun that isn't there" and "a Sun that no longer exists" (`orbit`, `after`): rows 3 and 10, inside the thought experiment.
  - "the speed it already orbits at" (`speed` sub): row 5's 29.78 km/s is Earth's mean orbital speed. Earth does not speed up.
- **Gravity sub:** row 3's note says the gravitational waves and the light "arrived together". The script uses the measured bound from the Sources list instead (the two speeds agree to within a few parts in a quadrillion) and never says or shows "arrived together". From memory, the gamma rays reached the detectors about 2 s after the gravitational-wave signal; that figure is not in facts.md, so check it before the description uses either wording. The term is "gravitational waves", not "gravity waves".
- **Saturn caveats:** the spoken caveat is "if it's up" in `pivot`, and the subs on `pivot` and `reveal` say "if Saturn is up in your night sky". The 2+ hours is the shortest case (Saturn opposite the Sun); anywhere else in the night sky it lasts longer (facts.md assumptions). It is counted from when our sky goes dark, so it also holds when counted from the moment the Sun vanished.
- **Freeze shot:** thermometer and day counter only. No frozen oceans, no −100 °F, no dead trees (all dropped in facts.md). Row 9 is the softest claim in the script: its three sources use different thresholds and times. The line keeps the row's own words and the sub says "expert estimates run from days to a week".
- **Jupiter (row 11) is not spoken.** Optional map tag as the front passes it: "JUPITER: LIT 1 HOUR+" (at least 65 min, same night-sky condition).
- **Not used:** the "8 minutes 20 seconds" figure, and the per-year and Proxima numbers that appear only in compute_output.txt.
- **On screen only, not spoken:** 8 min 19 s, 8 min 11 s to 8 min 27 s, 2017 and the parts-in-a-quadrillion bound, ≈2.6 s, 107,000 km/h, 66,600 mph, 2.6 million km, 6.7, 1.02 and 1.44 km/s, 2.2 hours.
- **Symbols in `screen` and `sub`:** beyond plain punctuation, only ≈ · × and the en dash. All four are in both Inter Black and Poppins Bold (checked against the font files). No arrows: Poppins Bold has no → glyph.
- **Voice:** the script has one question, the `ask`, written as "yes or no" so am_puck's falling pitch fits it. No fragment questions.
- **Audio:** the script has no sound cues (standing rule: no whoosh or transition sounds). One impact on `reveal` at most.
- **Optional and unverified:** from memory, Saturn's opposition was in early October 2026, which would make it an evening-sky planet this month. That is not in facts.md. If the fact-check confirms it, the pinned comment could add that Saturn is up after sunset right now. The script does not depend on it.
