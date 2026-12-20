"""Write ../copy.md (title, description with chapters from the timeline, tags, captions)."""
import os
from timeline import TL as T, FPS
HERE = os.path.dirname(os.path.abspath(__file__))
def ts(f): s = int(f / FPS); return f'{s // 60}:{s % 60:02d}'
MERGE = {'The Solar System': None, 'The nearest star': 'The nearest star and the planets'}      # YouTube chapters must be 10 s or longer
ch = []
for f, t in T.chapters:
    if MERGE.get(t, t) is None: continue
    ch.append((f, MERGE.get(t, t)))
for (a, _), (b, _) in zip(ch, ch[1:]): assert b - a >= 10 * FPS, ('chapter too short', a, b)
chapters = '\n'.join(f'{ts(f)} {t}' for f, t in ch)
TITLE = 'Cutting the OMNIVERSE in Half Until the Planck Length ⚔️🌌'
DESC = f"""Take the omniverse (every universe and every multiverse) and cut it in half with a sword. Then cut the half in half. And again. How many cuts until you reach the Planck length, the smallest length today's physics can describe? Make your guess before the sword gets there.

PART 1, THEORY (not measured): nobody knows how big the omniverse is. If it is infinite, half of it is still infinite. So the video starts from one of the biggest sizes ever calculated in physics, a lower limit for our universe alone in one speculative model: more than 10^10^10^122 megaparsecs (Don Page, 2007). Halve that a million times, or a googol times, and it is still written 10^10^10^122. Getting it down takes more than 10^(10^122) cuts, a number with 10^122 digits (everything we can see holds only around 10^80 atoms). On the way: about 10^(10^115) meters, the distance at which an infinite universe, evenly filled with matter, should hold an exact copy of everything we can see, including you (Max Tegmark, 2003). Then Alan Guth's worked example of inflation: the whole universe at least 10^23 times larger than the part we can see. The video starts that stretch 77 cuts above what we can see (2^77 is about 1.5 × 10^23 times its width, the first whole number of cuts past 10^23) and shows all 77.

PART 2, MEASURED, every cut shown and drawn to scale: from the observable universe, about 93 billion light-years across, down to the Planck length, 1.6 × 10^-35 meters.

Chapters:
{chapters}

What was your guess before the answer? Comment your number 👇

SPOILERS, the stops: cut 7 Laniakea, our home supercluster (about 520 million light-years) · 14 the gap to the Andromeda galaxy (2.5 million light-years) · 19 the Milky Way (about 100,000 light-years) · 33 the gap to the nearest star (about 4.2 light-years) · 46 the planets' orbits out to Neptune (9 billion km across) · 58 the Sun · 60 Earth and the Moon, to scale · 65 Earth · 88 you, not even halfway · 106 a red blood cell · 112 a flu virus · 118 DNA · 121 a hydrogen atom · 138 a proton · 156 about the smallest scale any experiment has directly probed (10^-20 m) · 205 the Planck length. So: just 205 cuts from everything we can see down to the Planck length.

How it works: after N cuts the piece is (starting width) ÷ 2^N wide; log2(93 billion light-years ÷ Planck length) ≈ 205.1. Each cut halves the width; the kept half is then re-framed as a square so it stays readable. Each stop is a whole cut at which the object fits inside the piece (at cut 156 the piece itself is about 10^-20 m wide). Every sword cut is on the same frame as its sound.

What is to scale and what is not: in Part 2 each object is drawn at its true size compared with the piece. Positions are realistic where possible (we sit toward one edge of Laniakea and about 26,000 light-years from the Milky Way's center); from the Sun down, objects sit where the cuts close in, only to compare sizes. By definition we are at the exact center of the observable universe; the YOU ARE HERE marker is drawn about 4% left of center so that no cut passes exactly through us. Star and planet dots are markers, and the faint specks behind every picture are decoration, not real stars or galaxies. Part 1 uses sizes from theory, not measurements, and its fast-forwards skip more cuts than could ever be shown. Illustrations (not photos): the omniverse bubbles, the cosmic web, Laniakea, the Milky Way and Andromeda (same drawing), the Sun, the figure, the red blood cell, the virus, the DNA model, the proton (its three quarks and springs are symbolic) and the Planck-scale "foam". The Earth uses NASA's Blue Marble imagery; the hydrogen atom's dots follow the real probability of finding its electron. The Planck length is not proven to be the smallest possible length: it is where today's physics is expected to break down.

Made with Blender. Sound effects only, no narration.

Sources: Don N. Page, JCAP 0701:004 (2007), arXiv:hep-th/0610199 · Max Tegmark, "Parallel Universes" (2003), arXiv:astro-ph/0302131 · Alan Guth, The Inflationary Universe (1997) · Britannica (observable universe) · Tully et al., Nature 513, 71 (2014) (Laniakea) · NASA (Sun, planets, Moon, Milky Way, Andromeda, Proxima Centauri) · National Geographic (Everest) · Britannica, Boston University and BioNumbers (red blood cell, flu virus) · ROTEL Genetics (DNA) · CODATA (Bohr radius, proton radius, Planck length) · CERN and Fermilab (collider limits, Planck length) · Universe Today and Live Science (atoms in the observable universe).

#omniverse #universe #plancklength #multiverse #sizecomparison #space #physics #science #scale #explorerman"""
TAGS = 'omniverse, cutting the omniverse in half, cutting the universe in half, planck length, multiverse, size comparison, scale of the universe, observable universe, quantum physics, explorer man'
PIN = 'What was your guess before the answer? Comment your number 👇'
TIKTOK = """Cutting the OMNIVERSE in Half Until the Planck Length ⚔️🌌

From one of the biggest sizes ever calculated for a universe, the sword needs more than 10^(10^122) cuts just to reach what we can see. From there to the Planck length, where today's physics is expected to break down? Far fewer than you think.

What was your guess? Comment your number 👇

▶ More mind-blowing science on YouTube: search "Explorer Man" 🔭

#omniverse #universe #plancklength #multiverse #sizecomparison #physics #sciencetok #learnontiktok #explorerman"""
INSTA = """Cutting the OMNIVERSE in Half Until the Planck Length ⚔️🌌

From one of the biggest sizes ever calculated for a universe, the sword needs more than 10^(10^122) cuts just to reach what we can see. From there to the Planck length, where today's physics is expected to break down? Far fewer than you think.

What was your guess? Comment your number 👇

▶ Full videos on YouTube: search "Explorer Man" 🔭 (link in bio)

#omniverse #universe #plancklength #multiverse #sizecomparison #physics #space #science #explorerman"""
md = f"""# YouTube title
{TITLE}

Alternates: How Many Times Can You Cut the OMNIVERSE in Half? ⚔️🤯 · A Sword vs. the Omniverse: Cut in Half Until the Planck Length ⚔️🌌

# YouTube description
{DESC}

# Tags
{TAGS}

# Pinned comment
{PIN}

# TikTok caption
{TIKTOK}

# Instagram caption
{INSTA}
"""
open(os.path.join(os.path.dirname(HERE), 'copy.md'), 'w').write(md)
import json
json.dump(dict(title=TITLE, desc=DESC, tags=TAGS, pin=PIN, tiktok=TIKTOK, insta=INSTA, chapters=chapters), open(os.path.join(HERE, 'copy.json'), 'w'))
print(chapters); print('desc chars', len(DESC), 'utf-8 bytes', len(DESC.encode('utf-8')))
assert len(DESC.encode('utf-8')) <= 4950, 'YouTube descriptions hold 5,000 bytes'
