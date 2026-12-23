"""Every derived figure used in the video, computed here (python3 compute.py > compute_output.txt).
Inputs are the sourced numbers listed in facts.md; nothing here is typed in by hand from memory except those inputs."""
import math, datetime as dt
import numpy as np
import mpmath as mp

mp.mp.dps = 30
print("== 1. Dates ==")
print("years 1859 -> 2026:", 2026 - 1859)
d0, d1, d2, d3 = dt.date(2026, 10, 6), dt.date(2026, 11, 16), dt.date(2026, 11, 20), dt.date(2026, 11, 21)
print("Oct 6 -> Nov 16, 2026:", (d1 - d0).days, "days =", round((d1 - d0).days / 7, 2), "weeks")
print("Nov 16 (proof finished) -> Nov 20 (released):", (d2 - d1).days, "days;  weekday of Nov 16:", d1.strftime('%A'), "; Nov 20:", d2.strftime('%A'))
print("Nov 20 (released) -> Nov 21 (Lean FRO + Mathlib Initiative statement, 13:55 UTC):", (d3 - d2).days, "day")
print("Aug 10 (Anthropic post on the failed attempt) -> Nov 20:", (d2 - dt.date(2026, 8, 10)).days, "days =", round((d2 - dt.date(2026, 8, 10)).days / 30.44, 1), "months")
print("Clay Millennium Prize announced 2000 ->", 2026 - 2000, "years; Hilbert's list 1900 ->", 2026 - 1900, "years")

print("\n== 2. Size of the Lean proof (inputs: A. Sutherland's check pages, math.mit.edu/~drew/grh/ and /shortgrh/) ==")
orig_lines, orig_code, orig_files = 17_374_215, 15_531_759, 175_187
comp_lines, comp_code, comp_files = 112_827, 76_149, 794
read_lines, read_code, read_files = 477_124, 299_902, 803
print("original:", f"{orig_lines:,} lines ({orig_code:,} code) in {orig_files:,} files ->", round(orig_lines / orig_files, 1), "lines per file")
print("compact :", f"{comp_lines:,} lines ({comp_code:,} code) in {comp_files} files")
print("readable:", f"{read_lines:,} lines ({read_code:,} code) in {read_files} files")
print("original / compact, code lines :", round(orig_code / comp_code, 1), "x   (all lines:", round(orig_lines / comp_lines, 1), "x)")
print("compact as % of original, code lines:", round(100 * comp_code / orig_code, 2), "%   (all lines:", round(100 * comp_lines / orig_lines, 2), "%)")
print("bar drawn to scale: if the original is 1,500 px wide, the compact version is", round(1500 * comp_code / orig_code, 1), "px (code lines)")
sec = orig_lines
print("reading 1 line per second, nonstop:", f"{sec:,} s =", round(sec / 86400, 1), "days =", round(sec / 86400 / 30.44, 1), "months")
print("  compact version at 1 line per second:", round(comp_lines / 3600, 1), "hours (all lines);", round(comp_code / 3600, 1), "hours (code lines)")
mathlib = 2_000_000
print("original vs Mathlib (~2 million lines, per M. Rubinstein's check page):", round(orig_lines / mathlib, 1), "x")
pages = orig_lines / 50
print("printed at 50 lines per page:", f"{pages:,.0f} pages; at 500 sheets = 5 cm, single-sided:", round(pages / 500 * 0.05, 1), "m tall")

print("\n== 3. Primes: exact counts by sieve, and Gauss's estimate (logarithmic integral) ==")
def prime_count_upto(n_max, marks):
    """Segmented sieve of Eratosthenes; returns {x: pi(x)} for the marks."""
    lim = int(math.isqrt(n_max)) + 1
    base = np.ones(lim + 1, bool); base[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if base[i]: base[i * i::i] = False
    small = np.nonzero(base)[0]
    out = {}; count = 0; seg = 10_000_000; lo = 2; marks = sorted(marks); mi = 0
    while lo <= n_max:
        hi = min(lo + seg - 1, n_max)
        s = np.ones(hi - lo + 1, bool)
        for p in small:
            if p * p > hi: break
            start = max(p * p, ((lo + p - 1) // p) * p)
            s[start - lo::p] = False
        cs = np.cumsum(s)
        while mi < len(marks) and marks[mi] <= hi:
            out[marks[mi]] = count + int(cs[marks[mi] - lo]); mi += 1
        count += int(cs[-1]); lo = hi + 1
    return out
marks = [10 ** k for k in range(1, 10)]
pi = prime_count_upto(10 ** 9, marks)
print(f"{'x':>14} {'pi(x) exact':>12} {'li(x)':>16} {'li - pi':>10} {'error %':>9} {'x/ln x':>14} {'sqrt(x)':>9} {'Schoenfeld bound':>17}")
for x in marks:
    li = mp.li(x); xl = x / math.log(x)
    sch = math.sqrt(x) * math.log(x) / (8 * math.pi)
    print(f"{x:>14,} {pi[x]:>12,} {float(li):>16,.1f} {float(li) - pi[x]:>10,.1f} {100 * (float(li) - pi[x]) / pi[x]:>9.4f} {xl:>14,.1f} {math.sqrt(x):>9,.1f} {sch:>17,.1f}")
print("li(x) here is the principal-value logarithmic integral from 0 (Gauss's estimate is often written Li(x) = li(x) - li(2), li(2) =", round(float(mp.li(2)), 4), ")")
print("chance that a number near N is prime ~ 1/ln N:  near 100: 1 in", round(math.log(100), 1), "; near 1,000,000: 1 in", round(math.log(1e6), 1), "; near 1,000,000,000: 1 in", round(math.log(1e9), 1))
print("primes below 100:", pi[100], "; below 1,000:", pi[1000], "; below 1,000,000:", f"{pi[10**6]:,}", "; below 1,000,000,000:", f"{pi[10**9]:,}")
small_primes = [p for p in range(2, 61) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
print("primes up to 60:", small_primes, "count", len(small_primes))
print("gaps between them:", [b - a for a, b in zip(small_primes, small_primes[1:])])

print("\n== 4. Zeros of the zeta function (mpmath.zetazero) ==")
zs = [mp.zetazero(n) for n in range(1, 13)]
for n, z in enumerate(zs, 1):
    print(f"zero {n:2d}: real part {mp.nstr(z.real, 6)}  imaginary part {mp.nstr(z.imag, 12)}   |zeta| there = {mp.nstr(abs(mp.zeta(z)), 3)}")
print("trivial zeros: zeta(-2), zeta(-4), zeta(-6) =", [mp.nstr(mp.zeta(-2 * k), 3) for k in (1, 2, 3)])
print("zeta(2) =", mp.nstr(mp.zeta(2), 10), "= pi^2/6 =", mp.nstr(mp.pi ** 2 / 6, 10))
print("Euler product check at s=2 over primes < 100000:", end=" ")
pr = [p for p in range(2, 100000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
print(round(float(np.prod([1 / (1 - p ** -2.0) for p in pr])), 6))

print("\n== 5. Zeros checked by computer ==")
checked = 10 ** 13
print("Gourdon & Demichel 2004 (and Clay's problem page): first", f"{checked:,}", "zeros on the line")
print("counting them at one per second:", f"{checked / 86400 / 365.25:,.0f}", "years")
print("Platt & Trudgian 2021: rigorous up to height 3e12 = about 1.2363e13 zeros (Wikipedia table)")
ladder = [(1859, 3), (1903, 15), (1953, 1104), (1986, 1_500_000_001), (2004, 10 ** 13)]
for y, n in ladder: print(f"  {y}: {n:,} zeros   log10 = {math.log10(n):.2f}")
print("share of all zeros that 10^13 is: 0 % (there are infinitely many)")

print("\n== 6. Share of zeros PROVEN to be on the line ==")
for who, v in [("Selberg 1942: a positive share", None), ("Levinson 1974: more than 1/3", 1 / 3), ("Conrey 1989: more than 2/5", 2 / 5), ("Pratt, Robles, Zaharescu, Zeindler 2020: more than 5/12 (0.417293)", 0.417293),
               ("Anthropic, Aug 2026 (Claude; claimed, Lean-formalized): 67.2 %", 0.672), ("Nov 2026 Lean proof: all of them", 1.0)]:
    print("  ", who, "" if v is None else f"= {100 * v:.2f} %")

print("\n== 7. Verification timings (inputs: Sutherland / Rubinstein / IEEE Spectrum) ==")
print("Lean default kernel, one thread: 48 h 3 min =", round(48 + 3 / 60, 2), "h; nanoda 28 min on 80 threads; con-leche 3 min 15 s on 64 threads")
print("Rubinstein: 175,187 modules compiled ~3 h 18 min after the distributed build began; 1,484,729 declarations checked by nanoda in 48 min 25 s")
print("Clay rules: publication + at least 2 years + general acceptance; prize US$1,000,000; 7 problems; 1 officially solved (Poincare)")
