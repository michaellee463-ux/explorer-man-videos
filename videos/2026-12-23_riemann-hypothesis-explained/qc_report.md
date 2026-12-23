# QC report — riemann-hypothesis-explained.mp4 (Explorer Man long-form, 2026-12-23)

Result: PASS

| Check | Result |
|---|---|
| Resolution | 1920x1080 (16:9), h264 High, yuv420p, 30/1 fps |
| Color tags | matrix bt709, primaries bt709, transfer bt709, range tv |
| Length | 291.93 s = 4:51.93 (long-form target 3 to 6 minutes) |
| File size | 45.0 MB (GitHub limit 100 MB) |
| Audio | aac 48000 Hz, 1 ch; loudness I:         -16.1 LUFS; true peak Peak:       -0.9 dBFS |
| First frame (0.00 s) | mean brightness 74.3 / 255: the title is on screen from the first frame (no black lead-in) |
| Frame at 1.00 s | mean brightness 73.2 / 255 |
| Last frame | mean brightness 75.3 / 255 |
| Voice | Kokoro am_puck only (model files from the kokoro-onnx GitHub release), speed 1.02, first word at 0.11 s |
| Narration cut-off check | lines 31 flagged 0 | last word ends 290.67 s; last clip ends 290.85 s; video ends 291.93 s (1.26 s after the last word). No clip is cut, shortened or overlapped. (details: voice_check.txt) |
| Sound effects | one low impact right after the checkers' verdict ("...the proof is correct.") at 179.84 s. Whoosh / swoosh / swish / riser / transition effects: 0 (the mix is built in audio.py from three things only: the narration clips, a synthesized drone bed and that one impact) |
| Music bed | synthesized drone, -23.5 dB below the voice (RMS) |
| On-screen dwell | RESULT: PASS. Unspoken sentences found: 49; shortest dwell 3.23 s; fastest reading speed 6.5 words per second. Rule: an unspoken sentence stays readable for 3 s or longer (from the scene code, every frame: dwell_check.txt). Measured again on the pixels of the final mp4: RESULT: PASS. Shortest measured dwell: 3.27 s. Measured dwell under 3 s: 0. Largest difference from the scene-code figure: 0.07 s (mean 0.01 s). (dwell_mp4.txt) |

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
Text overprint check: 28 scenes + HUD, sampled every 0.2 s (1522 scene-times, 21208 text draws recorded).
Flag = two different text items both at alpha >= 0.6 whose ink boxes overlap by >= 20% of the smaller box.
Standing overprints (lasting 0.5 s or longer): 0
Brief hand-overs (shorter than 0.5 s: one text fading out while its replacement pops in): 0
RESULT: PASS
```

## dwell_check.txt

```
On-screen dwell check: 28 scenes, every frame (9049 scene-frames; 275 different strings, 241 text items after joining paragraph lines).
Rule: an unspoken sentence (4+ words, under half of its content words narrated while it is up) must be readable (alpha >= 0.6) for 3 s or longer.
Unspoken sentences found: 49; shortest dwell 3.23 s; fastest reading speed 6.5 words per second.
VIOLATIONS (unspoken sentence readable for under 3 s): 0
RESULT: PASS

For information, narrated text readable for under 1 s (it is said aloud as it appears; counters excluded): 2
  3:40.1-3:40.8   0.70 s   2 words   2.9 w/s  spoken 100%  catch    'Not yet.'
  4:20.6-4:21.5   0.90 s   2 words   2.2 w/s  spoken 100%  v1       'NOT YET'
For information, short unspoken labels (2 or 3 words) readable for under 3 s: 3
  1:02.7-1:04.4   1.73 s   3 words   1.7 w/s  spoken   0%  gauss    'OFF BY ABOUT 130  (0.17%)'
  1:56.8-1:59.4   2.63 s   2 words   0.8 w/s  spoken   0%  check    'Gourdon & Demichel'
  2:38.7-2:41.1   2.40 s   2 words   0.8 w/s  spoken   0%  lean     'in 175,187 files'
Status strip (HUD): 13 items of 2+ words, shortest dwell 21.6 s.
(the full list of every unspoken and narrated sentence with its dwell is in dwell_check.txt)
```

## Step C: fixes after the independent fact-check (round 1, 2026-12-23)

The independent check's verdict was FIX NEEDED (small): the event and every spoken number, date and quote were confirmed from primary sources; three description passages and three on-screen notes needed correcting. Everything below was applied in one rebuild (fix-and-rebuild round 2 of 2). The narration and the whole sound mix are untouched.

**What changed in the video (visual only).** Times are from a frame-by-frame comparison of the old and the new mp4; outside these ranges the two videos show the same picture.

| Where (new mp4) | Before | Now |
|---|---|---|
| 1:09.7 to 1:14.2, zeta card | Under the sum, for 0.67 s only: "the same thing, written with primes only: 2 × 3 × 5 × 7 × 11 × …". That is not Euler's product. | "the same thing, as a product with one factor for every prime: 1/(1 − 2⁻ˢ) × 1/(1 − 3⁻ˢ) × 1/(1 − 5⁻ˢ) × 1/(1 − 7⁻ˢ) × … (Euler's product)", drawn as stacked fractions with the primes in gold. Readable from 1:09.9 to 1:14.0 (4.13 s). The card comes up on "In one short paper", 0.75 s before "he tied the primes to a single function". |
| 1:37.5 to 1:40.2, fly-over | "Riemann worked them out by hand (found later in his unpublished notes)" readable for 2.60 s. | Readable for 3.50 s (1:35.0 to 1:38.5): it stays under the next headline, "ALL ON ONE STRAIGHT LINE", which sits 8 px higher to leave room. |
| 1:55.0 to 1:57.2, zeros-checked ladder | Last rows arrived late: "van de Lune, te Riele & Winter" readable for 2.97 s. | Rows arrive slightly sooner: 3.23 s (3.27 s measured in the mp4). |
| 2:45.6 to 2:47.8, "201 DAYS" card | "17,374,215 seconds = 201.1 days (more than six months, with no sleep)" readable for 1.47 s. | The card is held 1.92 s longer, into the first words of the next line: readable 2:44.3 to 2:47.7 (3.40 s). "SO THEY RAN THE CHECKERS" now arrives at 2:47.7, just before the narrator says "they ran the checkers" (2:48.3). |
| 3:13.1 to 3:16.0, "What Claude did" | "Lean rejects any step that does not follow, so mistakes get caught." readable for 0.87 s. | Readable from 3:13.2 to 3:16.8 (3.63 s): it comes up with card 3. |
| 3:28.1 to 3:33.4, August twist | "That was its first attempt. A second one improved a partial result, but Anthropic wrote that it did not expect those methods to prove the hypothesis." readable for 0.70 s. | Readable from 3:28.2 to 3:34.0 (5.80 s). |
| 3:42.2 to 3:49.8, "simpler cousin" diagram | Arrow label "same strategy". | "a similar strategy". |
| 4:43.2 to 4:45.4, end question | "COMMENT ONE WORD" readable for 1.30 s. | Readable from 4:43.3 to 4:46.6 (3.37 s). |

**Audio, length and chapters: unchanged.** The audio track was not re-encoded differently: the decoded audio of the old and the new mp4 has the same SHA-256 (083fa426…6781) and the AAC stream is bit-identical (13,686 packets). Length 291.93 s and 8,758 frames, as before. Chapters are the same measured line starts (0:00, 0:27, 1:04, 1:54, 2:16, 3:00, 3:34, 4:15). The impact is still the only sound effect (at 2:59.8); whoosh / swoosh / swish / riser / transition effects: 0. The thumbnail is unchanged (it shows none of the corrected text).

**How it was rebuilt.** Only the 9 of 16 segments that contain a change were rendered again (3, 4, 5, 6, 9, 10, 11, 12, 15); segments 0, 1, 2, 7, 8, 13 and 14 were reused. To prove the reused segments still match the code, 406 frames spread over them were rendered from the old and from the new scene code: all 406 are pixel-identical. The video was encoded with the same settings as before (H.264, CRF 20). Outside the eight ranges in the table, the old and new mp4 differ only by encoder noise (mean squared difference at most 1.8 on a 0 to 65,025 scale, average 0.08, 7,876 frames).

**New check: on-screen dwell (dwell_check.py, dwell_mp4.py).** Rule: a sentence that is shown but not spoken must stay readable for at least 3 seconds. dwell_check.py records every text draw of every frame (9,049 scene-frames), joins the lines of one paragraph, compares each text with the words narrated while it is up, and measures the longest unbroken time at 60% opacity or more. On the step A build it failed with 9 drawn lines under 3 s: the three notes found by the fact-check (five lines; 0.67 s, 0.87 s and 0.70 s), three more notes (2.60 s, 2.97 s and 1.47 s) and one false alarm (the second line of a quote that is read aloud; the check now joins the lines of a paragraph before judging). On this build: 49 unspoken sentences, 0 under 3 s, shortest 3.23 s. dwell_mp4.py then measures the same 49 sentences on the pixels of the final mp4: shortest 3.27 s, 0 under 3 s, largest difference from the scene-code figure 0.07 s.

**Checks run again on the new mp4.** Resolution, length, loudness and first frame: table at the top. voice_check.txt: 31 lines, 0 flagged. overlap_check.txt: 0 standing overprints, 0 brief ones (1,522 scene-times). bounds_check.py: 0 text items outside the safe area. scale_check.txt: same values as before. Frames taken from the mp4 at 1:10.0, 1:11.5, 1:13.8, 1:37.0, 1:38.3, 1:57.0, 1:59.3, 2:46.0, 2:47.6, 2:48.2, 3:13.4, 3:16.4, 3:28.4, 3:33.5, 3:43.0, 4:43.5 and 4:46.0 (plus 0:30, 2:20 and 4:10, which did not change) were looked at one by one.

**The Euler product, checked in code (euler_check.txt).** Product over the 78,498 primes below 1,000,000 of 1/(1 − p⁻ˢ): 1.64493395536 for s = 2 (ζ(2) = π²/6 = 1.64493406685; the gap of 1.1e-7 is the primes above one million), 1.20205690316 for s = 3 (ζ(3) = 1.20205690316) and 1.08232323371 for s = 4 (ζ(4) = 1.08232323371). The old card's "2 × 3 × 5 × 7 × 11" is 2,310 and grows without limit. Reference for the identity: NIST DLMF §25.2, eq. 25.2.1 and 25.2.11 (both for Re s > 1).

**What changed in the copy (copy.md, build/copy.json).** Title, tags, YouTube hashtags, TikTok caption and pinned comment: unchanged. Description: (1) "Where experts disagree" no longer puts Andrew Sutherland on the "settles it" side; that quote is Kevin Buzzard's ("Yes, the Riemann Hypothesis is proven"), and Sutherland's two-sided statement is given in full; (2) the compact version says what it is 204 times shorter than (76,149 against 15,531,759 lines of code; 15,531,759 / 76,149 = 203.97); (3) the August 10 line says the 650 failed ideas were the first attempt and that a second try raised a partial result from 41.6% to 67.2%; (4) new "Update" line in the status block and one new source line: on December 12 OpenAI released a separate proposed proof of a stronger statement; (5) trimmed to fit: the description is 4,895 characters = 4,920 UTF-8 bytes (limit 5,000 bytes; 4,971 even if each of the 51 line breaks counted twice), no angle brackets. Instagram caption: "#space" removed (10 hashtags).

**Sources opened again for these corrections (2026-12-23).** IEEE Spectrum, "The Proof That Shook Mathematics" (Dec 2, 2026): the Buzzard, Sutherland and Margalit quotes. math.mit.edu/~drew/shortgrh/ and /grh/: 76,149 and 15,531,759 lines of code, counted without blank lines and comments. anthropic.com/research/riemann-zeta (Aug 10, 2026): "Initially, Claude generated and tried 650 ideas, none of which worked", "increased this bound from 41.6% to 67.2%", "We don't expect that the techniques Claude used will lead to proving the Riemann hypothesis". math.uwaterloo.ca/~mrubinst/openai_erh/: OpenAI manuscript of December 12, 2026 (145 pages) with a Lean formalization, about the extended Riemann hypothesis. sciencemediacentre.co.nz (Dec 17, 2026): "It has not yet been officially peer reviewed." One number in facts.md was corrected on the way: B11 said 41.7%, Anthropic's post says 41.6%.

**Left as it is, on purpose.** The narration (so also the best-effort pronunciation of "Alpöge": no recording of him saying it was found). "Not yet." at 3:40.1 (0.70 s) and "NOT YET" at 4:20.6 (0.90 s): both are spoken as they appear and the status chip keeps showing the answer. Three short unspoken labels of two or three words stay under 3 s: "OFF BY ABOUT 130 (0.17%)" 1.73 s (the number is narrated), "Gourdon & Demichel" 2.63 s, "in 175,187 files" 2.40 s. The small-print chart caption at 1:50.8 (23 words) is readable for 3.53 s: it passes the 3-second rule, but that is fast reading (6.5 words per second); the chart's main labels are narrated.

**Step C, part 2: re-check and posting (2026-12-23).** The independent re-check of the rebuilt video and the corrected copy: PASS. Its one optional suggestion was applied to the description only (the video, the thumbnail and every other text are unchanged): in SOURCES, "Compact proof (Luke Sernau, with Claude)" became "Compact proof (Luke Sernau and Anthropic colleagues, with Claude)"; the README of github.com/lsernau/grh-lean credits the author's colleagues at Anthropic and Claude. The description is now 4,920 characters = 4,945 UTF-8 bytes (limit 5,000 bytes; 4,996 even if each of the 51 line breaks counted twice); copy.md and build/copy.json were written again by build/make_copy.py. Media: the commit-pinned raw URLs of commit 282347b (mp4 and thumbnail both HTTP 200 and SHA-256 equal to the local files at 11:27 UTC, right before scheduling). Scheduled through Metricool (brand 7928588) for 2026-12-23 16:00 America/New_York, autoPublish on: YouTube 482194785 (type video, public, Science & Technology, not made for kids), TikTok 482195203 and Instagram Reel 482195524 (shown on the feed); the thumbnail was accepted on all three, and nothing else was scheduled at 16:00.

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
