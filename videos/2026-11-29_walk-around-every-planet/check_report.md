# Independent check — walk around every planet (2026-11-29)

Checker: separate Fable 5.2 (max effort) agent that saw only the mp4, thumbnail, phonemes.txt and copy.md, with its own searches and Python.

## Round 1: FAIL, 3 must-fixes
1. Tease frame: Earth drawn 2.4× too big under a still-visible "SIZES TO SCALE" label → fixed (Earth to scale with the Sun, 29 px; old strip hidden).
2. HUD ended Neptune at "3.5 YEARS" vs caption "3.6 YEARS" → fixed (HUD snaps to caption).
3. Earth "40,074 km" → "40,075 km" (2π × equatorial radius); all circumferences aligned to 2πr → fixed.
Nice-to-haves applied: SUN LAP bar no longer races ahead of the km ticker; "ABOUT 11 MONTHS"; "walker not to scale" on Sun view and thumbnail; "0 KM"/"NOW…" overlap; loudness (−15.6 LUFS, −1.4 dBTP).

## Round 2: PASS, no must-fixes
- 65.72 s, 1080×1920.
- Every on-screen number re-verified against ≥2 sources: NASA NSSDC, JPL SSD, HyperPhysics, Space.com, NIST (c), Healthline and Wikipedia (Wikiwand mirror) for walking speed, UN WPP 2024 and WHO for life expectancy.
- Scale checks pass within 10%: inner strip worst −4%, giants strip worst −2.5%, Sun/Jupiter 9.74 (real 9.73), Sun/Earth 108.7 (real 109.1), thumbnail to scale.
- Honesty: the hook is answered truthfully (99.7–99.8 years → "about 100 years"); caveats present (nonstop, equator, no solid ground, if you could stand on it).
- Pronunciation: IPA matches en-US; Uranus LEX fix applied (YOOR-uh-nus).
