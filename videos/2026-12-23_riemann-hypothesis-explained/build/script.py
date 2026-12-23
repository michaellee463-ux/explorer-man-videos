"""The narration script. Each line: key, say (written for the ear: numbers as words), pause = silence wanted after it (s).
Run: python3 script.py  -> lines.json + word count. Chapters are marked with 'ch'. Every claim is in ../facts.md."""
import json
S = [
 # ---- 0. hook
 dict(key='hook', ch='A proof no human has read', say="For one hundred sixty-seven years, nobody could prove the most famous guess in mathematics. Then, in November twenty twenty-six, a mathematician working with an AI announced a proof... seventeen million lines long.", pause=0.6),
 dict(key='hook2', say="Computers have checked every line. No human has read it all.", pause=0.6),
 dict(key='tease', say="So, is the Riemann hypothesis finally solved? What did the AI, Claude, actually do? And who gets the million dollar prize? First, here's what it says... in plain English.", pause=0.7),
 # ---- 1. primes
 dict(key='primes', ch='The Riemann hypothesis in plain English', say="It starts with prime numbers: numbers you can only divide by one and themselves. Two, three, five, seven, eleven. Every other whole number is built by multiplying primes together. They're the atoms of arithmetic.", pause=0.45),
 dict(key='random', say="But they show up with no obvious pattern. Two close together... then a long gap. There's no simple formula for the next one.", pause=0.45),
 dict(key='gauss', say="Step back, though, and the chaos smooths out. As a teenager, Gauss noticed that primes thin out at a steady rate. Below one million, there are exactly seventy-eight thousand, four hundred ninety-eight primes. A smooth curve built on his idea predicts that number... to within one hundred thirty.", pause=0.7),
 # ---- 2. Riemann
 dict(key='riemann', ch="Riemann's idea: the zeros", say="In eighteen fifty-nine, Bernhard Riemann found what controls that small error. In one short paper, he tied the primes to a single function: the zeta function.", pause=0.45),
 dict(key='land', say="Picture it as a landscape. At certain special points, its height drops to exactly zero. Those points are called the zeros.", pause=0.45),
 dict(key='waves', say="And here's the magic. Every zero adds one wave to the smooth curve. Add a few waves... then dozens... and the curve bends into the exact staircase of the primes. The zeros are the hidden notes in the music of the primes.", pause=0.55),
 dict(key='hyp', say="Riemann worked out where the first few zeros are. They all sit on one perfectly straight line. And he suspected... every single one does. All infinitely many.", pause=0.5),
 dict(key='plain', say="That's the Riemann hypothesis. In plain English: the primes are spread as evenly as they possibly can be. That smooth estimate never drifts far from the truth.", pause=0.7),
 # ---- 3. evidence, no proof
 dict(key='check', ch='Ten trillion checks, zero proof', say="Since then, computers have checked more than ten trillion zeros. Every one is on the line.", pause=0.4),
 dict(key='never', say="But ten trillion out of infinity... is zero percent. Checking can never finish. Only a proof covers them all.", pause=0.45),
 dict(key='stakes', say="Many results in mathematics begin with the words: if the Riemann hypothesis is true. And since the year two thousand, a proof has been worth one million dollars.", pause=0.7),
 # ---- 4. the announcement
 dict(key='nov20', ch='November 20, 2026: the 17-million-line proof', say="Then came November twentieth, twenty twenty-six. Levent Alpöge, a mathematician at the AI company Anthropic, posted a four page note. It said: I believe I have, working with Claude, discovered a proof of the Riemann hypothesis.", pause=0.5),
 dict(key='lean', say="But the proof wasn't written for people. It was written in Lean, a programming language for mathematics, where software checks every single step. More than seventeen million lines of it.", pause=0.45),
 dict(key='scale', say="Read one line every second, without ever stopping, and you'd need two hundred days.", pause=0.5),
 dict(key='verify', say="So mathematicians did the one thing they could: they ran the checkers. Dozens of people compiled it. Independent programs re-checked every step. About a day later, the groups behind Lean announced they had full confidence... the proof is correct.", pause=0.8),
 # ---- 5. what Claude did
 dict(key='claude1', ch='What Claude actually did', say="So what did Claude actually do? It did not solve this alone. For six weeks, Alpöge guided it, his expertise driving attempt after attempt.", pause=0.4),
 dict(key='claude2', say="Claude suggested ideas, helped turn the argument into Lean code, and checked its own work with that same software, again and again.", pause=0.4),
 dict(key='claude3', say="Alpöge wrote that some key suggestions came from Claude. And near the finish line, in his words... Claude far outpaced me.", pause=0.55),
 dict(key='aug', say="Here's the twist. Just three months earlier, Anthropic reported that Claude had tried this same problem. It tested six hundred fifty ideas. None of them worked.", pause=0.7),
 # ---- 6. the catch
 dict(key='catch', ch='The catch: checked is not understood', say="But there's a catch. Checked is not the same as understood. Does Alpöge understand his own proof? In his words: not yet.", pause=0.5),
 dict(key='how', say="Early write-ups say it borrows a strategy that cracked a simpler cousin of this problem decades ago. But the full argument is still being untangled.", pause=0.45),
 dict(key='shrink', say="Five days later, the proof had been squeezed down to about seventy-six thousand lines of code. And mathematicians are now working to turn it into ideas a human can follow.", pause=0.45),
 dict(key='mit', say="As Andrew Sutherland of MIT put it: we know now that the Riemann hypothesis is true. But an argument other mathematicians can understand? By that standard, he says, we don't have a proof yet. And for some mathematicians, understanding is the whole point.", pause=0.8),
 # ---- 7. verdict
 dict(key='v1', ch='Is it solved? Who gets the $1 million?', say="So, is the Riemann hypothesis solved? Checked by computers: yes. Understood by humans: not yet.", pause=0.5),
 dict(key='prize', say="And the million dollars? So far, nobody gets it. The rules require a published proof, at least two years of waiting, and broad acceptance by mathematicians. The Clay Institute called the announcement a moment of enormous historic significance... and said the road to human understanding will be arduous.", pause=0.7),
 dict(key='share', say="Send this to the smartest person you know, and ask them one question.", pause=0.4),
 dict(key='comment', say="Would you trust a proof that no human has fully read? Yes, or no?", pause=0.6),
 dict(key='outro', say="And if this proof holds, the primes were following Riemann's rule... all along.", pause=0.0),
]
if __name__ == '__main__':
    json.dump(S, open('lines.json', 'w'), indent=1, ensure_ascii=False)
    n = sum(len(s['say'].replace('...', ' ').split()) for s in S)
    print(len(S), 'lines', n, 'words')
