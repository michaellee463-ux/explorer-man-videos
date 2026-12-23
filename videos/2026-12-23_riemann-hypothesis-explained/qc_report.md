# QC report — riemann-hypothesis-explained.mp4 (Explorer Man long-form, 2026-12-23)

Result: PASS

| Check | Result |
|---|---|
| Resolution | 1920x1080 (16:9), h264 High, yuv420p, 30/1 fps |
| Color tags | matrix bt709, primaries bt709, transfer bt709, range tv |
| Length | 291.93 s = 4:51.93 (long-form target 3 to 6 minutes) |
| File size | 44.9 MB (GitHub limit 100 MB) |
| Audio | aac 48000 Hz, 1 ch; loudness I:         -16.1 LUFS; true peak Peak:       -0.9 dBFS |
| First frame (0.00 s) | mean brightness 74.3 / 255: the title is on screen from the first frame (no black lead-in) |
| Frame at 1.00 s | mean brightness 73.2 / 255 |
| Last frame | mean brightness 75.3 / 255 |
| Voice | Kokoro am_puck only (model files from the kokoro-onnx GitHub release), speed 1.02, first word at 0.11 s |
| Narration cut-off check | lines 31 flagged 0 | last word ends 290.67 s; last clip ends 290.85 s; video ends 291.93 s (1.26 s after the last word). No clip is cut, shortened or overlapped. (details: voice_check.txt) |
| Sound effects | one low impact right after the checkers' verdict ("...the proof is correct.") at 179.84 s. Whoosh / swoosh / swish / riser / transition effects: 0 (the mix is built in audio.py from three things only: the narration clips, a synthesized drone bed and that one impact) |
| Music bed | synthesized drone, -23.5 dB below the voice (RMS) |

## Maker's self-check (step A; the independent fact-check is a separate step)

**Premise check (done first, before the script).** The queue topic says Claude was used "to help solve" the Riemann hypothesis; the router's note said it was still unproven. Primary sources opened on 2026-12-23 (Alpöge's note; the Lean FRO + Mathlib Initiative statement of Nov 21; Sutherland's and Rubinstein's verification pages; the grh-lean repository; the Clay statement of Dec 4 and the prize rules; Anthropic's Aug 10 post) show that a Lean-verified proof was announced on Nov 20, 2026 and certified by Lean's maintainers, and that it is not yet understood by humans, not published in a journal, and has not won the Clay prize. The video says exactly that and nothing stronger. Details: facts.md, "PREMISE CHECK".

**Viral-critic pass on the script and storyboard (before any rendering).** Kept: a number and a paradox inside the first 13 seconds ("seventeen million lines long... no human has read it all"), three open questions in the tease (is it solved? → verdict board at 4:15; what did Claude do? → paid at 3:00; who gets the million? → last minute), a mid-video picture that only this topic has (zeros rebuilding the prime staircase), the August failure as a twist, one share line and one one-word question. Cut at this stage: 42 words (860 → 818), the spoken "78,628" (rounding ambiguity between li and Li), any claim about encryption, the "250,000 pages" joke figure, and a line that would have sounded like an advert for Claude. Balance check: the video shows Claude failing in August, says a human expert steered it, quotes the "not yet" on understanding, and gives the sceptical view the last word before the verdict.

**Length and format.** 4:52, 16:9, 1920x1080, 30 fps: inside the 3 to 6 minute long-form window. Chapters in copy.md are the measured line starts (0:00, 0:27, 1:04, 1:54, 2:16, 3:00, 3:34, 4:15), all at least 10 s apart.

**Sound.** Narration is Kokoro am_puck only (speed 1.02). The mix is narration + a quiet synthesized drone (23.5 dB under the voice) + one low impact at 2:59.8, 60 ms after the last word of "...the proof is correct." There is no whoosh, swoosh, swish, riser or transition sound anywhere: audio.py contains no such generator, and mix_info.json records 0. Loudness −16.1 LUFS.

**Narration never cut off.** voice_check.txt, measured on the final mp4: 31 lines, 0 flagged. Every line's last 0.4 s of speech is found in the mp4 audio (correlation 0.975 or better), clips never overlap, and the video runs 1.26 s past the last word. Kokoro was run with trim=False; only its noise floor (largest removed sample 0.006, under the 0.01 audibility threshold) was trimmed so that pauses could be timed from audible speech.

**Pronunciation.** phonemes.txt holds what the voice was given for all 31 lines; every line was read. Riemann = ɹˈiːmən, zeta = zˈeɪɾə, Gauss = ɡˈaʊs, MIT = ˌɛmˌaɪtˈiː, AI = ˌeɪˈaɪ, "read" = ɹˈɛd in "no human has read it all" and "fully read", ɹˈiːd in "Read one line every second". Lexicon additions (tools/voice.py): Alpöge = ɑːlpəɡˈeɪ, Levent = lɛvˈɛnt. These two are best-effort approximations of a Turkish name: we found no recording of him saying it.

**Phrase timing.** align.py matches the silent gaps in each clip to the punctuation of its text, so every on-screen pop lands on its spoken phrase (five lines were anchored by hand from the gap list).

**Numbers on screen (all in facts.md with sources; derived ones in compute.py / zeta_data.py, asserted again in the scene code).** 17,374,215 lines; 175,187 files; 167 years (1859 → 2026); 78,498 primes below one million, smooth curve ≈ 78,628, off by about 130 (0.17%); zeros checked 3 / 15 / 1,104 / 1,500,000,001 / 10,000,000,000,000; 0%; $1,000,000, 1 of 7, since 2000; 201 days (17,374,215 s = 201.1 days); 6 weeks (41 days), Oct 6 → Nov 16 → Nov 20; Nov 21 statement; 650 ideas, 0 worked (Aug 10, 2026); 15,531,759 vs 76,149 lines of code, 204× shorter (Nov 25); rules: published proof, at least 2 years, broad acceptance; quotes exactly as sourced (Alpöge ×3, Lean FRO + Mathlib Initiative, Sutherland ×2 fragments, Margalit, Clay ×2 fragments).

**To scale (scale_check.txt, measured in the final video).** Line-count bars: 1,500 px vs 7.38 px (true ratio 204×). Timeline: 28 px per day, Nov 16 tick at day 41. Staircase, smooth curve, Riemann-formula and error charts are plotted from computed data on linear axes (the error chart's x axis is logarithmic and labelled). The zeros-checked bars are logarithmic and say so on screen. The 3D landscape is the computed |ζ| on a compressed height scale, and says so.

**Illustrations (labelled on screen).** The code wall ("each bar stands for a piece of code, not the real text"), person / chip icons, the workflow loop, the "simpler cousin" diagram ("a simplified picture"), the 650 tiles ("one square = one idea").

**Where experts disagree (said and shown).** "Checked is not the same as understood"; Sutherland's two-sided quote; Margalit's "human understanding is the whole point"; "the full argument is still being untangled"; the prize row stays locked until 4:23 and then reads NOT AWARDED; the outro says "if this proof holds".

**Text checks.** overlap_check.txt: 0 standing overprints, 0 brief ones (1,523 scene-times). bounds_check.py: 0 text items outside the safe area or under the status strip.

**Known limits.** During each 0.36 s cross-dissolve the outgoing and incoming titles are briefly visible together. The fly-over labels the nearest posts only (ZERO 2 to ZERO 4 in the first pass): farther posts crowd together. The "simpler cousin" diagram compresses decades of work (Weil, Stepanov) into one card and is hedged in voice and caption as an early read. Name pronunciation as noted above.

**Fix rounds used: 1 of 2.** After the first full render the narration check flagged one line (verify, correlation 0.70): the impact had been placed on the word "correct". It was moved to 60 ms after the word (the flash and the status chip moved with it), the hook got a spoken-word pulse on each headline line and a date chip, and segments 0 and 9 were re-rendered. Second check: 31 lines, 0 flagged.

## overlap_check.txt

```
Text overprint check: 28 scenes + HUD, sampled every 0.2 s (1523 scene-times, 20567 text draws recorded).
Flag = two different text items both at alpha >= 0.6 whose ink boxes overlap by >= 20% of the smaller box.
Standing overprints (lasting 0.5 s or longer): 0
Brief hand-overs (shorter than 0.5 s: one text fading out while its replacement pops in): 0
RESULT: PASS
```

## scale_check.txt

```
Line-count bars (measured in the final video):
  original bar: 1500 px wide (drawn 1500) = 15,531,759 lines of code
  compact sliver: drawn 7.38 px wide in the rendered frame (should be 7.35 px = 76,149 lines of code; it is drawn in 1/8-pixel steps) -> ratio 203x, true 204.0x
  the same sliver measured in the final mp4 (after H.264 compression): 7.38 px of cyan
Six-week timeline (Oct 6 -> Nov 20, 2026 = 45 days on 1,260 px, i.e. 28 px per day):
  gold span measured 334 to 1475 px = 40.8 days (should be 41: Oct 6 -> Nov 16); the white end ticks, 6 px wide and centred on 330 and 1478 px, cover the last 3 px at each end: tick centre to tick centre = 1,148 px = 41.0 days
Prime staircase chart (gauss scene): x = 230 + n / N * 1460 px, y = 890 - count / (1.08 * max) * 600 px; both curves use the same mapping (linear axes).
Riemann-formula chart (waves scene): x = 170 + (x - 2) / 98 * 1580 px, y = 900 - value / 26.5 * 650 px (linear axes, x from 2 to 100).
Error chart (plain scene): x logarithmic from 10 to 1,000,000; y linear, 0 to 570 (the bound reaches 549.7 at one million; the real error there is 129.5).
Zeros-checked bars (check scene): logarithmic lengths, labelled as such on screen.
```
