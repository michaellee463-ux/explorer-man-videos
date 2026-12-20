"""Derived numbers for 'How Many Times Can You Cut the Universe in Half?' (sources in facts.md)."""
import math
LY = 9.4607304725808e15            # m (IAU: Julian year x c)
AU = 1.495978707e11                # m (IAU 2012)
U  = 93e9 * LY                     # observable universe diameter ~93 billion ly (Britannica, Astronomy)
PL = 1.616255e-35                  # Planck length (CODATA 2018; Caltech table 1.616e-35; Fermilab 1.6e-35)
things = [
 ("Laniakea supercluster", 500e6 * LY),        # ~500 million ly (U. Hawaii; Tully+2014 Nature ~160 Mpc)
 ("Milky Way", 100_000 * LY),                   # ~100,000 ly (NASA Imagine, Chandra)
 ("Sun to Proxima Centauri", 4.24 * LY),        # 4.24 ly (NASA)
 ("Neptune's orbit (diameter)", 2 * 30.07 * AU),# 30.07 AU (NASA fact sheet)
 ("Sun", 2 * 695_700e3),                        # NASA fact sheet radius 695,700 km
 ("Earth", 2 * 6_371e3),                        # NASA fact sheet mean radius 6,371 km
 ("person (1.7 m)", 1.7),                       # illustrative adult height
 ("red blood cell", 7.8e-6),                    # Britannica 7.8 um; BioNumbers 7.7 um
 ("flu virus", 100e-9),                         # 80-120 nm (BU sheet; BioNumbers 85-120 nm)
 ("hydrogen atom", 2 * 0.529177e-10),           # 2 x Bohr radius (CODATA); typical atoms radius 1-2 A (Britannica)
 ("proton", 2 * 0.8408e-15),                    # charge radius 0.841 fm (PDG / CODATA 2022)
 ("Planck length", PL),
]
def cuts(size): return math.log2(U / size)
print(f"Universe diameter = {U:.4e} m")
print(f"Total cuts to Planck length: log2(U/PL) = {cuts(PL):.2f}  -> {math.ceil(cuts(PL))} cuts to get BELOW it")
for n, s in things:
    print(f"{n:28s} {s:11.4e} m   cuts = {cuts(s):7.2f}")
# piece size after N cuts
for N in (1, 10, 20, 50, 89, 100, 139, 150, 200, 205, 206):
    print(f"after {N:3d} cuts piece = {U/2**N:.4e} m")
# person vs extremes, in orders of magnitude
p = 1.7
print("orders of magnitude person->universe", round(math.log10(U/p), 2), " person->Planck", round(math.log10(p/PL), 2))
print("cuts universe->person", round(cuts(p), 1), " person->Planck", round(math.log2(p/PL), 1))
print("cuts proton->Planck", round(math.log2(2*0.8408e-15/PL), 1))
print("fraction of all cuts done at the proton", round(cuts(2*0.8408e-15)/cuts(PL)*100, 1), "%")
# 2^205 for context
print("2^205 =", f"{2**205:.3e}", " 2^206 =", f"{2**206:.3e}", " ratio U/PL =", f"{U/PL:.3e}")
# with Caltech/Fermilab Planck values the answer is the same
for pl in (1.61605e-35, 1.6e-35):
    print("Planck", pl, "cuts", round(cuts(pl), 2))
# robustness: universe 90-94 bn ly
for g in (90e9, 94e9):
    print("U", g, "cuts", round(math.log2(g*LY/PL), 2))
# number of pieces if you kept ALL halves (2^205 pieces of Planck-length width) is meaningless; skip.
# folding paper comparison skipped.
# deepest probe: CMS/LHC, quarks not larger than ~1e-20 m (CERN); Fermilab: < ~0.001 proton size
for probe in (1e-20, 0.001 * 2 * 0.8408e-15):
    print(f"probe {probe:.2e} m  cuts = {cuts(probe):.1f}   cuts left to Planck = {cuts(PL)-cuts(probe):.1f}")
# on-screen waypoints (piece width after N cuts)
for N in (28, 53, 74, 101, 110):
    print(f"waypoint cut {N}: {U/2**N:.3e} m  = {U/2**N/LY:.1f} ly" if N < 40 else f"waypoint cut {N}: {U/2**N:.3e} m")
print("universe->Earth cuts", round(cuts(2*6371e3),1), " proton->Planck cuts", round(math.log2(2*0.8408e-15/PL),1))
# nucleus vs atom (hydrogen): ratio and on a 100 m football field
ratio = (2 * 0.529177e-10) / (2 * 0.8408e-15)
print(f"hydrogen atom / proton = {ratio:,.0f}; on a 100 m field the nucleus = {100/ratio*1000:.2f} mm (grain of sand ~0.06-2 mm)")
