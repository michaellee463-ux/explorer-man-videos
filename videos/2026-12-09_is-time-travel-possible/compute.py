"""All derived figures for 'Is Time Travel Possible?' (Explorer Man long-form, 2026-12-09). Run: python3 compute.py > compute_output.txt"""
import math
c = 299_792_458.0; GM = 3.986004418e14; R_E = 6.371e6; DAY = 86400.0; YEAR = 365.25 * DAY
print("== constants: c = 299,792,458 m/s; GM_Earth = 3.986004418e14 m^3/s^2; mean Earth radius 6,371 km")

print("\n== 1. Space station clock rate vs the ground (circular orbit; ground rotation ignored, < 1.3e-12)")
for h_km in (350, 400, 408, 420):
    r = R_E + h_km * 1e3; v = math.sqrt(GM / r)
    sr = -v * v / (2 * c * c); gr = GM / (c * c) * (1 / R_E - 1 / r); net = sr + gr
    print(f"   altitude {h_km} km: speed {v:,.0f} m/s = {v*3.6:,.0f} km/h = {v*2.236936:,.0f} mph; speed term {sr:.3e}; gravity term {gr:+.3e}; net {net:.3e}"
          f" -> {-net*DAY*1e6:.1f} microseconds behind per day; 6 months (182.6 d) {-net*182.625*DAY*1e3:.2f} ms; 1 year {-net*YEAR*1e3:.2f} ms; 1,000 d {-net*1000*DAY*1e3:.1f} ms; 1,111 d {-net*1111*DAY*1e3:.1f} ms")
h = 408e3; r = R_E + h; v = math.sqrt(GM / r); net = -v * v / (2 * c * c) + GM / (c * c) * (1 / R_E - 1 / r)
rec_days = 1110 + (14 + 57 / 60) / 24
print(f"   Kononenko total {rec_days:.3f} days (1,110 d 14 h 57 min) at ~408 km: {-net*rec_days*DAY:.4f} s  (about 0.03 s; 1/{1/(-net*rec_days*DAY):.0f} of a second)")
print(f"   NASA: 'five miles per second' = {5*1609.344:,.0f} m/s; 17,500 mph = {17500*0.44704:,.0f} m/s")

print("\n== 2. GPS (Ashby 2003): satellite clocks +45.7 (gravity) -7.2 (speed) = about +38 microseconds/day vs the ground")
a = 26_561_750.0; v = math.sqrt(GM / a); sr = -v * v / (2 * c * c); gr = GM / (c * c) * (1 / R_E - 1 / a)
print(f"   orbit radius {a/1e3:,.0f} km (altitude {a/1e3-6371:,.0f} km): speed {v:,.0f} m/s = {v*3.6:,.0f} km/h; speed term {sr*DAY*1e6:+.1f} us/day; gravity term {gr*DAY*1e6:+.1f} us/day; net {(sr+gr)*DAY*1e6:+.1f} us/day")
print(f"   38 microseconds x c = {38e-6*c/1e3:.1f} km of range error per day if it were left uncorrected")
print(f"   to scale: GPS orbit radius = {a/R_E:.2f} Earth radii; ISS orbit radius (408 km) = {(R_E+408e3)/R_E:.3f} Earth radii")

print("\n== 3. Head vs feet (NIST 2010: 1 ft higher over 79 years ~ 90 billionths of a second)")
g = 9.80665; dh = 0.3048
print(f"   g*h/c^2 for h = 1 ft: {g*dh/c**2:.3e}; x 79 years = {g*dh/c**2*79*YEAR*1e9:.0f} ns   | for 33 cm: {g*0.33/c**2:.2e}; 1 mm: {g*1e-3/c**2:.2e}")
print(f"   a 1.7 m tall person standing for 79 years: head ahead of feet by {g*1.7/c**2*79*YEAR*1e9:.0f} ns (if upright the whole time)")

print("\n== 4. Muons: mean lifetime 2.197 microseconds (PDG)")
tau = 2.1969811e-6; m_mu = 0.1056584  # GeV
print(f"   c * tau = {c*tau:.0f} m (range in one lifetime with no time dilation)")
for E in (2.0, 4.0, 6.0):
    gam = E / m_mu; beta = math.sqrt(1 - 1 / gam**2)
    print(f"   E = {E} GeV: gamma = {gam:.0f}, speed = {beta*100:.3f}% of c, mean range = {gam*beta*c*tau/1e3:.1f} km; survive 15 km: {math.exp(-15e3/(gam*beta*c*tau))*100:.0f}%  (no dilation: e^-{15e3/(c*tau):.1f} = {math.exp(-15e3/(c*tau)):.1e})")

print("\n== 5. LHC protons (CERN: nominal 6.8 TeV per beam; 0.999999991 c at 7 TeV)")
mp = 0.93827208816  # GeV
for E in (6500.0, 6800.0, 7000.0):
    gam = E / mp; beta = math.sqrt(1 - 1 / gam**2)
    print(f"   {E/1e3} TeV: gamma = {gam:,.0f}; speed = {beta*100:.8f}% of c ({(1-beta)*c:.2f} m/s slower than light); 1 s of proton time = {gam:,.0f} s = {gam/3600:.2f} h on Earth")

print("\n== 6. Ship accelerating at 1 g, turning round halfway and braking (formula: UCR Physics FAQ, 'The Relativistic Rocket')")
ly = c * YEAR; cg = c / g / YEAR
print(f"   c/g = {cg:.4f} years")
for name, d in (("Proxima Centauri", 4.25), ("centre of the Milky Way", 26_000), ("Andromeda (2.0 million ly, FAQ row)", 2.0e6), ("Andromeda (2.5 million ly)", 2.5e6), ("Andromeda (2.537 million ly)", 2.537e6)):
    T = 2 * cg * math.acosh(d / (2 * cg) + 1); t = 2 * cg * math.sinh(T / (2 * cg)); vmax = math.tanh(T / (2 * cg)); gmax = math.cosh(T / (2 * cg))
    print(f"   {name}: ship time {T:.2f} yr; Earth time {t:,.2f} yr; top speed {vmax*100:.10f}% c; peak gamma {gmax:,.0f}")

print("\n== 7. Star S2 at closest approach to Sgr A* (ESO eso1825: < 20 billion km, > 25 million km/h, ~4 million solar masses)")
GMsun = 1.32712440018e20; M = 4.1e6 * GMsun; rp = 120 * 1.495978707e11; vp = 7650e3
print(f"   120 au = {rp/1e12:.1f} billion km; 7,650 km/s = {vp*3.6/1e6:.1f} million km/h = {vp/c*100:.2f}% c")
print(f"   gravitational redshift GM/(r c^2) = {M/(rp*c*c):.2e} ({M/(rp*c*c)*c/1e3:.0f} km/s); transverse Doppler v^2/(2c^2) = {vp**2/(2*c*c):.2e} ({vp**2/(2*c*c)*c/1e3:.0f} km/s); total ~{(M/(rp*c*c)+vp**2/(2*c*c))*c/1e3:.0f} km/s (GRAVITY 2018: ~200 km/s)")
print(f"   clock at S2's closest point runs slow by {(M/(rp*c*c)+vp**2/(2*c*c))*100:.3f}% vs far away = {(M/(rp*c*c)+vp**2/(2*c*c))*3600:.1f} s per hour")

print("\n== 8. Earth's centre vs surface (Uggerhoj, Mikkelsen & Faye 2016: 2.5 years; uniform-density estimate below)")
age = 4.54e9
print(f"   uniform density: potential difference centre-surface = GM/(2R) -> rate {GM/(2*R_E*c*c):.3e} x 4.54 billion yr = {GM/(2*R_E*c*c)*age:.2f} yr (paper: ~1.6 yr homogeneous, 2.5 yr with the real density profile)")

print("\n== 9. Hafele-Keating 1971: eastward -59 +/- 10 ns, westward +273 +/- 7 ns (measured); predicted -40 +/- 23 and +275 +/- 21 ns")
print(f"   59 ns of light travel = {59e-9*c:.1f} m")

print("\n== 10. Video-length line: at one second per second")

print("\n== 11. On-screen graph and ladder values")
for v in (0.5, 0.9, 0.99, 0.995):
    print(f"   time-stretch factor (gamma) at {v*100:g}% of light speed = {1/math.sqrt(1-v*v):.3f}")
print("   ladder positions (seconds, log10): " + "; ".join(f"{n} = {s:.3g} s (log10 {math.log10(s):.2f})" for n, s in (
    ("jet 1971, 59 ns", 59e-9), ("ISS 6 months", 2.852e-10 * 0.5 * YEAR), ("Kononenko 1,110 d 14 h 57 min", 2.852e-10 * (1110 * DAY + 14 * 3600 + 57 * 60)),
    ("LHC proton, 1 s of its own time", 7247.0), ("1 g ship to Andromeda, 2.5 million yr", 2.5e6 * YEAR))))
print(f"   wormhole example on screen: mouth A clock 10 years, mouth B clock 1 year -> step out 10 - 1 = {10 - 1} years earlier (example numbers only)")
print(f"   GPS on screen: -7 + 45 = {-7 + 45} millionths of a second per day (unrounded -7.2 + 45.7 = +38.5)")
