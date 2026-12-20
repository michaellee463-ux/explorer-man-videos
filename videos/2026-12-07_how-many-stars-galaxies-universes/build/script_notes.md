# Script notes and viral-critic review: How many stars, galaxies and universes? (Short, 2026-12-07)

Script: `build/lines.json`, 22 lines, **203 spoken words** (Python: `sum(len(l["say"].split()) for l in lines)`).
Narration: Kokoro am_puck at speed 1.03 through `tools/voice.py`. Video length from the placed clips: **67.97 s** (target 61.0–75.0 s).
Angle: a one-off count ladder that zooms out in the order of Michael's topic line: stars in our galaxy, galaxies in the universe, then the multiverse question. Not a series episode (yesterday was How Long #4).

## The review (done on the script and the storyboard stills, before the final render)

The critic's job was to find reasons a stranger would swipe away or feel misled. What it flagged, and what changed:

1. **Frame 0 was weak.** The hook text wrapped onto a third line and sat on top of its own label. Now it is two lines at 136 px, "EVERY DOT / = A GALAXY", over the field of 10,000 drawn galaxies, readable with the sound off. The first movement is at 0.28 s (gold rings land on five galaxies, one every 0.36 s). The hook line ends at 2.1 s and the three questions are all on screen by 4.5 s.
2. **Too many numbers for one Short.** Nine different numbers are spoken. Kept, with one rule: only the four answers live on the pinned strip (stars in our galaxy, galaxies, stars in all of them, universes). Every other number is a headline that leaves when its line ends. The strip is today's test.
3. **Dead air.** The first cut had 0.5–0.9 s of silence between lines, because each clip carries a quiet tail. Pauses are now measured from the last audible sample to the next audible sample: 0.35–0.5 s between lines, 0.6 s after the hook, 0.7 s after the big number, 0.65 s after the final answer. Length went from 71.5 s to 68.0 s. No clip is shortened.
4. **Four lines run longer than 4 s** (gaia, patch, bubble, evidence). Each now changes on screen part-way through: Gaia goes from "BIGGEST STAR MAP YET" to "≈2 BILLION STARS" with a running counter; the patch line goes Moon, then ten-patch ruler, then zoom, then galaxy counter; the bubble line goes from the question to "A MULTIVERSE"; the evidence line goes from "ZERO" to "PHYSICISTS DISAGREE".
5. **"Zero evidence" was too absolute.** Supporters of the idea point to indirect arguments. The line is now "zero direct evidence", and the screen says "DIRECT EVIDENCE: 0". A red label, "IDEA · NOT OBSERVED · ARTIST'S CONCEPT", stays up the whole time other universes are on screen.
6. **The galaxy count must not sound settled.** The script gives both numbers (up to 200 billion; 2 trillion from the 2016 study) and says "Astronomers still debate it". The two bars are drawn to scale, 80 px and 800 px. The video does not say New Horizons cut the count: NASA and STScI corrected that 2021 release (the result limits the light, not the number of galaxies).
7. **The hook must not claim a photo.** Hubble's image hosts were blocked in this run, so the deep field is an illustration. The spoken hook says "here", not "in this photo", and frame 0 carries the label "illustration of Hubble's Ultra Deep Field · 10,000 galaxies drawn".
8. **Tease and payoff.** The tease ("the last number in this video? Nobody knows it") is at 26.3 s, 39% in. It pays off at 61.3 s, 90% in: "one... that we know of". The biggest number (a septillion) lands at 44.0 s with the only sound effect, one low impact.
9. **Ending.** One share line ("Send this to someone who needs to feel small"), one one-word comment question ("One universe, or many? One word."), then the last frame returns to the framing of frame 0 so the loop is seamless. No outro card.

Risks the critic left open: 13 small beats is dense for 68 s, and the strip text is small on a phone (29–33 px). Both are what the test measures.

## Title ideas
1. **How Many Stars, Galaxies… and UNIVERSES Are There? 🌌🤯** (recommended: all three questions, no answer given away)
2. How Many Universes Are There? The Honest Answer 🌌
3. Count Every Star in the Universe: It Takes a 1 With 24 Zeros 🌌

## Pinned-comment question
One universe, or MANY? One word 👇

## Pronunciation pass
`phonemes()` on all 22 lines (see `../phonemes.txt`). One lexicon fix, committed in `tools/voice.py`: "multiverse" was stressed on the third syllable (mˌʌltɪvˈɜːs) and is now mˈʌltɪvˌɜːs. Checked: Gaia (ɡˈaɪə), septillion, Hubble, Milky Way, twenty sixteen, every number (all written as words).

## Beats
| Start (s) | Key | Spoken | On screen | Job |
|---|---|---|---|---|
|  0.03 | `hook` | Every dot here is an entire galaxy. | EVERY DOT = A GALAXY | Hook: the picture is the claim (ends 2.1 s) |
|  2.52 | `ask` | So how many stars, galaxies... and universes are there? | HOW MANY… | The three questions, in the order Michael gave them |
|  5.99 | `eyes` | On a dark night, your eyes can see a few thousand stars. | YOUR EYES / A FEW THOUSAND STARS | Rung 0: what your eyes get |
|  9.26 | `milky` | But the Milky Way holds one hundred to four hundred billion. | THE MILKY WAY / 100–400 BILLION STARS | Answer 1 (strip row 1 fills) |
| 12.80 | `count` | Count one every second, and you'd need over three thousand years. | 1 STAR PER SECOND / 3,000+ YEARS | Make the number felt: one per second |
| 16.43 | `inside` | Nobody knows exactly, because we're stuck inside it. | NOBODY KNOWS EXACTLY / WE'RE INSIDE IT | Why nobody knows exactly |
| 19.36 | `gaia` | Europe's Gaia mission just released its biggest star map yet: about two billion stars. | GAIA'S NEW MAP · DEC 2, 2026 / ≈2 BILLION STARS | News peg: Gaia DR4, Dec 2, 2026 |
| 24.73 | `percent` | That's roughly one percent. | MAPPED SO FAR / ROUGHLY 1% | Only about 1% mapped |
| 26.34 | `tease` | And the last number in this video? Nobody knows it. | THE LAST NUMBER? / NOBODY KNOWS IT | Mid-way tease: the last number |
| 29.30 | `zoom` | Now zoom out. | NOW ZOOM OUT | Turn: leave the galaxy |
| 30.43 | `patch` | In a patch of sky a tenth the width of the Moon, Hubble found about ten thousand galaxies. | 1/10 THE MOON'S WIDTH / ≈10,000 GALAXIES | Hubble patch, drawn to scale against the Moon |
| 35.69 | `sky` | Cover the whole sky, and that's up to two hundred billion. | THE WHOLE SKY / UP TO 200 BILLION GALAXIES | Answer 2 (strip row 2 fills) |
| 38.69 | `study` | But a twenty sixteen study says two trillion. | 2016 STUDY / 2 TRILLION? | The 2016 challenge: ten times more |
| 41.29 | `debate` | Astronomers still debate it. | STILL DEBATED / 200 BILLION… OR 2 TRILLION? | Say plainly that it is unsettled |
| 43.01 | `septillion` | All together? Up to a septillion stars. | ALL THE STARS / UP TO 1 SEPTILLION | BIG REVEAL: all the stars (strip row 3 fills; the one low impact) |
| 45.47 | `zeros` | A one, with twenty-four zeros. | A 1 WITH / 24 ZEROS | Write the number out |
| 47.58 | `visible` | And that's just the universe we can see. | …AND THAT'S JUST / THE UNIVERSE WE CAN SEE | Turn: that is only what we can see |
| 49.78 | `bubble` | Some theories say ours is one bubble among countless others: a multiverse. | ONE BUBBLE AMONG MANY? / A MULTIVERSE | The multiverse idea, labelled as an idea |
| 54.44 | `evidence` | But there's zero direct evidence, and physicists argue whether it can even be tested. | DIRECT EVIDENCE SO FAR / ZERO | Honest status: no direct evidence, testability disputed |
| 59.40 | `answer` | So the honest count of universes is one... that we know of. | UNIVERSES / 1 …THAT WE KNOW OF | Pay off the tease (strip row 4 fills) |
| 63.09 | `share` | Send this to someone who needs to feel small. | SEND THIS TO SOMEONE / WHO NEEDS TO FEEL SMALL | Share line |
| 65.63 | `poll` | One universe, or many? One word. | ONE OR MANY? | One-word comment + loop |
