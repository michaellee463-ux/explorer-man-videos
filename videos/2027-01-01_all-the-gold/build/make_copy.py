#!/usr/bin/env python3
"""Writes ../copy.md, copy.json and ../script_for_check.md. Every length is counted here."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
T = json.load(open(f'{D}/timeline.json')); A = json.load(open(f'{R}/text_audit.json'))
TITLE = "All the Gold EVER Mined Fits in This Cube 🤯 How Much Gold Is in the World?"
Q = 'Your share is worth about $3,000. KEEP or SELL? One word 👇'
TAGS = "#shorts #gold #space #science #earth #universe #neutronstar #goldprice #mounteverest #explorerman"
DESC = f"""How much gold is in the world? Melt everything humans have ever mined into one cube and it is about 74 feet (22.6 m) on each side. On a football field it stops at about the 25-yard line. And that is almost nothing compared with what we can't reach.

FOUR SIZES OF GOLD
• Your share: about 27 grams, a cube 0.44 in (1.1 cm) wide, worth about $3,000 (gold at $3,597 a troy ounce on December 31, 2026; 8.34 billion people)
• All gold ever mined: about 224,000 tonnes by the end of September 2026
• Earth's core: about half a gram of gold in every ton of iron. Together that is a cube almost 23 miles (37 km) wide, about 4 billion times more than we have mined
• One star crash (GW170817, seen on August 17, 2017): by one careful estimate, 3 to 13 times Earth's mass in gold

TO SCALE: the 74 ft cube on the football field, the people and seven floors; the small cube and a standard 16 mm die; the depths inside Earth; Mount Everest (real elevation data) and the core cube behind it, standing at sea level; the gold ball (3 Earth masses) and the three Earths. The ball is drawn as wide as we calculate its own gravity would squeeze it: about 5,300 miles (8,600 km).
ILLUSTRATION: the stadium, city and grass, the glow inside Earth and the falling gold drops, the star crash and its colors, the Sun's surface, and the giant ring in front of Earth. Earth uses real NASA maps.

WHICH GOLD WE DIG
Nobody can dig in the core. The gold we mine comes from the tiny share outside it. Much of that share may have arrived later, with meteorites, and a little may have leaked up from the core; scientists still debate both. And the 2017 crash did not make our gold: older events did, before Earth formed.

WHERE SCIENTISTS DISAGREE
Nobody has sampled the core. Its gold is worked out from meteorites and deep rocks (481 ± 182 parts per billion), so the cube could be 19 to 25 miles wide. Estimates of the core's share of all gold run from 98% to more than 99.999%. Gold was never seen directly in the light of the 2017 crash either: the amount is calculated. One careful study says 3 to 13 Earth masses. An early press estimate (10 Earth masses of gold and platinum together) works out to roughly 1 to 3 of gold. Another says about 200. Star crashes may not explain all the gold: some models also need rare exploding stars, and giant flares of magnetars may have added some. About 6% of our Solar System's gold formed slowly inside older, dying stars. The mined total is also an estimate.

SOURCES
Mined gold: World Gold Council (above-ground stocks; March 2026 Q&A); EarthDate ED 490
Gold price: Comex February futures, closing price of December 31, 2026 (El Fondo)
Population: German Foundation for World Population (DSW)
Core: Wang, Lineweaver & Ireland 2018, Icarus; McDonough, Treatise on Geochemistry; University of Göttingen 2025, Nature; University of Bristol 2011, Nature
Star crash: LIGO Caltech; Côté et al. 2018, The Astrophysical Journal; UC Berkeley; Space.com
Older gold: Bisterzo et al. 2014, The Astrophysical Journal
Earth: NASA. Mount Everest: China and Nepal survey, 2020
Oldest worked gold: Varna, Bulgaria, up to 6,600 years old (Live Science)

Gold here means its metal value, not jewelry prices. This is science, not investment advice.

Narration: AI voice. Visuals: 3D animation made for this video.

Send this to someone wearing gold right now.

{TAGS}

{Q}"""
YT = ["shorts", "how much gold is in the world", "all the gold in the world", "gold", "gold cube", "gold price", "gold in earth's core", "where does gold come from", "neutron star collision", "mount everest", "size comparison", "space facts", "science", "explorer man"]
HOOK = "All the gold humans have ever mined would stop at about the 25-yard line of a football field. The gold under your feet would tower over Mount Everest."
TT = f"""{TITLE}

{HOOK}

{Q}

▶ More mind-blowing science on YouTube: search "Explorer Man" 🔭

#gold #space #earth #sciencetok #explorerman"""
IG = f"""{TITLE}

{HOOK}

{Q}

▶ Full videos on YouTube: search "Explorer Man" 🔭 (link in bio)

#gold #space #earth #science #explorerman"""
b = len(DESC.encode()); assert b <= 4900, b; assert len(TITLE) <= 100; assert len(', '.join(YT)) <= 480; assert '<' not in DESC and '>' not in DESC
json.dump(dict(title=TITLE, description=DESC, tags=YT, tiktok=TT, instagram=IG, pinned=Q), open(f'{D}/copy.json', 'w'), ensure_ascii=False, indent=1)
open(f'{R}/copy.md', 'w').write(f"""# Copy: {TITLE}

Short (9:16), Friday 2027-01-01. YouTube type: short. Lengths counted in code (build/make_copy.py).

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

thumbnail.jpg (1080x1920): ALL THE GOLD EVER MINED · YOU · YOUR SHARE? · picture: the 74 ft cube on a football field with people at its foot (to scale)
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
out += ['', 'Captions repeat the narration word for word (numbers as digits). The last sentence, "and after thousands of years of digging...", is meant to run into the first one when the Short loops: "This is all the gold humans have ever mined."']
open(f'{R}/script_for_check.md', 'w').write('\n'.join(out) + '\n'); print(len(TITLE), b, len(TT), len(IG))
