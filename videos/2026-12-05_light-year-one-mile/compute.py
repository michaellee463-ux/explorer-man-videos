# Explorer Man 2026-12-05: scale model with Earth-Sun distance (1 AU) = 1 inch
AU = 149_597_870_700.0            # m, exact (IAU 2012 B2)
c = 299_792_458.0                 # m/s, exact (NIST)
JY = 365.25*86400                 # Julian year, s (IAU light-year definition)
LY = c*JY                          # m
INCH = 0.0254; MILE = 1609.344; FOOT = 0.3048   # exact (NIST)
k = INCH/AU                        # model metres per real metre
print("AU per light-year:", LY/AU)
print("inches per mile:", MILE/INCH)
print("1 ly in model (miles):", LY*k/MILE, " error vs 1 mile %:", (LY*k/MILE-1)*100)
print("scale 1 :", AU/INCH)
sun_d = 1_392_700e3; earth_d = 12_756e3; moon_dist = 384_400e3; jup_au=5.2; nep_au=30.07
print("Sun diameter in model mm:", sun_d*k*1000)
print("Earth diameter in model micrometres:", earth_d*k*1e6)
print("Moon distance in model mm:", moon_dist*k*1000)
print("Jupiter (5.2 AU) inches:", jup_au, " Neptune inches:", nep_au, "= ft", nep_au*INCH/FOOT)
voy_au = 173.1   # 1 light-day (Nov 18 2026) = c*86400/AU
print("1 light-day in AU:", c*86400/AU)
print("Voyager 1 ~1 light-day in model ft:", c*86400*k/FOOT)
t_inch = AU/c
print("light time 1 AU (s, min):", t_inch, t_inch/60)
v_model = c*k
print("model light speed m/s:", v_model, " mm/s:", v_model*1000, " miles/year:", v_model*JY/MILE, " mph:", v_model*3600/MILE)
walk_mph = 3.0
print("walking 3 mph is x faster:", walk_mph/(v_model*3600/MILE), " walk a mile minutes:", 60/walk_mph)
for name, ly in [("Proxima Centauri", 4.2465), ("Milky Way diameter", 100_000), ("Andromeda", 2_500_000), ("Observable universe diameter", 93e9)]:
    mi = ly*LY*k/MILE
    print(f"{name}: {ly} ly -> {mi:,.1f} model miles")
prox_mi = 4.2465*LY*k/MILE
print("Proxima walk at 3 mph hours:", prox_mi/3)
earth_circ_mi = 40_075.017e3/MILE; moon_mi = moon_dist/MILE
print("Earth equator circumference mi:", earth_circ_mi, " MW / circumference:", 100_000*LY*k/MILE/earth_circ_mi)
print("Moon distance mi:", moon_mi, " Andromeda / Moon dist:", 2.5e6*LY*k/MILE/moon_mi)
print("AU in miles:", AU/MILE, " universe model / real AU:", 93e9*LY*k/AU)
