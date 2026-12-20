"""Derived numbers for 'Cutting the OMNIVERSE in Half Until the Planck Length' (sources in facts.md).
Everything shown on screen is computed here; nothing is worked out by hand."""
import math
from fractions import Fraction
LY  = 9.4607304725808e15            # m (IAU: Julian year x c)
AU  = 1.495978707e11                # m (IAU 2012)
MPC = 3.0856775814913673e22         # m
U   = 93e9 * LY                     # observable universe diameter ~93 billion ly (comoving)
PL  = 1.616255e-35                  # Planck length, m (CODATA 2018/2022)
TPL = 5.391247e-44                  # Planck time, s (CODATA)
L2_10 = math.log2(10)

print("=== MEASURED LADDER (cuts counted from the observable universe, width = 93 bn ly / 2^N) ===")
print(f"Observable universe diameter = {U:.4e} m")
total = math.log2(U / PL)
print(f"log2(U / Planck length) = {total:.3f}  -> 205 cuts leaves {U/2**205:.4e} m = {U/2**205/PL:.3f} Planck lengths; cut 206 -> {U/2**206/PL:.3f}")
things = [
 ("Laniakea supercluster (520 M ly)", 520e6 * LY),
 ("Laniakea (500 M ly)", 500e6 * LY),
 ("Milky Way -> Andromeda (2.5 M ly)", 2.5e6 * LY),
 ("Milky Way disc (100,000 ly)", 100_000 * LY),
 ("Andromeda disc (~152,000 ly)", 152_000 * LY),
 ("Sun -> Proxima Centauri (4.24 ly)", 4.2465 * LY),
 ("Neptune's orbit, diameter (2 x 30.07 AU)", 2 * 30.07 * AU),
 ("Sun (2 x 695,700 km)", 2 * 695_700e3),
 ("Earth -> Moon (384,400 km)", 384_400e3),
 ("Earth (2 x 6,371 km)", 2 * 6_371e3),
 ("Moon (2 x 1,737.4 km)", 2 * 1_737.4e3),
 ("Mount Everest height (8,849 m)", 8_849.0),
 ("person (1.7 m)", 1.7),
 ("red blood cell (7.8 um)", 7.8e-6),
 ("flu virus (100 nm)", 100e-9),
 ("DNA double helix width (2 nm)", 2.0e-9),
 ("hydrogen atom (2 x Bohr radius)", 2 * 0.529177e-10),
 ("proton (2 x 0.841 fm)", 2 * 0.8408e-15),
 ("collider limit (1e-20 m)", 1e-20),
 ("Planck length", PL),
]
def cuts(size): return math.log2(U / size)
for n, s in things:
    c = cuts(s); nh = math.floor(c)
    print(f"{n:42s} {s:11.4e} m  cuts = {c:7.2f}   at cut {nh}: fills {s/(U/2**nh)*100:5.1f}% of the piece; at cut {nh+1}: {s/(U/2**(nh+1))*100:6.1f}%")
print()
for N in (0, 1, 2, 3, 7, 14, 19, 28, 34, 46, 58, 60, 65, 76, 88, 100, 106, 112, 118, 122, 138, 156, 200, 203, 204, 205, 206):
    w = U / 2 ** N
    print(f"after {N:3d} cuts: {w:.4e} m = {w/LY:.4e} ly = {w/AU:.4e} AU")
p = 1.7
print("person: cuts from universe", round(cuts(p), 2), "| cuts left to Planck", round(math.log2(p / PL), 2), "| share done", round(cuts(p) / total * 100, 1), "%")
print("orders of magnitude: person->universe", round(math.log10(U / p), 2), " person->Planck", round(math.log10(p / PL), 2))
print("proton->Planck cuts", round(math.log2(2 * 0.8408e-15 / PL), 1), "| universe->Earth cuts", round(cuts(2 * 6371e3), 1))
print("cuts left below the collider limit 1e-20 m:", round(total - cuts(1e-20), 1))
print("hydrogen atom / proton =", round((2 * 0.529177e-10) / (2 * 0.8408e-15)))

print()
print("=== THEORY ZONE ===")
# 1) Don Page 2007: inflation expands the universe to be larger than 10^10^10^122 Mpc (one proposed resolution; disputed)
#    log10(size in metres) = 10^(10^122) + log10(Mpc in m): the '+22.5' cannot be seen in a number with 10^122 digits
print("Page: log10(size/m) = 10^(10^122) +", round(math.log10(MPC), 2), " (unit change is invisible)")
print("halving k times lowers log10(size) by k*log10(2) =", round(math.log10(2), 5), "per cut")
for k_exp in (6, 100):
    print(f"  after 10^{k_exp} cuts: log10(size) drops by {math.log10(2):.3f} x 10^{k_exp} = 10^{k_exp + math.log10(math.log10(2)):.2f}  out of 10^(10^122)  -> written form '10^10^10^122' unchanged")
print("cuts from Page's size down to ANYTHING smaller ~ log2(10) x 10^(10^122) =", round(L2_10, 4), "x 10^(10^122)  (> 10^(10^122))")
print("  that count has 10^122 + 1 digits;  atoms in the observable universe ~ 10^80")
age_s = 13.787e9 * 365.25 * 86400
print(f"seconds since the Big Bang (13.787 bn yr) = {age_s:.3e}  -> one cut per second = {age_s:.2e} cuts")
print(f"Planck times since the Big Bang = {age_s/TPL:.2e}  -> one cut per Planck time = that many cuts")
# 2) Tegmark 2003: an identical Hubble volume ~10^(10^115) m away (infinite ergodic space); a copy of you ~10^(10^29) m
print("Tegmark: identical Hubble volume at ~10^(10^115) m; nearest copy of you ~10^(10^29) m")
# 3) Guth: entire universe at least 10^23 times larger than the observed universe (The Inflationary Universe, 1997, pp. 185-186)
n_guth = math.log2(1e23)
print("Guth factor 1e23 -> log2 =", round(n_guth, 2), " -> 77 cuts (2^77 =", f"{2**77:.4e}", ">= 1e23)")
WT = U * 2 ** 77
print(f"theory start width = 93 bn ly x 2^77 = {WT/LY:.4e} ly = {WT:.4e} m  (ratio to observable = {2**77:.3e})")
print(f"  older Wikipedia/Guth-style figure: >= 1.5e34 ly -> log2(1.5e34 ly / 93e9 ly) = {math.log2(1.5e34/93e9):.2f} cuts")
print("cuts from Tegmark's 10^(10^115) m down to the theory start: log2(10) x 10^115 - log2(WT) =", f"{L2_10:.4f}e115 - {math.log2(WT):.1f}  ~ 3.3 x 10^115")
print("  3.32e115 = 3.32e15 googols; one cut per Planck time since the Big Bang covers only", f"{age_s/TPL:.1e}")
print("total cuts theory start -> Planck length = 77 +", round(total, 2), "=", round(77 + total, 2))
# analogy: if the theory-start piece were as wide as Neptune's orbit, the observable universe would be...
nep = 2 * 30.07 * AU
print(f"Neptune-orbit analogy: {nep:.3e} m / 2^77 = {nep/2**77:.3e} m  vs hydrogen atom {2*0.529177e-10:.3e} m  -> {nep/2**77/(2*0.529177e-10):.2f} of an atom's width")
# the observable universe as a fraction of the piece during the last theory cuts
for k in range(66, 78):
    r = 2.0 ** (k - 77)
    print(f"  theory cut {k}: piece = {U*2**(77-k)/LY:.3e} ly; observable universe = {r*100:.3f}% of the piece width")
# Curvature lower bound (context only, not shown as a rung): Planck 2018 TT,TE,EE+lowE+lensing+BAO: Omega_K = 0.0007 +- 0.0019
c_H0 = 299792.458 / 67.66 * 3.2616e6 / 1e9   # Hubble radius in Gly
for ok in (0.0019 * 2 - 0.0007, 0.005):
    Rc = c_H0 / math.sqrt(ok)
    print(f"if closed with |Omega_K| = {ok:.4f}: curvature radius {Rc:.0f} Gly, circumference {2*math.pi*Rc:.0f} Gly = {2*math.pi*Rc/93:.1f} x 93 Gly -> {math.log2(2*math.pi*Rc/93):.1f} cuts above the observable universe")
