# Brief for the script writer (Explorer Man Short, 2026-12-05)
Read: facts.md (this folder) and the "Current playbook" in /home/claude/explorer-man-videos/learnings.md.
Topic: scale model where the Sun–Earth distance (1 AU) = 1 inch, so a light-year ≈ 1 mile (63,241 AU per ly vs 63,360 inches per mile).
Planned beats (you may reorder/improve, but use ONLY numbers in facts.md, never overstate, say "about"):
1 hook (frame 1 already shows: "SUN 1 INCH AWAY → 1 LIGHT-YEAR ≈ 1 MILE"), 2 why: 63,241 vs 63,360 coincidence,
3 Sun = speck ~0.24 mm, Earth ≈ bacterium-sized, 4 Neptune ~2.5 ft, 5 Voyager 1 after ~49 years ≈ 14 ft,
6 mid-way tease (~25-35 s), 7 light crawls 1 inch every ~8 min ≈ 1 mile a year → you could outwalk light (share trigger: "send this to someone who…"),
8 Proxima ~4.2 miles (~1.5 h walk, light 4+ years), 9 Milky Way ~100,000 miles ≈ 4× around Earth, 10 Andromeda ≈ 10× the real Earth–Moon distance,
11 BIG REVEAL near the end: observable universe ≈ 93 billion miles ≈ 1,000× the REAL Earth–Sun distance,
12 one-word comment question (YES/NO style) + seamless loop line that leads back into the hook.
Rules: Short 61–75 s. am_puck speaks ~3.4–3.5 words/s; target 185–205 spoken words total. Hook in the first second; something new every 1.5–3 s;
no padding; outro ≤1–2 s. Honest share line + one one-word comment trigger. Numbers WRITTEN AS WORDS in "say" (e.g. "sixty-three thousand, two hundred forty-one").
Avoid symbols, digits and abbreviations in "say". Kokoro TTS: short sentences, commas for breaths.
OUTPUT: write /home/claude/explorer-man-videos/videos/2026-12-05_light-year-one-mile/build/lines.json — a JSON list of objects
{"key": short_id, "say": narration text, "screen": HUGE on-screen text (≤ 5 words, digits OK, may use "\n" for a small grey top line + big line), "sub": optional small caption (≤ 9 words or ""), "pause": seconds after line (0.3–0.4 normal, 0.5–0.6 after hook and reveal, last line 0.15)}.
Required keys (use exactly these, in this order, you may add more lines with other keys between them): hook, why, sun, earth, neptune, voyager, tease, light, walk, proxima, milkyway, andromeda, reveal, ask, loop.
Also write title ideas (3) and a one-line pinned-comment question to build/script_notes.md, plus a short self-check that every number matches facts.md.
