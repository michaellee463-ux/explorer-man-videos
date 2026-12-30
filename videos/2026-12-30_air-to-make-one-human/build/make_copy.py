#!/usr/bin/env python3
"""Writes ../copy.md and ../script_for_check.md. Every length is counted here, chapter times come from timeline.json."""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
T = json.load(open(f'{D}/timeline.json')); L = json.load(open(f'{D}/lines.json')); A = json.load(open(f'{R}/text_audit.json'))
TITLE = 'How Much AIR Do You Need to Make One HUMAN? 🤯'
Q = 'If a machine built a copy of you out of thin air, would it be you? YES or NO 👇'
CH = []
for l in T['lines']:
    if l['ch']:
        t = 0 if not CH else max(0, l['start'] - .28); CH.append(f"{int(t // 60)}:{int(t % 60):02d} {l['ch']}")
TAGS = '#Science #HumanBody #Physics #Atoms #Chemistry #Air #WhatIf #Space #MindBlown #ExplorerMan'
DESC = f"""97% of your body is oxygen, carbon, hydrogen and nitrogen, and all four are floating in the air around you. So how much air would a machine need to build one human body? Would physics even allow it? We build the machine step by step, and every size comparison is drawn to scale.

THE SHORT ANSWER
• Machine 1 only SORTS the atoms that are already in air: about 75,000 cubic meters, a cube 42 m (139 ft) tall. It gets to 97% and stops, because air has almost no calcium, phosphorus or iron.
• Machine 2 CHANGES atoms into other atoms: then your own weight in air is enough. That is one 16 x 16 ft bedroom, but even a perfect machine would need about 3 x 10¹⁵ joules, about 48 Hiroshima bombs.
• Does physics forbid it? No known law does. Nobody is anywhere close to doing it.

CHAPTERS
{chr(10).join(CH)}

KEY NUMBERS (70 kg / 154 lb person; air at 20 °C / 68 °F, sea level, 50% humidity)
• Nitrogen: 1.8 kg = 2 m³ of air. Oxygen: 43 kg = 156 m³. Hydrogen (from water vapor): 7 kg = about 7,250 m³. Carbon (from CO₂ at 429 ppm): 16 kg = about 75,500 m³. The biggest cube holds enough of all four.
• 75,500 m³ = 30 Olympic pools (50 x 25 x 2 m), or 13 years of breathing at 16 m³ a day. As one cube it is 42 m tall, 92% of the Statue of Liberty's height (46 m without the pedestal).
• People differ: with 13 kg of carbon instead of 16, the cube is about 39 m.
• Machine 2's energy: 10% of your mass is hydrogen, and each hydrogen nucleus is a single free proton. Pulling those protons out of nitrogen and oxygen nuclei costs binding energy, so 70 kg of you weighs about 33.5 g more than the air it was made from. E = mc² turns 33.5 g into about 3 x 10¹⁵ joules (about 48 bombs of 15 kilotons).
• About 7 x 10²⁷ atoms. At IBM's 1989 speed (35 atoms in 22 hours): 36 trillion times the age of the universe.

WHAT IS DRAWN TO SCALE
To scale: the person (1.75 m), the four air cubes, the Statue of Liberty (simplified shape), buildings, pools, bedroom, and the grid of 10,000 molecules of dry air (exact counts).
Illustration: atoms as colored balls (130,000 of them stand for 7 octillion), nuclei, cosmic rays, the IBM surface, the dividing cell, leaf and breath.

WHERE EXPERTS DISAGREE
Whether an atom-for-atom copy of you would BE you is a question for philosophers; physics has no agreed answer. It does say that a perfect copy of an unknown quantum state is impossible (the no-cloning theorem). The cell built from scratch that was announced in July 2026 ("SpudCell") is described in a preprint that is not yet peer reviewed. It needs constant deliveries of food and ribosomes, its own built-in division still has a low yield (the team first divided the cells by pushing them through a filter), and its makers say it is not alive.

SOURCES
Body composition: Emsley 1998 and Bowen 1979 via knowledgedoor.com; Wikipedia, Composition of the human body
Air: noaa.gov/jetstream/atmosphere; CO₂: gml.noaa.gov/ccgg/trends (429.18 ppm, Nov 2026)
Breathing: EPA Exposure Factors Handbook, ch. 6
Calcium and iron: ods.od.nih.gov; phosphorus in DNA: nigms.nih.gov
Statue of Liberty: nps.gov (46.05 m)
Rutherford 1919 and Blackett: cerncourier.com/a/rutherford-transmutation-and-the-proton
Cosmic-ray carbon-14: arxiv.org/abs/1206.6974; carbon-14 in the body: hps.org
Hiroshima, 15 kilotons: osti.gov (Manhattan Project history); isotope masses: NIST
IBM atoms: ibm.com/history/nanotechnology; Wikipedia, IBM (atoms); Nature 344, 524 (1990)
Feynman, "There's Plenty of Room at the Bottom" (1959)
No-cloning theorem: Wootters and Zurek, Nature 299, 802 (1982); Physics Today
SpudCell: manuscript at biotic.org; Quanta Magazine and Science News, July 2026
Exhaled carbon: nrdc.org; plant mass: csun.edu

Narration: AI voice. Visuals: 3D and 2D animation made for this video.

{TAGS}

{Q}"""
YT = ['how much air to make a human', 'human body', 'human body facts', 'what are humans made of', 'atoms in the human body', 'oxygen', 'hydrogen', 'carbon', 'what if', 'explorer man']
HOOK = "97% of your body could be made out of thin air. So I built the machine, to scale: first it needs a cube of air almost as tall as the Statue of Liberty. Then physics gets it down to one bedroom, for the energy of about 48 Hiroshima bombs."
HOOK = HOOK.replace('So I built the machine, to scale: first it needs', 'Build the machine to scale, and it first needs')
TT = f"""{TITLE}

{HOOK}

{Q}

▶ More mind-blowing science on YouTube: search "Explorer Man" 🔭

#science #humanbody #physics #atoms #chemistry #whatif #air #sciencetok #learnontiktok #explorerman"""
IG = f"""{TITLE}

{HOOK}

{Q}

▶ Full videos on YouTube: search "Explorer Man" 🔭 (link in bio)

#humanbody #physics #atoms #chemistry #whatif #air #sciencefacts #science #space #explorerman"""
b = len(DESC.encode()); assert b <= 5000, b; assert len(TITLE) <= 100 and len(TT) < 2200 and len(IG) < 2200 and IG.count('#') <= 20 and '<' not in DESC and '>' not in DESC
thumb = 'thumbnail.jpg (1280x720): MADE OF THIN AIR? · picture: the video\'s own atom human (130,000 balls), half dissolving into air (illustration)'
open(f'{R}/copy.md', 'w').write(f"""# Copy — {TITLE}

Long-form (16:9), Wednesday 2026-12-30. YouTube type: video. Lengths counted in code (build/make_copy.py).

## Title ({len(TITLE)} characters)

{TITLE}

## YouTube description ({len(DESC)} characters = {b:,} UTF-8 bytes; limit 5,000 bytes)

{DESC}

## Hashtags (10)

{TAGS}

## YouTube tags ({len(YT)})

{', '.join(YT)}

## TikTok caption ({len(TT)} characters, limit 2,200)

{TT}

## Instagram caption ({len(IG)} characters, limit 2,200; {IG.count('#')} hashtags)

{IG}

## Pinned comment

{Q}

## Thumbnail

{thumb}
""")
json.dump(dict(title=TITLE, desc=DESC, tags=YT, tiktok=TT, instagram=IG, pinned=Q), open(f'{D}/copy.json', 'w'), ensure_ascii=False, indent=1)
# script + phonemes + every on-screen text
P = open(f'{R}/phonemes.txt').read().splitlines(); ph = {P[i].strip(): P[i + 1].strip() for i in range(0, len(P) - 1, 2)}
S = {l['key']: l for l in L}; run = {}
for f in A:
    for it in f['items']:
        if it['a'] < .5: continue
        r = run.setdefault(it['s'], [])
        if r and f['t'] - r[-1][1] < .35: r[-1][1] = f['t']
        else: r.append([f['t'], f['t']])
o = [f'# Script, pronunciation and on-screen text ({T["total"]:.1f} s)', '', '## Narration (start-end seconds, words, phonemes of the AI voice)', '']
for l in T['lines']:
    say = S[l['key']]['say']; o += [f"**{l['start']:.1f}-{l['end']:.1f}**  {say}", f"  `{ph.get(say, 'MISSING')}`", '']
o += ['## On-screen text (first-last second it can be read; counting numbers are listed with their final value only when they hold)', '']
rows = sorted((r[0], r[1], s) for s, rs in run.items() for r in rs if r[1] - r[0] >= .45)
o += [f'- {a:.1f}-{b:.1f}: {s}' for a, b, s in rows]
open(f'{R}/script_for_check.md', 'w').write('\n'.join(o) + '\n')
print('title', len(TITLE), '| description', len(DESC), 'chars', b, 'bytes | TikTok', len(TT), '| Instagram', len(IG), '| on-screen rows', len(rows), '| missing phonemes', sum('MISSING' in x for x in o))
print('\n'.join(CH))
