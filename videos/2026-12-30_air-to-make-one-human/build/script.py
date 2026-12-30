"""The narration script. Each line: key, say (written for the ear: numbers as words), pause = silence wanted after it (s).
Run: python3 script.py  -> lines.json + word count. Chapters are marked with 'ch'. Every claim is in ../facts.md."""
import json
S = [
 dict(key='hook', ch='Made out of thin air', say="Ninety-seven percent of your body could be made out of thin air. The same atoms are floating around you right now.", pause=0.5),
 dict(key='hook2', say="So how much air would it take to make one human? A room full? A house full? A stadium?", pause=0.55),
 dict(key='tease', say="Let's build the machine and find out. Fair warning: the last three percent is a nightmare. And a working version of this machine already exists. You probably ate something it made today.", pause=0.6),
 dict(key='sorter', ch='Machine 1: sort the air', say="Machine one is a sorter. It can't change atoms. It just pulls the ones it needs out of the air, and stacks them into one person. A hundred fifty-four pounds.", pause=0.45),
 dict(key='nit', say="First, nitrogen. You only need about two kilos, and air is mostly nitrogen. So it takes a cube of air that comes up to your chest.", pause=0.45),
 dict(key='oxy', say="Next, oxygen. Forty-three kilos: more than half of you. Now the cube is almost eighteen feet tall.", pause=0.45),
 dict(key='hyd', say="Hydrogen is harder. In air, it hides in the water vapor. At fifty percent humidity, that takes a cube about six stories tall.", pause=0.5),
 dict(key='carb', ch='The carbon problem', say="And then there's carbon, the backbone of life. You need sixteen kilos. But in the air, carbon hides inside carbon dioxide. And out of every ten thousand molecules of air... only about four are carbon dioxide.", pause=0.55),
 dict(key='cube', say="So to find the carbon for one human, you need this.", pause=1.0),
 dict(key='cube2', say="About seventy-five thousand cubic meters of air. A cube almost as tall as the Statue of Liberty. Thirty Olympic pools. For one person.", pause=0.55),
 dict(key='breath', say="If you had to breathe it all in yourself, it would take about thirteen years.", pause=0.6),
 dict(key='stop', ch='The missing 3 percent', say="So, are we done? Ninety-seven percent of a human. And then... the machine stops.", pause=0.55),
 dict(key='miss', say="Because the last three percent isn't in the air. No calcium: no bones. No phosphorus: no DNA. No iron: your blood can't carry oxygen. Apart from a few specks of dust, air just doesn't have them.", pause=0.6),
 dict(key='alch', ch='Machine 2: change the atoms', say="So we need machine two. Machine two doesn't sort atoms. It changes them.", pause=0.45),
 dict(key='secret', say="Here's the secret. Every atom is made of the same parts. Seven protons? That's nitrogen. Eight? Oxygen. Twenty? Calcium. Change the number of protons, and you change the element.", pause=0.5),
 dict(key='bed', say="And now you don't need a tower of air. You need your own weight in air. And that is... one bedroom.", pause=0.4),
 dict(key='bed2', say="Sixteen feet by sixteen feet. About thirteen hundred times less air.", pause=0.6),
 dict(key='real', say="Is that even real? Yes. In nineteen nineteen, Ernest Rutherford reported that he had broken nitrogen atoms by firing particles at them. What was left behind? Oxygen.", pause=0.45),
 dict(key='cosmic', say="Nature does it too. High above you, cosmic rays turn six or seven kilos of the air's nitrogen into carbon every year. Some of it is inside you right now.", pause=0.55),
 dict(key='bill', say="But here's the bill. You're full of hydrogen, and the core of a hydrogen atom is one single proton. To get that many, the machine has to tear bigger atoms apart.", pause=0.4),
 dict(key='bill2', say="Even a perfect machine would need the energy of about forty-eight Hiroshima bombs. For one person.", pause=0.7),
 dict(key='asm', ch='Does physics allow it?', say="Say you pay it. Now you have to put about seven octillion atoms in the right places. That's a seven with twenty-seven zeros.", pause=0.45),
 dict(key='ibm', say="Can you even move atoms one at a time? Yes. In nineteen eighty-nine, two scientists at IBM spelled three letters with thirty-five atoms. It took twenty-two hours.", pause=0.45),
 dict(key='ibm2', say="At that speed, one human would take thirty-six trillion times the age of the universe.", pause=0.65),
 dict(key='law', say="So does physics forbid it? In nineteen fifty-nine, Richard Feynman gave his answer: the principles of physics, as far as I can see, do not speak against the possibility of maneuvering things atom by atom.", pause=0.5),
 dict(key='clone', say="There is one hard limit. Quantum physics won't let you perfectly copy the unknown state of even one atom. So an exact copy of you is out. But a human? No known law of physics says no.", pause=0.6),
 dict(key='cell', say="We're just nowhere close. In July twenty twenty-six, scientists announced the first cell built from scratch that can grow and divide. It's a huge step. And even they say... it isn't alive.", pause=0.65),
 dict(key='plant', ch='The machine that already exists', say="But I told you this machine already exists. It's called... a plant.", pause=0.5),
 dict(key='plant2', say="A leaf pulls carbon dioxide out of the air, and uses sunlight to turn it into food. You eat the plant, or something that ate the plant. Nearly every carbon atom in your body was once floating in the sky.", pause=0.5),
 dict(key='back', say="And you give it back. In about two months, you breathe out as much carbon as your whole body contains.", pause=0.45),
 dict(key='decay', say="Every second, more than three thousand carbon atoms inside you even turn back into nitrogen: the main ingredient of air.", pause=0.6),
 dict(key='share', say="So send this to someone who's full of hot air. Technically... we all are.", pause=0.45),
 dict(key='ask', say="And tell me: if a machine built a copy of you out of thin air, would it be you? Yes, or no?", pause=0.6),
 dict(key='outro', say="Take a breath. You're not just using the air. You're borrowing it.", pause=0.0),
]
if __name__ == '__main__':
    json.dump(S, open('lines.json', 'w'), indent=1, ensure_ascii=False)
    n = sum(len(s['say'].replace('...', ' ').split()) for s in S)
    print(len(S), 'lines', n, 'words')
