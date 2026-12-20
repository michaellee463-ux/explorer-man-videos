"""Derived figures for 'Every planet at the Moon's distance' (Explorer Man, 2026-12-04).
Inputs: NASA NSSDCA planetary fact sheets (equatorial diameters), NASA Saturnian ring fact sheet, NASA Moon/Sun fact sheets."""
import math
D_MOON_ORBIT = 384_400          # km, mean Earth–Moon distance (NASA Moon fact sheet)
MOON = 3_475                    # km Moon diameter (NASA: 3475)
bodies = {  # equatorial diameter, km (NASA NSSDCA fact sheets)
 'Mercury': 4_879, 'Venus': 12_104, 'Mars': 6_792, 'Jupiter': 142_984, 'Saturn (planet)': 120_536,
 'Uranus': 51_118, 'Neptune': 49_528}
A_RING_OUTER_R = 136_775        # km, outer edge of Saturn's A ring (NASA Saturnian rings fact sheet)
SUN_R = 695_700                 # km, solar radius (NASA Sun fact sheet / IAU nominal)
M_JUP_EARTHS = 317.83           # Jupiter mass in Earth masses (NASA Jupiter fact sheet ratio)
def ang(d): return math.degrees(2 * math.atan(d / 2 / D_MOON_ORBIT))
m = ang(MOON); print(f"Moon angular diameter at mean distance: {m:.3f} deg")
for k, d in bodies.items():
    a = ang(d); print(f"{k:16s} {d:>8,} km -> {a:6.2f} deg = {a/m:5.1f} x Moon's width; sky area {(a/m)**2:,.0f} x full Moon")
ring = math.degrees(2 * math.atan(A_RING_OUTER_R / D_MOON_ORBIT))
print(f"Saturn's main rings (A-ring outer edge, edge to edge {2*A_RING_OUTER_R:,} km): {ring:.1f} deg = {ring/m:.1f} x Moon; fraction of horizon-to-zenith (90 deg): {ring/90:.0%}")
print(f"Jupiter in 10-deg fists: {ang(142984)/10:.2f}; Saturn rings in fists: {ring/10:.2f}")
bary = D_MOON_ORBIT / (1 + M_JUP_EARTHS)
print(f"Earth–Jupiter barycenter from Jupiter's centre at 384,400 km: {bary:,.0f} km (Jupiter eq. radius 71,492 km) -> inside Jupiter: {bary < 71_492}")
print(f"Sun radius {SUN_R:,} km vs Moon's orbit radius {D_MOON_ORBIT:,} km: ratio {SUN_R/D_MOON_ORBIT:.2f}; Sun diameter / Moon-orbit diameter = {SUN_R/D_MOON_ORBIT:.2f}")
print(f"Sun surface would be {SUN_R - D_MOON_ORBIT:,} km beyond the Moon's orbit (if Sun centred on Earth)")
print(f"Sun diameter {2*SUN_R:,} km vs Moon orbit diameter {2*D_MOON_ORBIT:,} km")
