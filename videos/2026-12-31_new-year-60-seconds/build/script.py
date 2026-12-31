"""Narration lines. 'at' = seconds on the countdown clock (0 = the ball starts to move) for lines pinned to it; the others follow by pause."""
import json
L = [
 dict(key='hook', say="The New Year's ball takes sixty seconds to drop. Watch what the universe does before it lands.", pause=.35),
 dict(key='light', say="In just over one second, its light could already be at the Moon.", pause=.35),
 dict(key='light2', say="And by zero? Forty-seven times farther.", pause=.4),
 dict(key='blood', say="Meanwhile, your body builds about a hundred and twenty million new red blood cells.", pause=.4),
 dict(key='ghost', say="And thousands of trillions of ghost particles, called neutrinos, fly straight through you. You feel nothing.", pause=.4),
 dict(key='baby', say="Around the world, about two hundred and fifty babies are born.", pause=.35),
 dict(key='tease', say="Keep watching that clock. The craziest number comes last.", pause=.4),
 dict(key='spin', say="A star no more than twenty miles wide spins almost forty-three thousand times.", pause=.4),
 dict(key='hole', say="One monster black hole swallows about two hundred Earths' worth of gas. And we're seeing it as it was twelve billion years ago.", pause=.4),
 dict(key='nova', say="And by our best rough estimate, around two thousand stars explode. The universe has fireworks too.", pause=.45),
 dict(key='sun', say="But the winner is the star you see every day. In these sixty seconds, our Sun gives off enough energy to power all of humanity...", pause=.3),
 dict(key='sun2', say="for more than thirty-five million years.", pause=.5),
 dict(key='c3', say="Three.", pause=.2), dict(key='c2', say="Two.", pause=.2), dict(key='c1', say="One.", pause=.2),
 dict(key='zero', say="Happy New Year!", pause=.5),
 dict(key='ask', say="Which one blew your mind? And look: the next sixty seconds already started.", pause=.2),
]
json.dump(L, open('lines.json', 'w'), indent=1, ensure_ascii=False); print(sum(len(l['say'].split()) for l in L), 'words')
