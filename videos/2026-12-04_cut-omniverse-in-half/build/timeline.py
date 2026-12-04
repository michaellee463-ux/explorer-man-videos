"""Frame-exact timeline for 'Cutting the OMNIVERSE in Half Until the Planck Length' (long-form, 1920x1080, 30 fps).
The renderer and the sound design both import this file, so every sword cut lands on the same frame as its sound.
A cut has a CONTACT frame F: the frame on which the blade first bites into the piece (and on which its sound starts)."""
import math
from geom import FPS

LY = 9.4607304725808e15; AU = 1.495978707e11
U = 93e9 * LY                      # observable universe, diameter
PL = 1.616255e-35                  # Planck length
TOTAL_CUTS = math.log2(U / PL)     # 205.08
NT = 77                            # theory cuts from 'at least 10^23 times wider' (Guth) down to the observable universe
WT = U * 2 ** NT                   # width at the start of the last theory stretch (1.4e34 ly)

# cut tempos: interval to the next contact, slice length (frames the blade is inside the piece), split/zoom length
TEMPO = {'slow': (30, 3, 16), 'slow2': (22, 3, 14), 'med': (12, 3, 8), 'fast': (6, 2, 4), 'vfast': (3, 1, 2)}

# ---------------------------------------------------------------- which half is kept (bit 0 = left, 1 = right)
# The focus (the point every later object is centred on) sits at f = 0.b(n+1)b(n+2)... of the piece after n cuts, so the
# bits are chosen backwards from where we want the focus: about 5/12 at a 'hero' stop (pattern 0,1,1,0,1,0,1...) so the
# next cut passes almost through the middle of the object, and 1/3 <-> 2/3 otherwise.
HEROES = [7, 14, 19, 33, 46, 58, 60, 65, 88, 106, 112, 118, 121, 138, 156]
SLICED = [h for h in HEROES if h != 88]      # the person is never sliced: at cut 88 the focus stays a third of the way across
def _bits():
    b = {}
    n = 1
    b[1], b[2], b[3], b[4] = 0, 1, 1, 1          # f0 = 0.0111 0101.. = 11/24: the first cut passes 4% from 'us'
    n = 5; nxt = 0
    while n <= 260:
        b[n] = nxt; nxt ^= 1; n += 1
    for m in SLICED:
        b[m + 1], b[m + 2], b[m + 3] = 0, 1, 1
        k = m + 4; nxt = 0
        while k <= 260 and not any(k in (h + 1, h + 2, h + 3) for h in SLICED if h > m):
            b[k] = nxt; nxt ^= 1; k += 1
    return b
BITS = _bits()
def focus(n):
    """Focus position (0..1 across the piece) after n measured cuts."""
    return sum(BITS[n + i] * 2.0 ** -i for i in range(1, 50))
TBITS = {k: (k % 2) for k in range(1, NT + 1)}; TBITS[NT] = 0; TBITS[NT - 1] = 1
def tfocus(k):
    """Focus (the centre of the observable universe) after k theory cuts: ends exactly in the middle at k = 77."""
    return sum(TBITS[k + i] * 2.0 ** -i for i in range(1, NT - k + 1)) + 0.5 * 2.0 ** -(NT - k)


class Timeline:
    def __init__(self):
        self.f = 0
        self.cuts = []       # dict(F, kind, iv, sl, tl, a=(zone, idx), b=(zone, idx), keep, label)
        self.caps = []       # (f0, f1, text)
        self.huds = []       # (f, dict)   theory read-out panels / measured mode switches
        self.morphs = []     # dict(F, n, a, b, style)
        self.sfx = []        # (f, name, params)
        self.marks = {}      # name -> frame
        self.ff = []         # (f0, f1) fast-forward badges
        self.chapters = []   # (f, title)
        self.state = ('omni', 0)
        self.state_keys = [(0, ('omni', 0))]   # (frame from which the piece rests in this state, state)

    def s(self, sec): return int(round(sec * FPS))
    def wait(self, sec): self.f += self.s(sec)
    def cap(self, text, dur, at=None):
        f0 = self.f if at is None else at
        self.caps.append((f0, f0 + self.s(dur) - 3, text))
    def hud(self, **kw): self.huds.append((self.f, kw))
    def mark(self, name): self.marks[name] = self.f
    def fx(self, name, off=0, **kw): self.sfx.append((self.f + off, name, kw))
    def chapter(self, title): self.chapters.append((self.f, title))

    def next_state(self):
        z, i = self.state
        return (z, i + 1)

    def cut(self, kind, n=1, iv=None):
        for _ in range(n):
            ivl, sl, tl = TEMPO[kind]
            if iv: ivl = iv
            a = self.state; b = self.next_state(); z, i = b
            if z == 'meas': keep = BITS[i]
            elif z == 'guth': keep = TBITS[i]
            else: keep = i % 2
            self.cuts.append(dict(F=self.f, kind=kind, iv=ivl, sl=sl, tl=min(tl, ivl - sl), a=a, b=b, keep=keep))
            self.state = b; self.state_keys.append((self.f + sl + min(tl, ivl - sl), b))
            self.f += ivl

    def morph(self, to_state, sec, style='zoom'):
        n = self.s(sec)
        self.morphs.append(dict(F=self.f, n=n, a=self.state, b=to_state, style=style))
        self.state = to_state; self.state_keys.append((self.f + n, to_state)); self.f += n


def build():
    T = Timeline()
    # ================================================================= HOOK (frame 0: the blade is already half-way through)
    T.chapter('The omniverse')
    T.mark('hook0'); T.fx('hook')
    T.hud(mode='hook')
    T.f = 36                                   # the frozen blade finishes its first cut
    T.cuts.append(dict(F=36, kind='hook', iv=84, sl=2, tl=26, a=('omni', 0), b=('omni', 1), keep=1))
    T.state = ('omni', 1); T.state_keys.append((36 + 2 + 26, ('omni', 1)))
    T.f = 120
    T.mark('hook1')
    # ================================================================= ACT 1: the omniverse (theory)
    T.hud(mode='theory', title='THE OMNIVERSE', value='?', vsize=230, sub=['every universe + every multiverse', 'an idea, not a measurement'], cuts=None, tag='THEORY ZONE · NOT MEASURED')
    T.cap('The *OMNIVERSE*: every universe… every multiverse… everything.', 3.8); T.wait(3.8)
    T.hud(mode='theory', title='THE OMNIVERSE', value='∞ ?', vsize=210, sub=['nobody knows its size', 'it may go on forever'], cuts=None, tag='THEORY ZONE · NOT MEASURED')
    T.cap('How wide is it? Nobody knows. It might be *infinite*.', 3.4); T.wait(3.4)
    c0 = T.f
    T.cap('Cut infinity in half… and you still have *infinity*.', 3.8)
    T.wait(0.5); T.cut('slow'); T.hud(mode='theory', title='THE OMNIVERSE', value='∞ ÷ 2 = ∞', vsize=118, sub=['half of forever is still forever'], cuts=None, tag='THEORY ZONE · NOT MEASURED')
    T.f = c0 + T.s(3.8)
    c0 = T.f
    T.cap('Keep cutting. It never gets any smaller.', 3.2)
    T.wait(0.3); T.cut('med', 3, iv=20)
    T.f = c0 + T.s(3.2)
    T.cap('So start with one of the *biggest sizes* ever calculated in physics…', 3.8); T.wait(3.8)
    T.chapter('Too big to write down')
    T.fx('boom', gain=0.6); T.fx('bell', f0=392.0)
    T.hud(mode='theory', title='OUR UNIVERSE ALONE (lower limit)', value='10^{10^{10^{122}}}', vsize=150, unit='megaparsecs',
          sub=['Don Page, 2007 · one speculative model', 'the omniverse can’t be smaller than a universe inside it'], cuts='0', tag='THEORY ZONE · NOT MEASURED')
    T.cap('…for our universe *alone*: more than 10^{10^{10^{122}}} megaparsecs.', 5.4)
    T.morph(('page', 0), 1.3); T.wait(5.4 - 1.3)                # the picture dives into one universe as the number appears
    c0 = T.f
    T.cap('Cut it in half. It is *STILL* 10^{10^{10^{122}}}.', 3.8)
    T.wait(0.5); T.cut('slow')
    T.hud(mode='theory', title='OUR UNIVERSE ALONE (lower limit)', value='10^{10^{10^{122}}}', vsize=150, unit='megaparsecs · still',
          sub=['halving it changes nothing you can write down'], cuts='1', tag='THEORY ZONE · NOT MEASURED')
    T.f = c0 + T.s(3.8)
    c0 = T.f; T.ff.append((T.f + 6, T.f + T.s(6.6) - 6))
    T.cap('A *million* cuts later: still 10^{10^{10^{122}}}.', 3.3)
    T.hud(mode='theory', title='OUR UNIVERSE ALONE (lower limit)', value='10^{10^{10^{122}}}', vsize=150, unit='megaparsecs · still',
          sub=['halving it changes nothing you can write down'], cuts='1,000,000', tag='THEORY ZONE · NOT MEASURED')
    T.wait(0.2); T.cut('vfast', 30)
    T.f = c0 + T.s(3.3)
    c0 = T.f
    T.cap('A *GOOGOL* cuts later (10^{100}): it has not budged.', 3.3)
    T.hud(mode='theory', title='OUR UNIVERSE ALONE (lower limit)', value='10^{10^{10^{122}}}', vsize=150, unit='megaparsecs · still',
          sub=['halving it changes nothing you can write down'], cuts='10^{100}  (a googol)', tag='THEORY ZONE · NOT MEASURED')
    T.wait(0.1); T.cut('vfast', 30)
    T.f = c0 + T.s(3.3)
    T.hud(mode='theory', title='CUTS TO THE NEXT STOP', value='> 10^{10^{122}}', vsize=150, unit='cuts',
          sub=['that count has 10^{122} digits', 'atoms in everything we can see: around 10^{80}'], cuts=None, tag='THEORY ZONE · NOT MEASURED')
    T.fx('boom', gain=0.5)
    c0 = T.f                                                      # the sword keeps cutting at a steady beat while the numbers sink in
    T.cap('Reaching the next stop takes more than 10^{10^{122}} cuts.', 4.2)
    T.cap('That count has 10^{122} *digits*. Everything we can see holds only around 10^{80} atoms.', 5.2, at=c0 + T.s(4.2))
    T.cap('One cut every second since the Big Bang? About 4 × 10^{17}. *Not even close.*', 4.6, at=c0 + T.s(9.4))
    T.wait(0.7); T.cut('med', 26, iv=15)
    T.f = c0 + T.s(14.0)
    c0 = T.f; T.ff.append((T.f + 4, T.f + T.s(2.9) - 4))
    T.cap('So… fast forward.', 2.9)
    T.wait(0.2); T.cut('vfast', 26)
    T.f = c0 + T.s(2.9)
    # ---- Tegmark's distance
    T.chapter('A copy of you')
    T.morph(('teg', 0), 0.5, style='fade')
    T.hud(mode='theory', title='IF SPACE IS INFINITE', value='10^{10^{115}}', vsize=170, unit='meters',
          sub=['Max Tegmark, 2003 · a thought experiment', 'the distance to an identical copy of everything we can see'], cuts=None, tag='THEORY ZONE · NOT MEASURED')
    T.fx('boom', gain=0.6); T.fx('bell', f0=440.0)
    T.cap('Next stop: 10^{10^{115}} meters. Far enough to hold an *exact copy* of everything we can see…', 5.4); T.wait(5.4)
    T.cap('…including an exact copy of *YOU*. (If space is infinite and evenly filled with matter.)', 4.0); T.wait(4.0)
    c0 = T.f; T.ff.append((T.f + T.s(1.2), T.f + T.s(4.2) - 4))
    T.hud(mode='theory', title='CUTS TO THE NEXT STOP', value='≈ 3 × 10^{115}', vsize=128, unit='cuts',
          sub=['a 3 followed by 115 zeros'], cuts=None, tag='THEORY ZONE · NOT MEASURED')
    T.cap('From here: about 3 × 10^{115} more cuts. Fast forward again.', 4.2)
    T.wait(1.3); T.cut('vfast', 28)
    T.f = c0 + T.s(4.2)
    # ---- inflation minimum: from here every cut is real
    T.chapter('Our whole universe')
    T.morph(('guth', 0), 0.5, style='fade')
    T.hud(mode='guth', tag='THEORY ZONE · NOT MEASURED')
    T.fx('boom', gain=0.6); T.fx('bell', f0=493.88)
    T.cap('One inflation estimate: our *whole* universe is at least 10^{23} times wider than the part we can see.', 5.4); T.wait(5.4)
    T.cap('If this piece were as wide as Neptune’s orbit, everything we can see would be *smaller than an atom*.', 5.2); T.wait(5.2)
    T.cap('From here, *every single cut* is shown. 77 to go.', 3.4); T.wait(3.4)
    c0 = T.f
    T.cap('Cut. Cut. Cut…', 2.2)
    T.cut('med', 3)
    T.cap('Still far bigger than everything we can see…', 5.4, at=T.f + 12)
    T.cut('vfast', 56)
    T.cut('fast', 10)
    T.cap('There. That dot is *everything we can see*.', 4.6, at=T.f - 12)
    T.cut('med', 5); T.cut('slow2', 3)
    T.wait(0.2)
    # ================================================================= landing: the observable universe
    T.chapter('The observable universe')
    T.mark('landing'); T.fx('boom', gain=0.9); T.fx('bell', f0=523.25)
    T.morph(('meas', 0), 0.5, style='fade')
    T.hud(mode='meas')
    T.cap('*THE OBSERVABLE UNIVERSE*: 93 billion light-years across.', 4.2); T.wait(4.2 - 0.5)
    T.cap('From here on, every size is real… and *drawn to scale*.', 3.8); T.wait(3.8)
    T.cap('How many more cuts to the smallest length physics can describe? *Guess now.*', 4.2); T.wait(4.2)
    # ================================================================= ACT 2: 205 measured cuts
    def run(to, pattern):
        """Cut until the measured count reaches 'to' using a tempo pattern like 'M2 F* M2' (* = fill)."""
        need = to - T.state[1]; toks = pattern.split(); fixed = sum(int(t[1:]) for t in toks if t[1:] != '*')
        for t in toks:
            k = need - fixed if t[1:] == '*' else int(t[1:])
            T.cut({'S': 'slow', 'M': 'med', 'F': 'fast', 'V': 'vfast'}[t[0]], k)
    def hold(text, dur, boom=True, bell=523.25):
        if boom: T.fx('boom', gain=0.55); T.fx('bell', f0=bell, gain=0.16)
        T.cap(text, dur); T.wait(dur)
    c0 = T.f
    T.cap('*CUT 1*: 46.5 billion light-years.', 3.0); T.wait(0.4); run(1, 'S1'); T.f = max(T.f, c0 + T.s(3.0))
    c0 = T.f
    T.cap('Every cut throws away half of what is left.', 3.4); run(7, 'S1 M5')
    T.chapter('Laniakea')
    hold('*CUT 7*: our home supercluster, *LANIAKEA*. About 520 million light-years, ~100,000 galaxies.', 5.0)
    T.wait(0.2); run(8, 'S1'); T.cap('Keep cutting…', 1.6, at=T.f - 8); run(14, 'M2 F*')
    hold('*CUT 14*: the gap to the Andromeda galaxy. 2.5 million light-years.', 4.0, bell=587.33)
    T.wait(0.2); run(15, 'S1'); run(19, 'M4')
    T.chapter('The Milky Way')
    hold('*CUT 19*: *THE MILKY WAY*. About 100,000 light-years across.', 4.0)
    T.cap('19 cuts ago, this was everything we can see.', 3.4); T.wait(3.4)
    T.wait(0.2); run(20, 'S1'); T.cap('Deeper into our galaxy…', 3.6, at=T.f - 6); run(33, 'M2 F* M2')
    T.chapter('The nearest star')
    hold('*CUT 33*: the nearest star is about *4.2 light-years* away. Almost nothing in between.', 4.6, bell=587.33)
    T.wait(0.2); run(34, 'S1'); run(46, 'M2 F* M2')
    T.chapter('The Solar System')
    hold('*CUT 46*: every planet’s orbit fits inside. Neptune’s is 9 billion km across.', 4.6)
    T.wait(0.2); run(47, 'S1'); run(58, 'M2 F* M2')
    T.chapter('The Sun and Earth')
    hold('*CUT 58*: *THE SUN*. 1.39 million km wide.', 3.6, bell=587.33)
    T.wait(0.2); run(59, 'S1'); run(60, 'M1')
    hold('*CUT 60*: Earth and the Moon, *drawn to scale*. 384,400 km apart.', 4.2)
    T.wait(0.2); run(61, 'S1'); run(65, 'M4')
    hold('*CUT 65*: *EARTH*. 12,742 km wide.', 3.6, bell=587.33)
    T.wait(0.2); run(66, 'S1'); run(76, 'M2 F6 M2')
    T.cap('*CUT 76*: 11.6 km. Mount Everest is 8.8 km tall.', 3.2); T.wait(3.2)
    T.cap('You must be near the bottom by now… right?', 3.6); run(88, 'M2 F6 M4')
    T.chapter('You')
    hold('*CUT 88*: *YOU*. About 1.7 meters.', 3.4)
    T.fx('boom', gain=0.5); T.cap('And you are *not even halfway* to the bottom.', 3.6); T.wait(3.6)
    T.wait(0.2); run(89, 'S1'); T.cap('Keep cutting.', 1.8, at=T.f - 6)
    run(100, 'M2 F7 M2'); T.cap('*CUT 100*: about 0.7 millimeters.', 2.8); T.wait(2.8); run(106, 'M6')
    T.chapter('Inside your body')
    hold('*CUT 106*: a *red blood cell*. 7.8 micrometers.', 3.8, bell=587.33)
    T.wait(0.2); run(107, 'S1'); run(112, 'M5')
    hold('*CUT 112*: a *flu virus*. About 100 nanometers.', 3.6)
    T.wait(0.2); run(113, 'S1'); run(118, 'M5')
    hold('*CUT 118*: *DNA*. The double helix is 2 nanometers wide.', 3.8, bell=587.33)
    T.wait(0.2); run(119, 'S1'); run(121, 'M2')
    T.chapter('Atoms')
    hold('*CUT 121*: a *hydrogen atom*. The ring is about 0.1 nanometers across.', 4.4)
    T.wait(0.2); run(122, 'S1'); run(138, 'M2 F* M2')
    hold('*CUT 138*: a *proton*. 1.7 femtometers… about 60,000× smaller than the atom.', 4.6, bell=587.33)
    T.wait(0.2); run(139, 'S1'); run(156, 'M2 F* M2')
    T.chapter('The unknown')
    hold('*CUT 156*: 10^{-20} meters. About the smallest scale any experiment has directly probed.', 4.6, bell=392.0)
    T.cap('From here down, *nobody has ever seen anything*.', 3.6); T.wait(3.6)
    T.wait(0.2)
    T.cap('The last 49 cuts… into the unknown.', 5.2, at=T.f + 6)      # true for the whole run (157 to 205), not only at cut 156
    run(158, 'M2'); run(196, 'V38'); run(200, 'F4')
    T.cap('Almost there…', 2.2, at=T.f); run(204, 'M4', )
    T.wait(0.5); T.mark('last_cut'); run(205, 'S1')
    T.f = T.marks['last_cut'] + 40
    # ================================================================= ACT 3: the reveal
    T.chapter('The answer')
    T.mark('silence'); T.wait(1.3)
    T.mark('reveal'); T.fx('crash'); T.hud(mode='meas', reveal=True)
    T.cap('*CUT 205*: *THE PLANCK LENGTH*. 1.6 × 10^{-35} meters.', 4.6); T.wait(4.6)
    T.cap('Below this, today’s physics is expected to break down.', 3.8); T.wait(3.8)
    T.fx('boom', gain=0.5)
    T.cap('From *everything we can see*… down to this: just *205 cuts*.', 4.4); T.wait(4.4)
    T.mark('summary'); T.fx('boom', gain=0.6); T.hud(mode='summary')
    T.cap('From the omniverse? More than 10^{10^{122}} cuts… *plus 205*.', 5.0); T.wait(5.0)
    T.cap('Almost the whole journey happens before you reach *anything we can see*.', 4.6); T.wait(4.6)
    T.fx('bell', f0=523.25, gain=0.2)
    T.cap('What was your guess? *Comment your number.*', 4.4); T.wait(4.4)
    T.cap('More journeys through scale: *Explorer Man*.', 3.4); T.wait(3.4)
    T.mark('end'); T.wait(0.8)
    T.total = T.f
    return T


TL = build()

if __name__ == '__main__':
    T = TL
    print('total frames', T.total, '=', round(T.total / FPS, 2), 's =', f'{int(T.total / FPS // 60)}:{T.total / FPS % 60:04.1f}')
    for z in ('omni', 'page', 'teg', 'guth', 'meas'):
        cs = [c for c in T.cuts if c['b'][0] == z]
        print(z, 'cuts', len(cs), 'kinds', {k: sum(1 for c in cs if c['kind'] == k) for k in sorted(set(c['kind'] for c in cs))})
    # no overlaps: each cut must finish (slice + split) before the next contact
    cs = sorted(T.cuts, key=lambda c: c['F'])
    for a, b in zip(cs, cs[1:]):
        assert a['F'] + a['sl'] + a['tl'] <= b['F'], ('overlap', a, b)
    for m in T.morphs:
        for c in cs: assert not (m['F'] < c['F'] + c['sl'] + c['tl'] and c['F'] < m['F'] + m['n']), ('morph overlaps a cut', m, c)
    for name, f in sorted(T.marks.items(), key=lambda x: x[1]): print(f'  mark {name:10s} {f:5d}  {f / FPS:7.2f}s')
    for f, t in T.chapters: print(f'  chapter {int(f / FPS // 60)}:{int(f / FPS % 60):02d}  {t}')
    for h in HEROES: print(f'  hero stop {h}: focus {focus(h):.4f}  next keeps {"L" if BITS[h + 1] == 0 else "R"}')
    print('  f0', round(focus(0), 4), ' tfocus(75,76,77)', [round(tfocus(k), 4) for k in (75, 76, 77)])
    caps = sorted(T.caps)
    for (a0, a1, t0), (b0, b1, t1) in zip(caps, caps[1:]):
        if a1 > b0: print('  CAPTION OVERLAP', a0, a1, t0[:30], '|', b0, t1[:30])
    m = [c for c in T.cuts if c['b'][0] == 'meas']
    print('  measured cuts', len(m), 'first', m[0]['F'], 'last', m[-1]['F'], ' contact of cut 205 at', m[-1]['F'] / FPS)
