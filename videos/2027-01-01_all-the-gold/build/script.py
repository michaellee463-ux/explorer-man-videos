"""Narration lines. 'pause' = silence between the last audible sample of a line and the first of the next."""
import json
L = [
 dict(key='hook', say="This is all the gold humans have ever mined. Every ring, every coin, every bar in every vault.", pause=.45),
 dict(key='yard', say="On a football field, it would stop at about the twenty-five-yard line, and stand seven stories tall.", pause=.45),
 dict(key='share', say="Split it evenly, and your share is this: a cube smaller than a board game die, worth about three thousand dollars.", pause=.3),
 dict(key='keep', say="Keep it, or sell it?", pause=.45),
 dict(key='tease', say="But we've barely scratched the surface. Literally.", pause=.45),
 dict(key='core', say="When Earth was young and molten, more than ninety-nine percent of its gold sank into the core, eighteen hundred miles under your feet.", pause=.4),
 dict(key='cube', say="Pull it all out, and the cube would be almost twenty-three miles wide, and four times taller than Mount Everest.", pause=.45),
 dict(key='times', say="That's about four billion times more gold than we've ever mined.", pause=.5),
 dict(key='origin', say="But Earth made none of it. Neither did our Sun.", pause=.3738),
 dict(key='crash', say="In twenty seventeen, we watched two dead stars crash into each other, a hundred and thirty million light-years away.", pause=.51),
 dict(key='ball', say="By one careful estimate, that crash forged enough gold to outweigh the whole Earth... at least three times over.", pause=1.05),
 dict(key='older', say="And the gold on your finger is even older: older than the planet you're standing on.", pause=.617),
 dict(key='loop', say="Forged in space, mostly lost to the core, and after thousands of years of digging...", pause=.1),
]
json.dump(L, open('lines.json', 'w'), indent=1, ensure_ascii=False); print(sum(len(l['say'].split()) for l in L), 'words')
