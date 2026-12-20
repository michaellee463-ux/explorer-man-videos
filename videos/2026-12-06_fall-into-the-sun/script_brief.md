# Brief for the script writer (Explorer Man Short, 2026-12-06) — How Long Would It Take To #4
Read: facts.md (this folder, the ONLY allowed numbers), compute_output.txt (exact computed values) and the "Current playbook" in /home/claude/explorer-man-videos/learnings.md.
Topic: if Earth suddenly stopped ORBITING (not spinning), how long until it hits the Sun? Answer: about 65 days (64.56 to the surface).
Editor's direction (Fable topic pick): cliffhanger answered at the end; frame 1 shows a to-scale Blender shot of tiny Earth over a wall of Sun with "ORBIT SPEED 67,000 MPH → 0" and "DAYS UNTIL IMPACT: ?".
Lead with the ladder (a locked '?' alone underperformed). Beats:
1 hook question (≤ 2 s spoken) · 2 Earth is always falling toward the Sun; about 67,000 mph sideways makes it keep missing · 3 stop it dead (thought experiment)
4 slow start: day 1 only about 22,000 km, less than two Earth-widths · 5 planet ladder, Earth's rung locked '?': Mercury ~15½ days, Venus ~40 days, Mars ~4 months, Jupiter ~2 years, Saturn ~5 years, Neptune ~29 years
6 mid-way tease (~25-35 s): Earth's number is next… and why the Sun is one of the hardest places to reach
7 Earth's fall with live readouts: crosses Venus's orbit ~day 41, halfway only ~day 53, Mercury's orbit ~day 57 (sunlight ~7× stronger) · 8 last day: Sun ~10 Suns wide a day out, a third of the sky (36°) an hour out
9 BIG REVEAL near the end: about 65 days, hitting at about 616 km/s (≈1.4 million mph) · 10 kicker: that's why NASA says reaching the Sun takes 55× more energy than reaching Mars (you must cancel that sideways speed)
11 honest share line: "Send this to someone who thinks we could just throw our trash into the Sun." · 12 one-word comment: "Your guess: DAYS, MONTHS or YEARS?" · 13 loop line that leads back into the hook.
Rules: Short 61–75 s. am_puck ≈3.4–3.5 words/s; target 190–205 spoken words total. Hook in the first second; something new every 1.5–3 s; no padding; outro ≤1–2 s.
Never overstate; say "about". Do NOT say oceans boil, do NOT say the Moon falls with us, never say "spinning". Keep the thought-experiment framing honest (only Earth stops).
NUMBERS WRITTEN AS WORDS in "say" (e.g. "sixty-seven thousand miles an hour"), no digits/symbols/abbreviations in "say". Kokoro TTS: short sentences, commas for breaths.
OUTPUT: write /home/claude/explorer-man-videos/videos/2026-12-06_fall-into-the-sun/build/lines.json — a JSON list of objects
{"key": id, "say": narration, "screen": HUGE on-screen text (≤ 5 words, digits OK, may use "\n" for a small grey top line + big line), "sub": small caption (≤ 9 words or ""), "pause": seconds after line (0.3–0.4 normal, 0.5–0.6 after hook and reveal, last line 0.15)}.
Required keys in this order (you may add lines with other keys between them, but keep these exact names): hook, falling, stop, day1, ladder, mercury, venus, mars, jupiter, saturn, neptune, tease, earthfall, venuscross, halfway, mercurycross, lastday, lasthour, reveal, speed, nasa, share, ask, loop.
Also write build/script_notes.md: 3 title ideas (≤70 chars), a one-line pinned-comment question, and a self-check table matching every number to facts.md.
