"""Narration lines. 'pause' = silence between the last audible sample of a line and the first of the next."""
import json
L = [
 dict(key='hook', say="On January second, Earth is closer to the Sun than it will be all year. So why are you freezing?", pause=.5),
 dict(key='gap', say="We're three million miles closer than in July. You could fit three hundred and ninety Earths in that gap.", pause=.4),
 dict(key='steps', say="But if July were a hundred steps away, today is still ninety-seven. So the sunlight gets just seven percent stronger.", pause=.45),
 dict(key='tilt', say="Tilt beats that easily. In New York, the low winter Sun smears the same beam over twice as much ground, and the day is over five hours shorter.", pause=.45),
 dict(key='twist', say="Case closed? Not quite. Right now, it's summer down south. Yet average the whole planet, and Earth is still about seven degrees colder in January than in July.", pause=.5),
 dict(key='land', say="Why? In July, the Sun beats down on the half with most of the land, and land heats up fast. In January, it's the ocean's turn, and water warms slowly.", pause=.45),
 dict(key='speed', say="One bonus. Closer means faster, so Earth races through northern winter, and it's almost five days shorter than summer.", pause=.45),
 dict(key='drift', say="But this date is slowly drifting. Ten thousand years ago, Earth came closest in summer. That stronger Sun pulled rain deep into the Sahara, and the desert... turned green.", pause=.5),
 dict(key='lakes', say="Lakes. Grass. Even hippos.", pause=.5),
 dict(key='loop', say="In another ten thousand years, summer gets its turn again. But for now...", pause=.1),
]
json.dump(L, open('lines.json', 'w'), indent=1, ensure_ascii=False); print(sum(len(l['say'].split()) for l in L), 'words')
