"""The narration script. Each line: key, say (written for the ear: numbers as words), pause = silence wanted after it (s).
Run: python3 script.py  -> lines.json + word count. Chapters are marked with 'ch'."""
import json
S = [
 # ---- 0. hook
 dict(key='hook', ch='Is time travel possible?', say="Is time travel possible? Into the future... yes. It's already been done.", pause=0.55),
 dict(key='tease', say="Into the past? Einstein's equations don't forbid it. But there's a catch that changes everything.", pause=0.5),
 dict(key='intro', say="Here's every way to travel through time, from proven... to maybe impossible.", pause=0.7),
 # ---- 1. the rule
 dict(key='rule', ch='Why your head ages faster than your feet', say="Start with what Einstein discovered. Time doesn't tick at the same rate for everyone. Right now, your head is aging faster than your feet.", pause=0.5),
 dict(key='two', say="Two things slow a clock: speed, and gravity. And today's best atomic clocks can measure the difference across a single millimeter of height.", pause=0.45),
 dict(key='jets', say="In nineteen seventy-one, physicists flew atomic clocks around the world on passenger jets. The clocks that flew east came home fifty-nine billionths of a second behind.", pause=0.45),
 dict(key='gps', say="Your phone depends on this. GPS satellite clocks run thirty-eight millionths of a second fast, every day. Uncorrected, the system's distance measurements would drift by about eleven kilometers a day.", pause=0.7),
 # ---- 2. the future ladder
 dict(key='howfar', ch='How far into the future can you go?', say="So how far into the future can you actually go?", pause=0.4),
 dict(key='iss', say="Astronauts on the space station move at about five miles every second. Six months up there puts you about five thousandths of a second into the future.", pause=0.45),
 dict(key='record', say="The record holder, cosmonaut Oleg Kononenko, has spent one thousand one hundred eleven days in orbit. That makes him history's greatest time traveler... by about three hundredths of a second.", pause=0.5),
 dict(key='tease2', say="That's tiny. But the faster you go, the bigger the jump. And the top of this ladder... is millions of years.", pause=0.5),
 dict(key='lhc', say="At the Large Hadron Collider, protons reach ninety-nine point nine nine nine nine nine nine percent of the speed of light. One second for them... is about two hours for us.", pause=0.45),
 dict(key='ship', say="Now imagine a ship that keeps accelerating at one g, the same push you feel standing on Earth. You could reach the Andromeda galaxy in less than thirty years of your own life.", pause=0.5),
 dict(key='reveal', say="But on Earth... two and a half million years would have passed.", pause=0.75),
 dict(key='bh', say="Gravity does it too. Near a black hole, time itself runs slow. In twenty eighteen, astronomers watched a star swing past the giant black hole at the center of our galaxy... and its light was stretched, just as Einstein predicted.", pause=0.5),
 dict(key='fverdict', say="So the future is settled. It's proven. But it's a one-way trip.", pause=0.8),
 # ---- 3. the past
 dict(key='back', ch='Can you go back?', say="Which brings us to the hard part... going back.", pause=0.5),
 dict(key='godel', say="In nineteen forty-nine, the mathematician Kurt Gödel found that Einstein's equations allow paths through spacetime that loop back into their own past.", pause=0.5),
 dict(key='worm', ch='The wormhole time machine', say="The most famous design is a wormhole, a tunnel between two points in space and time. In nineteen eighty-eight, Kip Thorne and his colleagues showed how one could become a time machine.", pause=0.45),
 dict(key='recipe', say="Take one mouth on a round trip at nearly light speed. Like our astronaut, it comes home younger. Now the two mouths are out of sync... step into one, and you walk out of the other in the past.", pause=0.55),
 dict(key='catch1', say="The first catch: to hold a wormhole open, you need negative energy. Quantum physics does allow it... but the same laws that allow it also seem to strictly limit it.", pause=0.5),
 dict(key='catch2', ch='The catch that changes everything', say="The second catch changes everything. A wormhole time machine could never take you back to before it was first built. So, no dinosaurs. And maybe that's why we've never met a tourist from the future: nobody has built the first machine.", pause=0.6),
 dict(key='others', ch='Cylinders, cosmic strings and warp drives', say="Other designs are even harder. One needs a spinning cylinder that's infinitely long. Another needs cosmic strings, which have never been detected. And a faster than light warp drive needs negative energy too. A twenty twenty-four design avoids it... but only by staying slower than light.", pause=0.55),
 dict(key='hawking', ch="Hawking's party and the paradoxes", say="Stephen Hawking suspected the universe forbids all of this. He called it chronology protection: just as a time machine forms, a surge of energy would destroy it.", pause=0.45),
 dict(key='party', say="In two thousand nine, he even threw a party for time travelers... and sent out the invitations afterward. Nobody came.", pause=0.6),
 dict(key='paradox', say="And paradoxes? Like stopping your own grandparents from ever meeting? The math suggests the universe wouldn't let you. When physicists tested it with a billiard ball sent back to knock itself off course, they kept finding consistent outcomes: a glancing blow that still sends the ball into the wormhole.", pause=0.45),
 dict(key='memory', say="A recent study goes further: on a true time loop, everything has to reset by the end... including your memories of the trip.", pause=0.5),
 dict(key='open', say="And physicists are still arguing. In October, a new paper, not yet peer reviewed, claimed to prove that whole families of solutions to Einstein's equations can never contain a time loop. But nobody has proven that for our universe. That will take a theory of quantum gravity... and we don't have one yet.", pause=0.8),
 # ---- 4. verdict
 dict(key='v1', ch='The verdict', say="So, is time travel possible? Into the future: yes. It's proven, it's measured, and it's running in your pocket right now.", pause=0.5),
 dict(key='v2', say="Into the past: no known law forbids it. But every design we've looked at needs something no one has ever found. And nobody knows if nature allows it.", pause=0.7),
 dict(key='share', say="Send this to someone who says time travel is impossible. They're doing it right now.", pause=0.5),
 dict(key='comment', say="And if you could only go one way: future, or past? One word.", pause=0.6),
 dict(key='outro', say="Oh, and you just traveled almost five minutes into the future. The slow way.", pause=0.0),
]
if __name__ == '__main__':
    json.dump(S, open('lines.json', 'w'), indent=1, ensure_ascii=False)
    n = sum(len(s['say'].replace('...', ' ').split()) for s in S)
    print(len(S), 'lines', n, 'words')
