"""Scenes, part B (nov20 -> outro) and the HUD (status strip + progress bar). Numbers: ../facts.md section B, ../compute_output.txt."""
from scenes_a import *
ORANGE2 = (255, 170, 70)

# moments at which the three status rows change (the low impact sound sits on the first one)
T_CHECK = en('verify') + 0.06                                  # just after the word "correct" (never on top of a word)
T_UNDER = at('catch', 'not yet') + 0.10
T_PRIZE = at('prize', 'So far, nobody') + 0.55
# figures (compute_output.txt section 2)
LINES_ALL, LINES_CODE, FILES, COMPACT_CODE, COMPACT_ALL = 17_374_215, 15_531_759, 175_187, 76_149, 112_827
assert round(LINES_ALL / 86400, 1) == 201.1 and round(LINES_CODE / COMPACT_CODE) == 204

def person(im, cx, cy, s, col=(206, 214, 236), alpha=1.0):
    disc(im, cx, cy - s * 0.62, s * 0.34, col, alpha); rect_a(im, (cx - s * 0.55, cy - s * 0.2, cx + s * 0.55, cy + s * 0.9), col, alpha, radius=int(s * 0.42))

def chipicon(im, cx, cy, s, col=CYAN, alpha=1.0):
    rect_a(im, (cx - s * 0.5, cy - s * 0.5, cx + s * 0.5, cy + s * 0.5), (10, 30, 44), alpha, radius=int(s * 0.16), outline=col, owidth=max(3, int(s * 0.09)))
    rect_a(im, (cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22), col, alpha, radius=int(s * 0.06))
    for k in (-0.28, 0, 0.28):
        for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x0 = cx + sx * s * 0.5 + (k * s if sx == 0 else 0); y0 = cy + sy * s * 0.5 + (k * s if sy == 0 else 0)
            line_a(im, [(x0, y0), (x0 + sx * s * 0.16, y0 + sy * s * 0.16)], col, max(3, int(s * 0.07)), alpha)

def lock(im, cx, cy, s, col=GREY, alpha=1.0):
    ring(im, cx, cy - s * 0.3, s * 0.3, col, max(3, int(s * 0.14)), alpha); rect_a(im, (cx - s * 0.48, cy - s * 0.22, cx + s * 0.48, cy + s * 0.55), col, alpha, radius=int(s * 0.12))

def arrow(im, x0, y0, x1, y1, col=WHITE, width=8, alpha=1.0, head=26):
    if alpha <= 0.004: return
    a = math.atan2(y1 - y0, x1 - x0); line_a(im, [(x0, y0), (x1 - math.cos(a) * head * 0.6, y1 - math.sin(a) * head * 0.6)], col, width, alpha)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([(x1, y1), (x1 - math.cos(a - 0.45) * head, y1 - math.sin(a - 0.45) * head), (x1 - math.cos(a + 0.45) * head, y1 - math.sin(a + 0.45) * head)], fill=tuple(col) + (int(255 * alpha),))
    im.alpha_composite(lay)

# ================================================================== November 20
def sc_nov20(t):
    im = bg('bg_warm', t, st('nov20'), 0.62)
    text(im, (W / 2, 140), 'NOVEMBER 20, 2026', 128, GOLD, BLACK, stroke=13, alpha=pop(t, st('nov20') - 0.05))
    t1 = at('nov20', 'Levent Alp') - 0.1; t2 = at('nov20', 'I believe I have') - 0.45
    b = hold(t, t1, t2 + 0.15, 0.3, 0.3)
    if b > 0:
        panel(im, (330, 300, 1590, 780), b)
        person(im, 520, 540, 150, alpha=b)
        text(im, (690, 420), 'LEVENT ALP\u00d6GE', 80, WHITE, BLACK, 'lm', alpha=b, stroke=0)
        text(im, (690, 506), 'mathematician at Anthropic,', 42, GREY, BOLD, 'lm', alpha=b, stroke=0)
        text(im, (690, 562), 'the AI company that makes Claude', 42, GREY, BOLD, 'lm', alpha=b, stroke=0)
        pill(im, 690, 676, 'POSTS A 4-PAGE NOTE', 44, (30, 110, 220), WHITE, b * pop(t, at('nov20', 'posted a four') - 0.1), anchor='l')
    quote_card(im, t, t2, nx('nov20') + 2, ['I believe I have,', 'working with Claude,', 'discovered a proof of the', 'Riemann Hypothesis.'],
               '\u2014 Levent Alp\u00f6ge, note posted November 20, 2026', y=570, size=76, w=1340, hl=[None, CYAN, None, GOLD], step=0.95)
    return im

# ================================================================== 17 million lines of Lean (abstract code wall: bars, not real code)
def _wall():
    def mk():
        rng = np.random.default_rng(11); Wc, Hc = 880, 2400
        im = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        cols = [(120, 170, 255), (255, 205, 90), (110, 235, 140), (196, 204, 224), (190, 140, 255)]; ind = 0
        for r in range(Hc // 20):
            if rng.random() < 0.3: ind = int(rng.integers(0, 4))
            x = 16 + ind * 44; y = 5 + r * 20
            for j in range(int(rng.integers(1, 6))):
                w = int(rng.integers(28, 200))
                if x + w > Wc - 16: break
                d.rounded_rectangle((x, y, x + w, y + 10), 5, fill=cols[int(rng.integers(0, 5))] + (int(rng.integers(110, 220)),)); x += w + 12
        return im
    return sp('wall', mk)

def _wall_view(off, h):
    wl = _wall(); off = int(off) % wl.height; out = Image.new('RGBA', (wl.width, h), (0, 0, 0, 0)); y = 0
    while y < h:
        part = wl.crop((0, off, wl.width, min(wl.height, off + h - y))); out.alpha_composite(part, (0, y)); y += part.height; off = 0
    def mk():
        a = np.ones(h, np.float32); n = 90; a[:n] = np.linspace(0, 1, n); a[-n:] = np.linspace(1, 0, n); return Image.fromarray((np.repeat(a[:, None], wl.width, 1) * 255).astype(np.uint8), 'L')
    out.putalpha(ImageChops.multiply(out.getchannel('A'), sp(('wallmask', h), mk))); return out

def sc_lean(t):
    im = bg('bg_deep', t, st('lean'), 0.6); tau = max(0.0, t - (st('lean') - 0.3))
    text(im, (W / 2, 100), 'NOT WRITTEN FOR PEOPLE', 84, WHITE, BLACK, stroke=10)
    panel(im, (80, 200, 1000, 930), 1.0, fill=(4, 6, 16), fa=0.9)
    im.alpha_composite(_wall_view(tau * 260 + 60 * tau * tau, 700), (100, 215))
    small(im, 540, NOTE_Y - 22, 'illustration: each bar stands for a piece of code (not the real text)', 25, GREY)
    sw = 1 - ramp(t, st('scale') - 0.25, st('scale') + 0.1)                           # right column: Lean facts, then the reading-time card
    if sw > 0:
        a = pop(t, at('lean', 'It was written in Lean') - 0.1) * sw
        text(im, (1060, 262), 'WRITTEN IN LEAN', 80, CYAN, BLACK, 'lm', stroke=9, alpha=a)
        small(im, 1062, 334, 'a programming language for mathematics', 36, WHITE, a, 'lm')
        b = pop(t, at('lean', 'where software checks') - 0.1) * sw
        if b > 0:
            panel(im, (1060, 392, 1850, 552), b, outline=GREEN); check(im, 1128, 472, 60, GREEN, b)
            text(im, (1196, 444), 'SOFTWARE CHECKS', 46, GREEN, BLACK, 'lm', alpha=b, stroke=0); text(im, (1196, 502), 'EVERY SINGLE STEP', 46, GREEN, BLACK, 'lm', alpha=b, stroke=0)
        c = pop(t, at('lean', 'More than seventeen') - 0.15) * sw
        if c > 0:
            n = int(LINES_ALL * eramp(t, at('lean', 'More than seventeen') - 0.15, at('lean', 'More than seventeen') + 1.1))
            panel(im, (1060, 592, 1850, 900), c, outline=GOLD)
            text(im, (1100, 644), 'LINES', 36, GREY, BOLD, 'lm', alpha=c, stroke=0); text(im, (1100, 730), f'{n:,}', 108, GOLD, BLACK, 'lm', alpha=c, stroke=0)
            text(im, (1100, 838), f'in {FILES:,} files', 44, WHITE, BOLD, 'lm', alpha=c, stroke=0)
    d = pop(t, st('scale') - 0.05)
    if d > 0:
        text(im, (1455, 290), 'READ 1 LINE EVERY SECOND,', 50, WHITE, BLACK, alpha=d, stroke=7)
        text(im, (1455, 356), 'NEVER STOPPING:', 50, WHITE, BLACK, alpha=d, stroke=7)
        e = pop(t, at('scale', "and you'd need") + 0.15)
        text(im, (1455, 560), '201 DAYS', 172, GOLD, BLACK, alpha=d * e, stroke=14)
        small(im, 1455, 700, f'{LINES_ALL:,} seconds = 201.1 days', 34, GREY, d * e)
        small(im, 1455, 752, '(more than six months, with no sleep)', 34, GREY, d * e)
    return im

# ================================================================== the checkers
def sc_verify(t):
    im = bg('bg_deep', t, st('verify'), 0.55)
    text(im, (W / 2, 96), 'SO THEY RAN THE CHECKERS', 84, WHITE, BLACK, stroke=10)
    rows = [('DOZENS OF PEOPLE COMPILED IT', f'for example M. Rubinstein (Waterloo): {FILES:,} files, 0 errors', at('verify', 'Dozens of people')),
            ('INDEPENDENT PROGRAMS RE-CHECKED EVERY STEP', 'separate proof checkers, written by other people', at('verify', 'Independent programs')),
            ('NO HIDDEN ASSUMPTIONS', 'it rests only on Lean\u2019s three standard axioms (checked at MIT)', at('verify', 'Independent programs') + 1.25)]
    for i, (s, sub, t0) in enumerate(rows):
        a = pop(t, t0 - 0.05); y = 218 + i * 118
        if a <= 0: continue
        check(im, 200, y, 50, GREEN, a, prog=ramp(t, t0, t0 + 0.35)); text(im, (268, y - 12), s, 48, WHITE, BLACK, 'lm', alpha=a, stroke=6)
        small(im, 270, y + 34, sub, 28, GREY, a, 'lm')
    tq = at('verify', 'About a day later') - 0.1; a = pop(t, tq)
    if a > 0:
        hit = t >= T_CHECK; fl = 1 - ramp(t, T_CHECK, T_CHECK + 0.7) if hit else 0.0
        box = (170, 560, 1750, 950); panel(im, box, a, fill=(10, 14, 34), fa=0.94, outline=GREEN if hit else GOLD, ow=4 if hit else 3)
        text(im, (240, 640), '\u201c', 170, GOLD, BLACK, 'mm', stroke=0, alpha=a * 0.9)
        text(im, (W / 2, 664), 'We have full confidence that Alp\u00f6ge\u2019s proof', 58, WHITE, BLACK, stroke=0, alpha=a * pop(t, at('verify', 'announced they had') - 0.1))
        text(im, (W / 2, 744), 'of the Riemann Hypothesis is correct.', 58, GREEN if hit else WHITE, BLACK, stroke=0, alpha=a * pop(t, at('verify', 'the proof is correct') - 0.1))
        text(im, (W / 2, 836), '\u2014 the Lean FRO and the Mathlib Initiative (the groups behind Lean), November 21, 2026', 29, GOLD, BOLD, stroke=0, alpha=a)
        small(im, W / 2, 898, 'about a day after the proof was posted', 28, GREY, a)
        if fl > 0: rect_a(im, (box[0] - 10, box[1] - 10, box[2] + 10, box[3] + 10), None, fl, radius=32, outline=GREEN, owidth=10); rect_a(im, (0, 0, W, H), (200, 255, 215), 0.16 * fl)
    return im

# ================================================================== what Claude actually did
def sc_claude1(t):
    im = bg('bg_violet', t, st('claude1'), 0.58)
    text(im, (W / 2, 100), 'WHAT DID CLAUDE ACTUALLY DO?', 80, CYAN, BLACK, stroke=10)
    a = pop(t, at('claude1', 'It did not') - 0.05)
    text(im, (W / 2, 250), 'IT DID NOT SOLVE THIS ALONE', 100, WHITE, BLACK, stroke=12, alpha=a)
    b = pop(t, at('claude1', 'For six weeks') - 0.1)
    if b > 0:
        x0, x1, y = 330, 1590, 690; xe = x0 + (x1 - x0) * 41 / 45                      # Oct 6 -> Nov 20 = 45 days; Nov 16 = day 41 (to scale)
        person(im, 250, 470, 96, alpha=b); small(im, 250, 590, 'ALP\u00d6GE', 28, WHITE, b)
        chipicon(im, 1680, 470, 120, CYAN, b); small(im, 1680, 590, 'CLAUDE', 28, CYAN, b)
        text(im, (W / 2, 440), 'A HUMAN EXPERT GUIDED IT', 62, GOLD, BLACK, alpha=b, stroke=8)
        small(im, W / 2, 512, 'his expertise driving attempt after attempt', 34, GREY, pop(t, at('claude1', 'his expertise') - 0.1))
        line_a(im, [(x0, y), (x1, y)], (120, 135, 180), 8, b); u = eramp(t, at('claude1', 'For six weeks'), at('claude1', 'For six weeks') + 2.2)
        line_a(im, [(x0, y), (x0 + (xe - x0) * max(u, 0.004), y)], GOLD, 14, b)
        for x, lab, sub, dy in ((x0, 'OCT 6', 'work starts', 1), (xe, 'NOV 16', 'proof complete', -1), (x1, 'NOV 20', 'posted', 1)):
            line_a(im, [(x, y - 26), (x, y + 26)], WHITE, 6, b)
            if dy > 0: text(im, (x, y + 66), lab, 40, WHITE, BLACK, alpha=b, stroke=6); small(im, x, y + 112, sub, 28, GREY, b)
            else: text(im, (x, y - 62), lab, 40, WHITE, BLACK, alpha=b, stroke=6); small(im, x, y - 108, sub, 28, GREY, b)
        pill(im, (x0 + xe) / 2, y + 74, '6 WEEKS  (41 days)', 40, (150, 100, 10), WHITE, b * pop(t, at('claude1', 'For six weeks') + 0.4))
    small(im, W / 2, NOTE_Y, 'timeline to scale, 2026 \u00b7 dates from Alp\u00f6ge\u2019s note \u00b7 icons: illustration', 26, GREY, b)
    return im

def sc_claude2(t):
    im = bg('bg_violet', t, st('claude1'), 0.6)
    text(im, (W / 2, 100), 'WHAT CLAUDE DID', 84, CYAN, BLACK, stroke=10)
    cards = [('1', 'SUGGESTED IDEAS', 'for how to attack the problem', 'Claude suggested', CYAN), ('2', 'HELPED WRITE IT IN LEAN', 'turning the argument into code', 'helped turn', GOLD),
             ('3', 'CHECKED ITS OWN WORK', 'with that same software', 'and checked its own', GREEN)]
    for i, (n, s, sub, ph, col) in enumerate(cards):
        a = pop(t, at('claude2', ph) - 0.1); x = 100 + i * 590
        if a <= 0: continue
        panel(im, (x, 280, x + 540, 610), a, outline=col, ow=4)
        disc(im, x + 270, 350, 44, col, a); text(im, (x + 270, 350), n, 54, INK, BLACK, alpha=a, stroke=0)
        text(im, (x + 270, 458), s, fit(s, 44, 500), col, BLACK, alpha=a, stroke=0); small(im, x + 270, 532, sub, 30, WHITE, a)
        if i < 2: arrow(im, x + 548, 445, x + 584, 445, WHITE, 8, a, 24)
    tl = at('claude2', 'again and again') - 0.25; c = pop(t, tl)
    if c > 0:                                                                          # the loop back: 3 -> 1
        u = eramp(t, tl, tl + 0.9); pts = [(1550, 618), (1550, 730), (370, 730), (370, 630)]; tot = 112 + 1180 + 100; d = u * tot; seg = [pts[0]]
        for (xa, ya), (xb, yb) in zip(pts[:-1], pts[1:]):
            ln = abs(xb - xa) + abs(yb - ya)
            if d >= ln: seg.append((xb, yb)); d -= ln
            else: seg.append((xa + (xb - xa) * d / ln, ya + (yb - ya) * d / ln)); break
        line_a(im, seg, GREEN, 8, c)
        if u > 0.98: arrow(im, 370, 660, 370, 618, GREEN, 8, c, 26)
        pill(im, W / 2, 730, 'AGAIN AND AGAIN', 46, (20, 120, 60), WHITE, c)
    small(im, W / 2, 850, 'Lean rejects any step that does not follow, so mistakes get caught.', 32, WHITE, pop(t, at('claude2', 'and checked its own') + 0.25))      # step C, fact-check fix 6: readable from 3:13.2
    small(im, W / 2, NOTE_Y, 'diagram: a simplified picture of the workflow described in Alp\u00f6ge\u2019s note and in press reports', 26, GREY)
    return im

def sc_claude3(t):
    im = bg('bg_violet', t, st('claude1'), 0.62)
    text(im, (W / 2, 130), 'SOME KEY SUGGESTIONS', 84, WHITE, BLACK, stroke=10); text(im, (W / 2, 232), 'CAME FROM CLAUDE', 84, CYAN, BLACK, stroke=10)
    small(im, W / 2, 310, 'according to Alp\u00f6ge\u2019s own note', 34, GREY)
    tq = at('claude3', 'And near the finish') - 0.1
    quote_card(im, t, tq, nx('claude3') + 2, ['Claude far outpaced me', 'near the finish line.'], '\u2014 Levent Alp\u00f6ge, in his note of November 20, 2026', y=640, size=92, w=1400, hl=[CYAN, None], step=0.0)
    return im

# ================================================================== August: 650 ideas, none worked
def _tiles(n_on, red):
    lay = Image.new('RGBA', (1500, 390), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(650):
        x = (k % 50) * 30; y = (k // 50) * 30
        if k < n_on:
            d.rounded_rectangle((x + 2, y + 2, x + 27, y + 27), 5, fill=((150, 36, 40, 255) if red else (60, 110, 190, 255)))
            if red: d.line((x + 8, y + 8, x + 21, y + 21), fill=(255, 150, 150, 255), width=3); d.line((x + 8, y + 21, x + 21, y + 8), fill=(255, 150, 150, 255), width=3)
        else: d.rounded_rectangle((x + 2, y + 2, x + 27, y + 27), 5, outline=(70, 82, 116, 255), width=2)
    return lay

def sc_aug(t):
    im = bg('bg_warm', t, st('aug'), 0.66)
    text(im, (W / 2, 96), 'THE TWIST: 3 MONTHS EARLIER', 80, WHITE, BLACK, stroke=10)
    pill(im, W / 2, 196, 'AUGUST 10, 2026 \u00b7 ANTHROPIC REPORTS: CLAUDE TRIED THIS SAME PROBLEM', 36, (150, 100, 10), WHITE, pop(t, at('aug', 'Just three months') + 0.2))
    t1 = at('aug', 'It tested') - 0.05; t2 = at('aug', 'None of them') + 0.1
    n = int(650 * eramp(t, t1, t1 + 1.9)); red = t >= t2
    a = pop(t, at('aug', 'Anthropic reported') - 0.1)
    if a > 0:
        til = sp(('tiles', red), lambda: _tiles(650, red)) if (red or n >= 650) else _tiles(n, False)
        im.alpha_composite(fade(til, a), (210, 290))
        text(im, (210, 760), 'IDEAS TESTED:', 50, WHITE, BLACK, 'lm', alpha=a, stroke=7); text(im, (616, 758), f'{n}', 70, GOLD, BLACK, 'lm', alpha=a, stroke=8)
        b = pop(t, t2)
        text(im, (1130, 760), 'WORKED:', 50, WHITE, BLACK, 'lm', alpha=b, stroke=7); text(im, (1396, 756), '0', 96, RED, BLACK, 'lm', alpha=b, stroke=10)
    tn = t1 - 2.15                                                                    # step C, fact-check fix 4: readable from 3:28.2 (was 3:33.3)
    small(im, W / 2, 880, 'That was its first attempt. A second one improved a partial result, but Anthropic wrote', 28, GREY, pop(t, tn))
    small(im, W / 2, 920, 'that it did not expect those methods to prove the hypothesis.', 28, GREY, pop(t, tn))
    small(im, W / 2, NOTE_Y, 'source: Anthropic research post, August 10, 2026 \u00b7 one square = one idea', 26, GREY)
    return im

# ================================================================== the catch
def sc_catch(t):
    im = bg('bg_deep', t, st('catch'), 0.62)
    pill(im, W / 2, 96, 'BUT THERE\u2019S A CATCH', 50, (200, 40, 40), WHITE, pop(t, st('catch') - 0.05))
    a = pop(t, at('catch', 'Checked is not') - 0.1)
    if a > 0:
        w1, w2, w3 = tw('CHECKED', 120), tw(' \u2260 ', 120), tw('UNDERSTOOD', 120); x = W / 2 - (w1 + w2 + w3) / 2
        text(im, (x, 270), 'CHECKED', 120, GREEN, BLACK, 'lm', stroke=12, alpha=a); text(im, (x + w1, 270), ' \u2260 ', 120, WHITE, BLACK, 'lm', stroke=12, alpha=a)
        text(im, (x + w1 + w2, 270), 'UNDERSTOOD', 120, ORANGE2, BLACK, 'lm', stroke=12, alpha=a)
    tq = at('catch', 'Does Alp') - 0.15; b = pop(t, tq)
    if b > 0:
        box = (260, 430, 1660, 900); panel(im, box, b, fill=(10, 14, 34), fa=0.94, outline=GOLD, ow=3)
        text(im, (330, 510), '\u201c', 170, GOLD, BLACK, 'mm', stroke=0, alpha=b * 0.9)
        text(im, (W / 2, 560), 'Does that mean I understand it?', 68, WHITE, BLACK, stroke=0, alpha=b)
        c = pop(t, at('catch', 'not yet') - 0.05); text(im, (W / 2, 690), 'Not yet.', 130, ORANGE2, BLACK, stroke=0, alpha=b * c)
        text(im, (W / 2, 836), '\u2014 Levent Alp\u00f6ge, to the Associated Press, November 2026', 30, GOLD, BOLD, stroke=0, alpha=b)
    return im

def sc_how(t):
    im = bg('bg_deep', t, st('catch'), 0.66)
    text(im, (W / 2, 96), 'HOW DOES IT WORK? EARLY READS:', 72, WHITE, BLACK, stroke=9)
    a = pop(t, st('how') + 0.1)
    panel(im, (110, 220, 850, 700), a, outline=GREEN, ow=3)
    text(im, (480, 286), 'A SIMPLER COUSIN', 54, GREEN, BLACK, alpha=a, stroke=0)
    small(im, 480, 372, 'the same question, asked about', 34, WHITE, a); small(im, 480, 420, '\u201ccurves over finite fields\u201d', 34, WHITE, a)
    pill(im, 480, 526, 'PROVED DECADES AGO', 40, (20, 120, 60), WHITE, a)
    small(im, 480, 612, 'Andr\u00e9 Weil, 1940s', 30, GREY, a); small(im, 480, 654, 'Stepanov\u2019s simpler method, 1969', 30, GREY, a)
    b = pop(t, at('how', 'it borrows a strategy') - 0.1)
    arrow(im, 872, 460, 1048, 460, GOLD, 12, b, 40); small(im, 960, 404, 'a similar', 32, GOLD, b); small(im, 960, 516, 'strategy', 32, GOLD, b)
    panel(im, (1070, 220, 1810, 700), b, outline=GOLD, ow=3)
    text(im, (1440, 286), 'THE REAL THING', 54, GOLD, BLACK, alpha=b, stroke=0)
    small(im, 1440, 372, 'Riemann\u2019s original question,', 34, WHITE, b); small(im, 1440, 420, 'about ordinary whole numbers', 34, WHITE, b)
    pill(im, 1440, 526, '2026: 17 MILLION LINES OF LEAN', 36, (150, 100, 10), WHITE, b)
    small(im, 1440, 632, 'carried over with Claude\u2019s help', 30, GREY, b)
    pill(im, W / 2, 810, 'BUT THE FULL ARGUMENT IS STILL BEING UNTANGLED', 48, (190, 100, 20), WHITE, pop(t, at('how', 'But the full argument') - 0.1))
    small(im, W / 2, NOTE_Y, 'a simplified picture, based on Alp\u00f6ge\u2019s note and early write-ups by mathematicians (e.g. W. D. Banks, arXiv, December 2026)', 26, GREY)
    return im

# ================================================================== five days later: 204 times smaller (bars to scale)
BX0, BW = 210, 1500
def sc_shrink(t):
    im = bg('bg_blue', t, st('shrink'), 0.62)
    text(im, (W / 2, 96), 'FIVE DAYS LATER: IT SHRANK', 84, WHITE, BLACK, stroke=10)
    text(im, (BX0, 226), 'NOV 20 \u00b7 THE ORIGINAL', 40, WHITE, BLACK, 'lm', stroke=6); text(im, (BX0 + BW, 226), f'{LINES_CODE:,} lines of code', 40, GOLD, BLACK, 'rm', stroke=6)
    rect_a(im, (BX0, 262, BX0 + BW, 332), GOLD, 0.96, radius=4)
    a = pop(t, at('shrink', 'squeezed down') - 0.3)
    if a > 0:
        text(im, (BX0, 446), 'NOV 25 \u00b7 THE COMPACT VERSION', 40, WHITE, BLACK, 'lm', stroke=6, alpha=a); text(im, (BX0 + BW, 446), f'{COMPACT_CODE:,} lines of code', 40, CYAN, BLACK, 'rm', stroke=6, alpha=a)
        wpx = BW * COMPACT_CODE / LINES_CODE                                             # 7.35 px: drawn with sub-pixel accuracy
        lay = Image.new('L', (40 * 8, 70), 0); ImageDraw.Draw(lay).rectangle((0, 0, int(round(wpx * 8)) - 1, 69), fill=255); lay = lay.resize((40, 70), Image.BOX)
        colim = Image.new('RGBA', (40, 70), CYAN + (0,)); colim.putalpha(lay.point(lambda v: int(v * a))); im.alpha_composite(colim, (BX0, 482))
        line_a(im, [(BX0, 482 + 70 + 6), (BX0 + BW, 482 + 70 + 6)], (70, 84, 120), 2, a)
        arrow(im, BX0 + 150, 517, BX0 + 26, 517, CYAN, 8, a, 26); text(im, (BX0 + 170, 517), 'this sliver', 36, CYAN, BOLD, 'lm', stroke=5, alpha=a)
        text(im, (W / 2, 654), '204\u00d7 SHORTER', 116, WHITE, BLACK, stroke=12, alpha=pop(t, at('shrink', 'squeezed down') + 1.2))
        small(im, W / 2, 752, 'by Luke Sernau, working with Claude \u00b7 also checked by machine, not yet read through by people', 30, GREY, a)
    pill(im, W / 2, 862, 'NEXT: TURN IT INTO IDEAS A HUMAN CAN FOLLOW', 50, (30, 110, 220), WHITE, pop(t, at('shrink', 'And mathematicians are') + 0.3))
    small(im, W / 2, NOTE_Y, 'the two bars are drawn to scale (lines of code, comments and blank lines not counted) \u00b7 source: A. Sutherland, MIT', 26, GREY)
    return im

# ================================================================== is it a proof?
def sc_mit(t):
    im = bg('bg_blue', t, st('shrink'), 0.68)
    text(im, (W / 2, 92), 'SO\u2026 IS IT A PROOF?', 84, WHITE, BLACK, stroke=10)
    a = pop(t, at('mit', 'we know now') - 0.4)
    if a > 0:
        box = (170, 180, 1750, 660); panel(im, box, a, fill=(10, 14, 34), fa=0.94, outline=GOLD, ow=3)
        text(im, (240, 262), '\u201c', 170, GOLD, BLACK, 'mm', stroke=0, alpha=a * 0.9)
        text(im, (W / 2, 290), 'We know now that the', 70, GREEN, BLACK, stroke=0, alpha=a); text(im, (W / 2, 376), 'Riemann hypothesis is true\u201d', 70, GREEN, BLACK, stroke=0, alpha=a)
        b = pop(t, at('mit', 'But an argument') - 0.1)
        text(im, (W / 2, 460), 'but an argument other mathematicians can understand?', 36, GREY, BOLD, stroke=0, alpha=a * b)
        c = pop(t, at('mit', "we don't have") - 0.15)
        text(im, (W / 2, 536), '\u201cwe do not yet have one\u201d', 70, ORANGE2, BLACK, stroke=0, alpha=a * c)
        text(im, (W / 2, 616), '\u2014 Andrew Sutherland, MIT (to IEEE Spectrum, December 2, 2026)', 30, GOLD, BOLD, stroke=0, alpha=a)
    d = pop(t, at('mit', 'And for some') - 0.1)
    if d > 0:
        box = (330, 700, 1590, 940); panel(im, box, d, fill=(10, 14, 34), fa=0.94, outline=GOLD, ow=3)
        text(im, (W / 2, 786), '\u201chuman understanding is the whole point\u201d', 56, WHITE, BLACK, stroke=0, alpha=d)
        text(im, (W / 2, 880), '\u2014 Dan Margalit, mathematician (to IEEE Spectrum)', 30, GOLD, BOLD, stroke=0, alpha=d)
    return im

# ================================================================== the verdict board
def _row(im, y, label, a, state, col, sa, big=64):
    panel(im, (250, y - 82, 1670, y + 82), a, fa=0.9, outline=col if sa > 0.5 else (90, 120, 190), ow=4 if sa > 0.5 else 2)
    text(im, (300, y), label, 58, WHITE, BLACK, 'lm', alpha=a, stroke=0)
    if state == 'lock' or sa <= 0.004:
        if state == 'lock': lock(im, 1560, y + 4, 62, GREY, a)
        else: text(im, (1560, y), '?', 90, GREY, BLACK, alpha=a * (1 - sa), stroke=0)
        return
    if state == 'yes': check(im, 1352, y, 62, col, a * sa); text(im, (1620, y), 'YES', big + 16, col, BLACK, 'rm', alpha=a * sa, stroke=0)
    else: text(im, (1620, y), state, big, col, BLACK, 'rm', alpha=a * sa, stroke=0)

def sc_v1(t):
    im = bg('bg_deep', t, st('v1'), 0.7)
    text(im, (W / 2, 110), 'IS THE RIEMANN HYPOTHESIS SOLVED?', 80, WHITE, BLACK, stroke=10)
    a = pop(t, st('v1') + 0.1)
    _row(im, 320, 'CHECKED BY COMPUTERS', a, 'yes', GREEN, pop(t, at('v1', 'Checked by computers') + 0.95))
    _row(im, 520, 'UNDERSTOOD BY HUMANS', a, 'NOT YET', ORANGE2, pop(t, at('v1', 'Understood by humans') + 1.0))
    _row(im, 720, 'THE $1,000,000 PRIZE', a, 'lock', GREY, 0.0)
    return im

def sc_prize(t):
    im = bg('bg_warm', t, st('prize'), 0.68)
    text(im, (660, 150), '$1,000,000', 170, GOLD, BLACK, stroke=15)
    a = pop(t, T_PRIZE - 0.1, 0.22)
    if a > 0:
        rect_a(im, (1250, 82, 1840, 218), (60, 10, 14), 0.9 * a, radius=18, outline=RED, owidth=7); text(im, (1545, 150), 'NOT AWARDED', 66, RED, BLACK, alpha=a, stroke=0)
    rules = [('1', 'A PUBLISHED PROOF', 'in a qualifying journal', 'a published proof'), ('2', 'AT LEAST 2 YEARS', 'of waiting after that', 'at least two years'), ('3', 'BROAD ACCEPTANCE', 'by the math community', 'and broad acceptance')]
    small(im, W / 2, 286, 'THE RULES (Clay Mathematics Institute):', 34, WHITE, pop(t, at('prize', 'The rules require') - 0.1))
    for i, (n, s, sub, ph) in enumerate(rules):
        b = pop(t, at('prize', ph) - 0.15); x = 110 + i * 580
        if b <= 0: continue
        panel(im, (x, 330, x + 540, 520), b, outline=GOLD)
        disc(im, x + 66, 425, 38, GOLD, b); text(im, (x + 66, 425), n, 46, INK, BLACK, alpha=b, stroke=0)
        text(im, (x + 126, 400), s, fit(s, 42, 396), WHITE, BLACK, 'lm', alpha=b, stroke=0); text(im, (x + 126, 456), sub, 28, GREY, BOLD, 'lm', alpha=b, stroke=0)
    tq = at('prize', 'The Clay Institute') - 0.1; c = pop(t, tq)
    if c > 0:
        box = (170, 570, 1750, 940); panel(im, box, c, fill=(10, 14, 34), fa=0.94, outline=GOLD, ow=3)
        text(im, (240, 650), '\u201c', 170, GOLD, BLACK, 'mm', stroke=0, alpha=c * 0.9)
        text(im, (W / 2, 668), '\u201ca moment of enormous historic significance\u201d', 56, WHITE, BLACK, stroke=0, alpha=c * pop(t, at('prize', 'a moment of') - 0.2))
        d = pop(t, at('prize', 'and said the road') - 0.1)
        text(im, (W / 2, 760), 'the path to rigorous human understanding', 40, GREY, BOLD, stroke=0, alpha=c * d)
        text(im, (W / 2, 826), '\u201cwill undoubtedly be arduous\u201d', 56, ORANGE2, BLACK, stroke=0, alpha=c * d)
        text(im, (W / 2, 900), '\u2014 Clay Mathematics Institute, statement of December 4, 2026', 30, GOLD, BOLD, stroke=0, alpha=c)
    return im

# ================================================================== share, comment, outro
def sc_share(t):
    im = hero_frame(t, st('share'), st('share') + 14, 1.12, 1.2, 0.5, 0.52, 0.47, 0.5); im = Image.blend(im, Image.new('RGBA', (W, H), (2, 3, 10, 255)), 0.72)
    tc = st('comment') - 0.2; a = 1 - ramp(t, tc - 0.25, tc)
    if a > 0:
        text(im, (W / 2, 330), 'SEND THIS TO THE', 110, WHITE, BLACK, stroke=12, alpha=a); text(im, (W / 2, 470), 'SMARTEST PERSON YOU KNOW', 110, GOLD, BLACK, stroke=12, alpha=a)
        text(im, (W / 2, 640), '\u2026and ask them one question', 54, WHITE, BOLD, stroke=7, alpha=a * pop(t, at('share', 'and ask them') - 0.1))
    b = pop(t, tc)
    if b > 0:
        text(im, (W / 2, 220), 'WOULD YOU TRUST A PROOF', 100, WHITE, BLACK, stroke=12, alpha=b); text(im, (W / 2, 350), 'NO HUMAN HAS FULLY READ?', 100, GOLD, BLACK, stroke=12, alpha=b)
        c = pop(t, at('comment', 'Yes, or no') - 0.1)
        rect_a(im, (430, 500, 900, 740), (16, 70, 36), 0.95 * c, radius=36, outline=GREEN, owidth=7); text(im, (665, 620), 'YES', 150, GREEN, BLACK, alpha=c, stroke=0)
        rect_a(im, (1020, 500, 1490, 740), (80, 16, 20), 0.95 * c, radius=36, outline=RED, owidth=7); text(im, (1255, 620), 'NO', 150, RED, BLACK, alpha=c, stroke=0)
        text(im, (W / 2, 850), 'COMMENT ONE WORD', 56, WHITE, BLACK, stroke=8, alpha=pop(t, tc + 0.7))          # up with the question, so it can be read (dwell_check.py)
    return im

def sc_outro(t):
    im = hero_frame(t, st('outro') - 0.5, st('outro') + 7, 1.02, 1.12, 0.5, 0.5, 0.53, 0.47)
    im.alpha_composite(scrim(560, True, 215)); im.alpha_composite(scrim(300, False, 190), (0, H - 300))
    a = pop(t, st('outro') - 0.05)
    text(im, (W / 2, 150), 'IF THIS PROOF HOLDS\u2026', 84, WHITE, BLACK, stroke=10, alpha=a)
    b = pop(t, at('outro', 'the primes were') - 0.1)
    text(im, (W / 2, 290), 'THE PRIMES FOLLOWED RIEMANN\u2019S RULE', 88, GOLD, BLACK, stroke=11, alpha=b)
    text(im, (W / 2, 410), 'ALL ALONG', 120, GOLD, BLACK, stroke=13, alpha=pop(t, at('outro', 'all along') - 0.05))
    pill(im, W / 2, 900, 'EXPLORER MAN', 46, (200, 40, 40), WHITE, pop(t, st('outro') + 1.0))
    return im

# ================================================================== HUD: status strip (3 chips) + chapter name + progress bar with chapter marks
T_HUD = st('primes') - 0.5
CHIPS = [('CHECKED BY COMPUTER', T_CHECK, 'YES', GREEN), ('UNDERSTOOD BY HUMANS', T_UNDER, 'NOT YET', ORANGE2), ('$1M PRIZE', T_PRIZE, 'NOT AWARDED', RED)]
def hud(im, t):
    y0 = H - 16; rect_a(im, (0, y0 - 2, W, H), (2, 3, 10), 0.7)
    rect_a(im, (20, y0 + 2, W - 20, y0 + 8), (50, 58, 84), 0.95, radius=3)
    rect_a(im, (20, y0 + 2, 20 + (W - 40) * min(1.0, t / TOTAL), y0 + 8), GOLD, 1.0, radius=3)
    for _, tc in CHAPTERS[1:]:
        x = 20 + (W - 40) * tc / TOTAL; rect_a(im, (x - 2, y0 - 2, x + 2, y0 + 12), WHITE, 0.9)
    a = eramp(t, T_HUD, T_HUD + 0.6)
    if a <= 0: return
    rect_a(im, (0, 1002, W, y0 - 2), (2, 3, 10), 0.72 * a)
    ci = max(i for i, (_, tc) in enumerate(CHAPTERS) if tc <= t + 0.2); small(im, 26, 1027, f'{ci + 1}/{len(CHAPTERS)}  {CHAPTERS[ci][0].upper()}', 23, GREY, a, 'lm', BOLD)
    x = W - 22
    for label, tc, state, col in reversed(CHIPS):
        on = t >= tc; s = f'{label}: {state}' if on else f'{label}: ?'
        if label.startswith('$') and not on: s = f'{label}: LOCKED'
        w = tw(s, 23, BOLD) + 34; fl = (1 - ramp(t, tc, tc + 1.4)) if on else 0.0
        rect_a(im, (x - w, 1008, x, 1046), tuple(int(c * 0.22) for c in col) if on else (22, 28, 48), 0.95 * a, radius=19, outline=col if on else (96, 108, 140), owidth=3 if on else 2)
        if fl > 0: rect_a(im, (x - w - 5, 1003, x + 5, 1051), None, fl * a, radius=24, outline=WHITE, owidth=4)
        text(im, (x - w / 2, 1027), s, 23, col if on else GREY, BOLD, 'mm', stroke=0, alpha=a); x -= w + 14
