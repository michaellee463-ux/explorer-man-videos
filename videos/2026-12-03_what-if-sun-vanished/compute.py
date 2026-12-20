"""Derived numbers for 'What If the Sun Vanished?' (Explorer Man, 2026-12-03). Inputs: IAU / NASA fact sheets (see facts.md)."""
import math
c = 299_792.458                 # km/s (exact, SI)
AU = 149_597_870.7              # km (IAU 2012)
# Earth: NASA Earth fact sheet
e_peri, e_aph, v_earth = 147.095e6, 152.100e6, 29.78   # km, km, km/s
# Jupiter / Saturn: NASA fact sheets (perihelion, semimajor axis)
j_peri, j_a = 740.595e6, 778.479e6
s_peri, s_a = 1352.555e6, 1432.041e6
moon = 384_400                  # km mean Earth-Moon distance
G, M_earth = 6.674e-11, 5.9722e24
proxima_ly, ly_km = 4.2465, 9.4607e12

def mmss(s): return f"{int(s//60)} min {s%60:.1f} s"
print("Sunlight travel time, mean 1 AU:", round(AU/c,1), "s =", mmss(AU/c))
print("  perihelion (early Jan):", mmss(e_peri/c), "| aphelion (early Jul):", mmss(e_aph/c))
print("  on Dec 3 (~0.9858 AU, JPL Horizons-level approx):", mmss(0.9858*AU/c))
print()
print("Earth orbital speed:", v_earth, "km/s =", round(v_earth*3600), "km/h =", round(v_earth*3600/1.609344), "mph")
day = v_earth*86400
print("Straight-line distance per day:", round(day/1e6,3), "million km =", round(day/moon,1), "Earth-Moon distances")
print("Per year:", round(v_earth*86400*365.25/1e6), "million km =", round(v_earth*86400*365.25/AU,2), "AU")
print("Years to cover the distance to Proxima Centauri at that speed:", round(proxima_ly*ly_km/v_earth/86400/365.25))
print()
# Moon stays bound to Earth: orbital speed vs escape speed from Earth at the Moon's distance
v_moon = 2*math.pi*moon/(27.321661*86400)
v_esc = math.sqrt(2*G*M_earth/(moon*1e3))/1e3
print("Moon orbital speed:", round(v_moon,3), "km/s; escape speed at Moon's distance:", round(v_esc,3), "km/s -> stays bound:", v_moon < v_esc)
print("Full Moon goes dark after us by (2 x Moon distance / c):", round(2*moon/c,2), "s")
print()
# A planet near opposition keeps shining after we lose the Sun. Extra delay = path Sun->planet->Earth minus Sun->Earth.
def extra(dp, de):  # opposition (planet directly behind Earth) = minimum possible delay
    return ((dp) + (dp-de) - de)/c
for name, peri, a in (("Jupiter", j_peri, j_a), ("Saturn", s_peri, s_a)):
    worst = extra(peri, e_aph)   # smallest delay possible (planet at perihelion, Earth at aphelion, opposition)
    typ = extra(a, AU)
    print(f"{name}: keeps shining at least {worst/60:.1f} min ({worst/3600:.2f} h); typical at opposition {typ/60:.1f} min ({typ/3600:.2f} h); "
          f"sunlight reaching it left the Sun {a/c/60:.0f} min earlier (mean)")
print()
print("Speed of gravity vs light (GW170817 + GRB 170817A): fractional difference between -3e-15 and +7e-16")
