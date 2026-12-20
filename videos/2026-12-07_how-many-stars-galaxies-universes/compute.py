"""All derived numbers for the Dec 7, 2026 Short: How Many Stars, Galaxies... and Universes Are There?
Run: python3 compute.py > compute_output.txt   (inputs are the sourced figures listed in facts.md)"""
import math
YEAR_S = 365.25 * 86400            # Julian year in seconds
AGE_UNIVERSE_YR = 13.8e9           # NASA/JPL Planck release (13.8 billion years)

def yrs(n): return n / YEAR_S
print("== 1. Counting at one per second ==")
for label, n in [("naked-eye stars above you at once (S&T, Yale BSC half-sky)", 4548),
                 ("naked-eye stars, whole sky (Yale BSC to mag 6.5)", 9096),
                 ("Milky Way low estimate", 100e9), ("Milky Way high estimate", 400e9),
                 ("galaxies, low (Hubble-era ~100 bn)", 100e9), ("galaxies ~200 bn", 200e9), ("galaxies 2 trillion (Conselice 2016)", 2e12),
                 ("stars in the observable universe, ESA low 1e22", 1e22), ("stars, NASA 'up to one septillion' 1e24", 1e24)]:
    s = n
    if s < 86400: print(f"{label}: {n:,.0f} s = {s/60:.1f} min = {s/3600:.2f} h")
    else:
        y = yrs(s); print(f"{label}: {n:.3g} s = {y:,.0f} years = {y/AGE_UNIVERSE_YR:,.3g} x the age of the universe")

print("\n== 2. Gaia DR4 share of the Milky Way's stars ==")
gaia_main = 2_000_033_276          # gaia_source rows, ESA Gaia DR4 content page
for tot in (100e9, 200e9, 400e9):
    print(f"{gaia_main:,} / {tot:.0e} = {100*gaia_main/tot:.2f} %  (unmapped: {100-100*gaia_main/tot:.2f} %)")
print("ESA factsheet / DLR: 'about 1 percent' (i.e. ~200 bn stars assumed) -> script says 'roughly one percent'")
print("1-in-100 grid: 1 lit square of 100 = 1.00 %")

print("\n== 3. Hubble Ultra Deep Field ==")
sky_deg2 = 4 * math.pi * (180 / math.pi) ** 2
sky_arcmin2 = sky_deg2 * 3600
hudf_area = 11.0                   # arcmin^2, Beckwith et al. 2006
hudf_side_arcsec = 200.0           # ACS field ~200" on a side (sqrt(11 arcmin^2) = 3.32')
print(f"whole sky = {sky_deg2:,.2f} deg^2 = {sky_arcmin2:,.0f} arcmin^2")
print(f"sky / HUDF area = {sky_arcmin2/hudf_area:,.0f} patches  (about 13.5 million)")
print(f"10,000 galaxies x that = {10000*sky_arcmin2/hudf_area:.3g} galaxies  (within the 100-200 billion classic range)")
print(f"sqrt(11 arcmin^2) = {math.sqrt(hudf_area):.2f} arcmin a side")
for moon in (29.4, 31.1, 33.5):    # full Moon angular diameter range / mean, arcmin
    print(f"HUDF side / Moon diameter ({moon}'): {math.sqrt(hudf_area)/moon:.3f}  (NASA/ESA: 'one-tenth the diameter of the full Moon')")
print("Drawn to scale in the video: square side = 0.107 x Moon diameter (mean Moon 31.1')")

print("\n== 4. Galaxy-count range ==")
print(f"2 trillion / 200 billion = {2e12/200e9:.0f}x   (NASA 2016: 'at least 10 times more')")
print(f"Conselice et al. 2016: 2.0 (+0.7 / -0.6) x 10^12 -> {1.4e12:.2g} to {2.7e12:.2g}")

print("\n== 5. Total stars (ESA's simple estimate) ==")
print(f"1e11 stars per galaxy x 1e11 galaxies = {1e11*1e11:.0e};  x 1e12 galaxies = {1e11*1e12:.0e}")
print(f"ESA: 10^22 to 10^24;  NASA: 'up to one septillion' = 10^24 = 1 followed by 24 zeros: {10**24:,}")
print(f"digits in 10^24: {len(str(10**24))} (a 1 and {len(str(10**24))-1} zeros)")

print("\n== 6. Ladder ratios (for the on-screen strip) ==")
print(f"Milky Way stars / naked-eye stars at once: {100e9/4548:,.0f}x to {400e9/4548:,.0f}x")
print(f"septillion / Milky Way: {1e24/400e9:.3g} to {1e24/100e9:.3g}")
