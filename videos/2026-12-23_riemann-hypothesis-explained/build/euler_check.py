"""Step C, fact-check fix 5: the card at 1:10 shows zeta(s) twice, as the sum 1 + 1/2^s + 1/3^s + ... and as Euler's product over the primes
1/(1 - 2^-s) x 1/(1 - 3^-s) x 1/(1 - 5^-s) x 1/(1 - 7^-s) x ...  This script checks numerically that the two are the same thing (for s > 1).
Writes ../euler_check.txt."""
import os, math
from mpmath import mp, zeta, mpf
mp.dps = 25
N = 1_000_000
sieve = bytearray([1]) * (N + 1); sieve[0] = sieve[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
primes = [i for i in range(N + 1) if sieve[i]]
out = [f"Euler's product check (primes up to {N:,}: {len(primes):,} primes; sum over n up to {N:,}). zeta(s) from mpmath for reference."]
for s in (2, 3, 4):
    prod = mpf(1)
    for p in primes: prod /= (1 - mpf(p) ** (-s))
    ssum = sum(mpf(n) ** (-s) for n in range(1, N + 1)) if s == 2 else None
    z = zeta(s)
    out.append(f"s = {s}: product over primes of 1/(1 - p^-s) = {mp.nstr(prod, 12)};  zeta({s}) = {mp.nstr(z, 12)};  difference {mp.nstr(abs(prod - z), 3)}" + (f";  sum of 1/n^2 up to {N:,} = {mp.nstr(ssum, 12)} (pi^2/6 = {mp.nstr(mp.pi ** 2 / 6, 12)})" if ssum is not None else ''))
    assert abs(prod - z) < mpf(10) ** (-6)
wrong = 2 * 3 * 5 * 7 * 11
out.append(f"The old card showed '2 x 3 x 5 x 7 x 11 x ...': that product is {wrong:,} after five primes and grows without limit, so it is not zeta(s). Replaced.")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'euler_check.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
