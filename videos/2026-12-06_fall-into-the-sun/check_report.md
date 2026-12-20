# Fact-check report, round 2: "If Earth Stopped Orbiting, How Long Until We Hit the Sun?"

Checked: the re-rendered `fall-into-the-sun.mp4`, `thumbnail.jpg`, `script_for_check.md` and `copy.md`. Round-1 report: `check_report_round1.md`.

## Verdict: PASS

All three required fixes from round 1 are in the finished files, and I found no new error. **There is no remaining required fix.**

One caveat: the spoken words were checked by sound analysis, not by speech recognition (see "Limits of this check").

## The three required fixes

| # | Fix | Where | What the finished file shows | Result |
|---|---|---|---|---|
| 1a | "almost ten times" → "more than nine times" | Narration, 43.21–46.19 s | The sound pattern matches "One day left: the Sun looks more than nine times as wide" and rules out "almost ten times" | Present |
| 1b | Same | On-screen sub, 43.4–46.7 s | "more than 9 times its width in today's sky", under "24H LEFT / SUN ≈5° WIDE" | Present |
| 1c | Same | Description | "One day out, the Sun looks more than 9 times as wide as it does now" | Present |
| 2 | Speed pill ends at ≈6,000 MPH | 'cancel' line, 54.8–57.8 s | "ORBIT SPEED ≈6,000 MPH" from 56.77 s until the scene ends | Present |
| 3 | Heat and tides caveat | Description | "…ignore what the Sun would do to Earth on the way in: the heat would make the surface unlivable long before impact, and tides would start pulling Earth apart in the final minutes" | Present, word for word |

Neither `copy.md` nor `script_for_check.md` contains any of the old wording ("almost ten", "10 times", "tearing").

### Fix 1 in detail

- **Value.** One day before impact the Sun is 4.93° wide; today it is 0.533°. Ratio 9.25, so "more than nine times" is correct.
- **Drawing.** Sun disc 133 px, today's-Sun dot 14 px (it was about 16 px in round 1). The picture now agrees with the text.
- **Narration.** No speech-recognition tool is installed, and I did not install one. I analysed the sound instead:
  - After "One day left:" there are five strong hiss or burst sounds: **s**un (44.09–44.21 s), look**s** (44.59–44.64 s), **t**imes (45.31 s), time**s** (45.59–45.64 s), a**s** (45.72–45.77 s).
  - Between "looks" and "times" the voice is unbroken for 0.6 s (44.69–45.27 s), with no "s" and no "t". "Almost ten" needs an "st" and a second "t" there, so the old wording is ruled out.
  - That 0.6 s stretch reads as "more" (nasal, then an r-coloured vowel), "than" (short dip), "nine" (long nasal, rising two-part vowel, nasal).
  - A sound-matching search across the whole narration agrees. The "nine" here (44.94–45.29 s) matches the "nine" of "twenty-nine" (26.9–27.2 s) far better than anything else. The "times" (45.30–45.66 s) matches "times" at 41.8–42.1 s and 60.4–60.7 s. The known "almost" (41.1–41.5 s) matches only the other "almost" (18.6–19.0 s) and nothing in this line.
  - The "more than" stretch has no strong match elsewhere, so it rests on the sound pattern alone. That is the weakest link, but "nine", "times" and the absence of "almost" and "ten" are firm.

### Fix 2 in detail

Pill value on every frame of the scene:

| Time (s) | Pill reads |
|---|---|
| 54.80–55.43 | ≈67,000 MPH |
| 55.47–56.67 | counts down, 66,000 to 8,000 |
| 56.70–56.73 | ≈7,000 MPH (two frames, on the way down) |
| 56.77–57.80 | **≈6,000 MPH** (held about 1 s) |
| 57.83–57.97 | still ≈6,000 MPH, fading out into the NASA scene |

The largest sideways speed that still hits the Sun's visible surface is 6,411 mph. At 6,000 mph the closest approach is 0.875 solar radii, so the end value is now on the correct side.

## File checks

| Item | Result |
|---|---|
| Duration | 70.13 s video (2,104 frames), 70.15 s container. Limit 61–75 s: OK |
| Format | 1080×1920, 30 fps, H.264 + AAC mono: OK |
| Frame 0, 1.0 s, last frame | All show the hook card; loops cleanly: OK |
| Thumbnail | 1080×1920, same card as frame 0: OK |
| Black or broken frames | None found in a full scan |
| Audio | All 27 lines start within 0.07 s of the script times; no clipping |

## Checks for new problems

### Day-57 HUD timing

| Time (s) | Headline | HUD |
|---|---|---|
| 38.97 | Changes to "DAY 57 / ≈6.7× THE SUNLIGHT" | DAY 55 · ×5.4, still counting up |
| 39.05 | Narration "Day fifty-seven…" starts | DAY 55–56 |
| 39.30 | | Earth dot reaches Mercury's orbit line |
| 39.40–40.1 | | DAY 57 · 53 KM/S · ×6.7, matching the headline |
| 40.2–42.3 | | DAY 57; creeps to ×6.8, then 54 KM/S (41.1 s), then ×6.9 (41.3 s) |
| 42.4–43.1 | | DAY 57 · 54 KM/S · ×7.0 |
| 43.13–43.33 | Changes to "24H LEFT" | HUD fades out with the map |

- The HUD never shows DAY 58. The "DAY 58 · ×8.6" contradiction from round 1 is gone.
- The HUD is honest throughout. I measured the Earth dot in 106 frames (32.6–43.1 s); its distance from the Sun agrees with the HUD's day, speed and sunlight at every 0.1 s step, to within about one pixel. ×7.0 belongs to day 57.2–57.3, which is still "DAY 57".
- The HUD reaches DAY 57 0.4 s after the headline appears. That reads as a normal count-up, not an error.
- The two earlier headlines follow the same pattern. Venus: HUD reads DAY 41 from 33.9 s, DAY 42 from 35.0 s as the dot moves past the line. Halfway: HUD reads ×4.0 at 36.8 s and DAY 53 from 37.1 s to 38.6 s.

### Text overlaps and cut-off text

- No headline or sub touches the left or right frame edge in any of 701 frames sampled at 10 per second. The smallest side margin is 44 px (67.1 s).
- Text overlaps occur only inside the 0.2 s scene crossfades, which is normal.
- Orbit labels sit on their orbit lines with a dark outline and stay readable.
- One cosmetic slip, listed under note 2 below.

### Spot checks

I viewed 22 further frames (3.6 s to 69.9 s) and one frame per second across the whole video. All numbers on screen match the script and round 1. The NASA bars measure 18–19 px and 1,048–1,050 px (stated 19 and 1,050).

## Limits of this check

- **Spoken words.** Verified by sound analysis only. I am confident the changed line is right, but this is not a transcript.
- **Instagram caption.** It still says "Full videos on YouTube … (link in bio)". I cannot tell from these files whether the channel has longer videos. If it does not, use the TikTok wording ("More mind-blowing science on YouTube").
- I re-checked only the three fixes and looked for new problems. I did not repeat the round-1 source checks.
- Working frames went into a temporary subfolder of the package folder and were deleted afterwards. Nothing outside the package folder was read and nothing was installed.

## Non-blocking notes (optional)

1. **HUD drift under the Mercury headline.** From 40.2 s the HUD moves from ×6.7 to ×7.0 while the headline still reads "≈6.7×". Both are true for their moment. To make a paused frame agree, hold the HUD at "DAY 57 · SPEED 53 KM/S · SUNLIGHT ×6.7" from 39.40 s to 43.2 s.
2. **"SIDEWAYS" label, 10.13–10.50 s.** While the arrow shrinks during "Earth stops dead", the label slides behind the Earth icon for about 0.4 s and reads "DEWAYS", then "EWAYS". Draw the label in front of the Earth icon, or fade it out by 10.1 s. The same label in the 'cancel' scene is fine.
3. **End card, 68.8–69.8 s.** The headline still wraps to "DAYS · MONTHS ·" / "YEARS", leaving a dangling separator (round-1 note 12).
4. **Round-1 optional suggestions.** Suggestion 5 was applied (today's-Sun dot 14 px, Mars bar about 19 px). Suggestions 1 and 2 are largely resolved by the new time-lapse timing. Suggestions 3, 4 and 6–11 are unchanged and remain optional.
