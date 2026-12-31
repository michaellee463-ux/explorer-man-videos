#!/usr/bin/env python3
"""Writes ../copy.md, copy.json and ../script_for_check.md. Every length is counted here."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
T = json.load(open(f'{D}/timeline.json')); A = json.load(open(f'{R}/text_audit.json'))
TITLE = "What the Universe Does in the 60-Second New Year's Eve Ball Drop 🎆🤯"
Q = 'Which one blew your mind? One word 👇'
TAGS = "#shorts #newyearseve #balldrop #universe #space #blackhole #sun #science #newyear #explorerman"
DESC = f"""The New Year's Eve ball takes 60 seconds to drop. The clock in this video runs in real time, and every counter starts the moment the ball starts to move.

WHAT HAPPENS IN THOSE 60 SECONDS
• Light: about 11 million miles (18 million km), 47 times the distance to the Moon
• Your body: about 120 million new red blood cells
• Neutrinos through you: thousands of trillions (at midnight they come up through the Earth, because the Sun is on the other side)
• Babies born worldwide: about 250
• Pulsar PSR J1748-2446ad: almost 43,000 spins (716 a second)
• Black hole J0529-4351: about 200 Earths' worth of gas (we see it as it was 12 billion years ago)
• Exploding stars in the visible universe: around 2,000, a rough estimate
• The Sun: about 2.3 x 10²⁸ joules. Humanity used about 600 to 655 exajoules in 2025 (agencies count differently), so that is enough for 35 to 38 million years at today's rate

TO SCALE: the 60-second clock, the ball's place on its 139 ft pole, the light pulse from Earth to the Moon (real speed, sizes and average distance), the 47 bars, one light per baby (count, not place), Earth beside the Sun, and the pulsar's turns (shown exactly 716 times slower).
ILLUSTRATION: the city, the look of the light beam, blood cells, where each baby light appears, the person and the neutrino streaks, the pulsar, the black hole (it swallows gas, not planets), the galaxies and flashes, and the Sun's surface. Earth and Moon use real NASA maps. Tonight the Moon is still below New York's horizon at midnight, so the light race is about distance, not a line of sight.

WHERE EXPERTS DISAGREE
Nobody counts every supernova: estimates run from about 1 to more than 100 per second. We used 30 to 40. The black hole's feeding rate is known only within a factor of about two, and its mass is debated: the 2024 discovery paper gave about 17 billion Suns, a newer direct measurement gave about 0.8 billion, and a 2026 study treats both as plausible. Neutrino counts depend on body size: "tens of trillions" to "about 100 trillion" every second.

SOURCES
Ball: timessquarenyc.org (New Year's Eve FAQ); secretnyc.co
Moon distance: NASA Science; Royal Museums Greenwich
Red blood cells: OpenStax Anatomy & Physiology 18.3; BioNumbers 102746 (PNAS 2009)
Neutrinos: IceCube Neutrino Observatory; US Department of Energy
Births: UN World Population Prospects 2024 via Our World in Data
Pulsar: Hessels et al. 2006, Science; McGill University
Black hole: ESO release eso2402 (2024); arXiv 2509.13911; arXiv 2609.00278
Supernovae: Phil Plait, Bad Astronomy (BAN 447); Astronomy magazine; IFLScience
Sun: NASA Sun Fact Sheet; OpenStax Astronomy 16.2
World energy: Energy Institute Statistical Review 2026; IEA Global Energy Review 2026

Narration: AI voice. Visuals: 3D animation made for this video.

Watch it with someone tonight.

{TAGS}

{Q}"""
YT = ["shorts", "new years eve", "ball drop", "new year ball drop", "times square ball drop", "new year 2027", "what happens in 60 seconds", "universe", "space facts", "black hole", "pulsar", "neutrinos", "sun energy", "explorer man"]
HOOK = "The New Year's Eve ball takes 60 seconds to drop. In that one minute your body builds about 120 million red blood cells, a star spins almost 43,000 times, and the last number is the craziest."
TT = f"""{TITLE}

{HOOK}

{Q}

▶ More mind-blowing science on YouTube: search "Explorer Man" 🔭

#newyearseve #balldrop #universe #space #blackhole #sun #newyear #sciencetok #learnontiktok #explorerman"""
IG = f"""{TITLE}

{HOOK}

{Q}

▶ Full videos on YouTube: search "Explorer Man" 🔭 (link in bio)

#newyearseve #balldrop #universe #blackhole #sun #newyear #astronomy #science #space #explorerman"""
b = len(DESC.encode()); assert b <= 4900, b; assert len(TITLE) <= 100; assert len(', '.join(YT)) <= 480; assert '<' not in DESC and '>' not in DESC
json.dump(dict(title=TITLE, description=DESC, tags=YT, tiktok=TT, instagram=IG, pinned=Q), open(f'{D}/copy.json', 'w'), ensure_ascii=False, indent=1)
open(f'{R}/copy.md', 'w').write(f"""# Copy: {TITLE}

Short (9:16), Thursday 2026-12-31. YouTube type: short. Lengths counted in code (build/make_copy.py).

## Title ({len(TITLE)} characters)

{TITLE}

## YouTube description ({len(DESC)} characters = {b:,} UTF-8 bytes; limit 5,000 bytes)

{DESC}

## YouTube tags ({len(YT)})

{', '.join(YT)}

## TikTok caption ({len(TT)} characters, limit 2,200)

{TT}

## Instagram caption ({len(IG)} characters, limit 2,200; 10 hashtags)

{IG}

## Pinned comment

{Q}

## Thumbnail

thumbnail.jpg (1080x1920): 60 SECONDS VS THE UNIVERSE · THE LAST NUMBER IS CRAZY · picture: the New Year ball under a black hole (illustration)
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
out += ['', 'Captions repeat the narration word for word. The clock at the top counts real seconds: 1:00 at 2.40 s, 0:00 at 62.40 s.']
open(f'{R}/script_for_check.md', 'w').write('\n'.join(out) + '\n'); print(len(TITLE), b, len(TT), len(IG))
