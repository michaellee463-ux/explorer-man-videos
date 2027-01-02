#!/usr/bin/env python3
"""Writes ../copy.md, copy.json and ../script_for_check.md. Every length is counted here."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
T = json.load(open(f'{D}/timeline.json')); A = json.load(open(f'{R}/text_audit.json'))
TITLE = "Earth Is CLOSEST to the Sun Right Now… So Why Is It FREEZING? 🥶☀️"
Q = 'Where you live right now: FREEZING or HOT? One word 👇'
TAGS = "#shorts #sun #earth #space #science #seasons #perihelion #winter #sahara #explorerman"
DESC = f"""On January 2, 2027, at about 9:30 PM ET, Earth reaches perihelion: its closest point to the Sun all year, 91.4 million miles away. That is 3.1 million miles closer than on July 5. So why is it winter?

THE SHORT ANSWER
• Distance: being closer makes sunlight only about 7% stronger.
• Tilt: in New York, the low noon Sun (26° high, against 72° in July) spreads the same beam over about twice as much ground, and the day is more than five hours shorter.
• But tilt is not the whole story. In January it is summer in the south, and the whole planet still averages about 7°F (4°C) colder than in July: 53.6°F against 60.4°F (NOAA, 20th-century averages). Most of Earth's land is in the northern half, and land heats up much faster than ocean.

THE BONUS
Closer means faster. Earth moves about 2,200 mph faster than in July, so northern winter lasts about 89.0 days and northern summer about 93.7.

THE TWIST
The date of closest approach drifts by about a day every 58 years. Around 10,000 years ago it fell in northern summer. Summer sunlight over North Africa was about 7% stronger, the monsoon rains moved north, and much of the Sahara turned into grassland with lakes, elephants, giraffes and hippos. In roughly 10,000 years, the closest point will fall in northern summer again.

WHAT SCIENTISTS STILL DEBATE
The orbit is the leading explanation for the green Sahara, but plants, lakes, dust and greenhouse gases also played a part, and how much is still being studied. Nobody can promise that the next one will look the same.

TO SCALE: the 392 Earths in the gap, the 100 steps with the tiny Sun at the end, the angles of the sunbeams, and the orbit (almost a perfect circle; it looks oval because we see it at an angle).
NOT TO SCALE: the Sun and Earth in the opening, the Sun and Earth on the orbit, and the January patch of light, which is nearer the camera and looks wider than its true 2.1 times.
ILLUSTRATION: the snow cover and the light on the opening Earth, the map of the green Sahara with its lakes, and the lake with hippos (an AI-made picture, not a photo).

SOURCES
Date and distances: our own calculation from a standard astronomy ephemeris (ERFA), matching timeanddate.com and EarthSky
Temperatures: NOAA National Centers for Environmental Information; Copernicus Climate Change Service gives the same gap for 2026 (12.95°C in January, 16.90°C in July)
Sunlight, land and ocean: Roy Spencer, NASA Global Hydrology and Climate Center; Introduction to Oceanography, Roger Williams University
Green Sahara: deMenocal & Tierney 2012, Nature Education; Wang et al. 2026, EGUsphere (preprint); Live Science
Maps: NASA Blue Marble (winter snow removed for July)

Narration: AI voice. Visuals: 3D animation made for this video.

Send this to someone who hates winter.

{TAGS}

{Q}"""
YT = ["shorts", "perihelion", "perihelion 2027", "earth closest to the sun", "why is it cold in winter", "why do we have seasons", "seasons", "winter", "earth tilt", "green sahara", "sun", "earth", "space facts", "science", "explorer man"]
HOOK = "Today Earth is 3 million miles closer to the Sun than in July. Tilt explains your winter, but not why the whole planet is colder in January than in July. And the slow drift of this date once helped turn the Sahara green."
TT = f"""{TITLE}

{HOOK}

{Q}

▶ More mind-blowing science on YouTube: search "Explorer Man" 🔭

#sun #winter #space #sciencetok #explorerman"""
IG = f"""{TITLE}

{HOOK}

{Q}

▶ Full videos on YouTube: search "Explorer Man" 🔭 (link in bio)

#sun #winter #space #science #explorerman"""
b = len(DESC.encode()); assert b <= 4900, b; assert len(TITLE) <= 100; assert len(', '.join(YT)) <= 480; assert '<' not in DESC and '>' not in DESC
json.dump(dict(title=TITLE, description=DESC, tags=YT, tiktok=TT, instagram=IG, pinned=Q), open(f'{D}/copy.json', 'w'), ensure_ascii=False, indent=1)
open(f'{R}/copy.md', 'w').write(f"""# Copy: {TITLE}

Short (9:16), Saturday 2027-01-02. YouTube type: short. Lengths counted in code (build/make_copy.py).

## Title ({len(TITLE)} characters)

{TITLE}

## YouTube description ({len(DESC)} characters = {b:,} UTF-8 bytes; limit 5,000 bytes)

{DESC}

## YouTube tags ({len(YT)})

{', '.join(YT)}

## TikTok caption ({len(TT)} characters, limit 2,200; 5 hashtags, the most TikTok allows)

{TT}

## Instagram caption ({len(IG)} characters, limit 2,200; 5 hashtags, the most Instagram allows)

{IG}

## Pinned comment

{Q}

## Thumbnail

thumbnail.jpg (1080x1920): CLOSEST TO THE SUN · SO WHY IS IT FREEZING? · picture: the Sun beside a snowy Earth (not to scale)
""")
P = [l.rstrip('\n') for l in open(f'{R}/phonemes.txt')]
out = [f"# Script, pronunciation and on-screen text ({T['total']:.1f} s)", '', '## Narration (start-end seconds, words)', '']
for l in T['lines']: out.append(f"**{l['start']:.1f}-{l['end']:.1f}**  {l['say']}")
out += ['', '## Phonemes of the AI voice', '', '```'] + P + ['```', '', '## On-screen text (first and last time seen, 10 checks a second; live counters are shown only once with their first and last value)', '']
seen = {}; import re
for fr in A:
    for i in fr['items']:
        if i['a'] < .5 or i['group'] in ('cap', 'clock'): continue
        k = re.sub(r'\d[\d,\.]*', '#', i['s']); n = 0
        while (k, i['group'], n) in seen and fr['t'] - seen[(k, i['group'], n)][1] > .8: n += 1
        s = seen.setdefault((k, i['group'], n), [fr['t'], fr['t'], i['s'], i['s']]); s[1] = fr['t']; s[3] = i['s']
for (k, g, n), (a, z, s0, s1) in sorted(seen.items(), key=lambda q: q[1][0]): out.append(f"- {a:.1f}-{z:.1f} s: {s0}" + (f"  ...  {s1}" if s1 != s0 else ''))
out += ['', 'Captions repeat the narration word for word (numbers as digits). The last sentence, "But for now...", is meant to run into the first one when the Short loops: "On January second, Earth is closer to the Sun..."']
open(f'{R}/script_for_check.md', 'w').write('\n'.join(out) + '\n'); print(len(TITLE), b, len(TT), len(IG))
