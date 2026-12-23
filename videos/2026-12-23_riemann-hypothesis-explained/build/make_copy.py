"""Writes ../copy.md (title, YouTube description with chapters, tags, TikTok / Instagram captions, pinned comment) and counts every length in code."""
import os, json
import base as B
TITLE = "Riemann Hypothesis SOLVED? 🤯 What Claude AI Actually Did (Plain English)"
Q = "Would you trust a proof that no human has fully read? YES or NO 👇"
chap = "\n".join(f"{int(t // 60)}:{int(t % 60):02d} {c}" for c, t in B.CHAPTERS)
assert B.CHAPTERS[0][1] < 1.0 and all(b[1] - a[1] >= 10 for a, b in zip(B.CHAPTERS[:-1], B.CHAPTERS[1:]))
HASH = "#RiemannHypothesis #Math #Claude #AI #PrimeNumbers #Mathematics #Lean #MillenniumPrize #Science #ExplorerMan"
DESC = f"""A proof 17,374,215 lines long, and no human has read it all. On November 20, 2026, mathematician Levent Alpöge, working with Anthropic's AI Claude, announced a computer-checked proof of the Riemann hypothesis, often called the most famous unsolved problem in mathematics. It had stood for 167 years. Here is what the hypothesis says in plain English, what Claude actually did (and did not do), and why the $1 million prize has NOT been awarded.

THE HONEST STATUS (as of December 23, 2026)
✅ Checked by computer: yes. The proof is written in Lean, a language in which software checks every step. The groups that maintain Lean say they have "full confidence" it is correct, and independent checkers agree.
⏳ Understood by humans: not yet. No mathematician has read the proof through, and Alpöge himself says he does not understand it yet. It has not been published in a journal.
🔒 $1,000,000 Millennium Prize: not awarded. The Clay Mathematics Institute's rules require a published proof, at least two years, and general acceptance by mathematicians.
Claude did not do this alone: a human expert guided it for six weeks.

CHAPTERS
{chap}

KEY NUMBERS
• Primes below 1,000,000: exactly 78,498. The smooth estimate (the logarithmic integral) gives about 78,628: off by about 130.
• Zeros checked by computer: more than 10 trillion, every one on the line. That is still 0% of infinitely many.
• The proof: 17,374,215 lines of Lean in 175,187 files. Reading one line per second, nonstop: 201 days.
• Compact version (November 25): 76,149 lines of code, about 204 times shorter.
• The work: October 6 to November 16, 2026 (six weeks). Posted November 20. Lean's maintainers confirmed it on November 21.
• August 10, 2026: Anthropic reported an earlier attempt by Claude: 650 ideas tested, none worked.

WHAT IS DRAWN TO SCALE
Computed and drawn to scale: the 3D "zeta landscape" (the real Riemann zeta function; height = its size on a compressed scale, gold posts = its zeros), the prime staircase and smooth curve up to 1,000,000, Riemann's formula rebuilt from 1 to 200 pairs of zeros, the error-versus-limit chart, the six-week timeline and the two line-count bars (15,531,759 vs 76,149 lines of code).
Illustrations: the scrolling "code wall" (bars, not the real text), the icons, the workflow loop and the "simpler cousin" diagram. The zeros-checked bars use a logarithmic scale.

WHERE EXPERTS DISAGREE
Some mathematicians say a machine-checked proof settles it ("We know now that the Riemann hypothesis is true": Andrew Sutherland, MIT). Others say a proof nobody understands is not yet a proof in the human sense ("human understanding is the whole point": Dan Margalit). How the proof works is still being worked out; early write-ups say it carries over methods that proved a similar statement for curves over finite fields (Weil, 1940s; Stepanov, 1969). This story is still moving: check the sources below for updates.

SOURCES
Levent Alpöge's note: alpo.ge/remark.pdf
Lean FRO + Mathlib Initiative statement, Nov 21, 2026: leanprover-community.github.io/blog/posts/riemann-hypothesis/
Andrew Sutherland (MIT), verification notes: math.mit.edu/~drew/grh/ and math.mit.edu/~drew/shortgrh/
Michael Rubinstein, verification: mrubinst.github.io/grh-lean-verification/
Compact proof (Luke Sernau, with Claude): github.com/lsernau/grh-lean
Clay Mathematics Institute: statement of Dec 4, 2026 and prize rules, claymath.org
Anthropic research post, Aug 10, 2026: anthropic.com/research/riemann-zeta
Reporting: Quanta Magazine, IEEE Spectrum (Dec 2, 2026), Associated Press, Science News Explores
W. D. Banks, exposition: arxiv.org/abs/2612.09198
Platt & Trudgian (2021): arxiv.org/abs/2004.09765
Prime counts, zeros and every curve were computed for this video (prime sieve, mpmath).

Narration: AI voice. Visuals: Blender and Python, made for this video.

{HASH}

{Q}"""
HOOK = "A proof 17,374,215 lines long, checked by computers, and no human has read it all. Here's what the Riemann hypothesis says in plain English, what Claude really did, and why nobody has won the $1 million prize yet."
TT = f"""{TITLE}

{HOOK}

{Q}

▶ More mind-blowing science on YouTube: search "Explorer Man" 🔭

#riemannhypothesis #math #mathtok #claude #ai #primenumbers #millenniumprize #mathematics #sciencetok #learnontiktok #explorerman"""
IG = f"""{TITLE}

{HOOK}

{Q}

▶ Full videos on YouTube: search "Explorer Man" 🔭 (link in bio)

#riemannhypothesis #math #mathematics #claude #ai #primenumbers #millenniumprize #maths #science #space #explorerman"""
TAGS = ["riemann hypothesis", "riemann hypothesis solved", "riemann hypothesis explained", "riemann hypothesis proof", "claude riemann hypothesis", "claude ai", "prime numbers", "millennium prize problems", "lean proof assistant", "explorer man"]
n_h = len(HASH.split()); assert 8 <= n_h <= 10
assert len(TITLE) <= 100 and len(DESC) <= 5000 and len(TT) < 2200 and len(IG) < 2200 and IG.count('#') <= 20 and '#shorts' not in (TT + IG + DESC).lower()
assert DESC.rstrip().endswith(Q) and sum(len(t) for t in TAGS) + len(TAGS) <= 500
md = f"""# Copy — {TITLE}

Long-form (16:9), Wednesday 2026-12-23. YouTube type: video. Lengths counted in code (build/make_copy.py).

## Title ({len(TITLE)} characters)

{TITLE}

## YouTube description ({len(DESC)} characters, limit 5,000)

{DESC}

## Hashtags ({n_h})

{HASH}

## YouTube tags ({len(TAGS)})

{", ".join(TAGS)}

## TikTok caption ({len(TT)} characters, limit 2,200)

{TT}

## Instagram caption ({len(IG)} characters, limit 2,200; {IG.count('#')} hashtags)

{IG}

## Pinned comment

{Q}

## Thumbnail

thumbnail.jpg (1280x720): RIEMANN HYPOTHESIS · SOLVED? · 17,374,215 LINES · NO HUMAN HAS READ IT ALL · picture: the real zeta function (computed)
"""
open(os.path.join(B.HERE, '..', 'copy.md'), 'w').write(md)
json.dump(dict(title=TITLE, description=DESC, hashtags=HASH, tags=TAGS, tiktok=TT, instagram=IG, pinned=Q), open(os.path.join(B.HERE, 'copy.json'), 'w'), ensure_ascii=False, indent=1)
print('title', len(TITLE), 'desc', len(DESC), 'tiktok', len(TT), 'instagram', len(IG), 'hashtags', n_h); print(chap)
