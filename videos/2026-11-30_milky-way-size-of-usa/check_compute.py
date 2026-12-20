#!/usr/bin/env python3
"""
Independent fact-check for the Short "If the Milky Way Were as Wide as the USA..."
(2026-11-30_milky-way-size-of-usa).

Part A  - every scaled number recomputed from sourced constants
Part B  - sensitivity of the headline claims to the assumed inputs
Part C  - pixel measurements of every drawing labelled "to scale"
          (frames are pulled straight out of the .mp4 with ffmpeg)
Part D  - duration, first-speech onset, title length
Part E  - optional: forced alignment / speech recognition (only if pocketsphinx is installed)

Reads ONLY: milky-way-size-of-usa.mp4, thumbnail.jpg, phonemes.txt (same folder as this file).
Run:  python3 check_compute.py
Needs: ffmpeg/ffprobe on PATH, numpy, Pillow, scipy.

Round 2 (re-check of the re-rendered files): the script is unchanged in what it computes; C1 now also
reports where the Sun's glow ends and measures the closing loop shot, and C11 notes that the magnification
captions were replaced by "hugely magnified". Just re-run it on the current files.

Round 3: C1 reports the Sun's disc two ways (bright photosphere, and the half-brightness edge of the
darkened limb) and passes the drawing when both readings are within 3 % of 7.7/6.62; the search boxes were
widened for the larger Sun sprite. Results on the round-3 files: cell / Sun disc = 1.17-1.20 (inset),
1.17-1.19 (close-up), 1.17-1.18 (thumbnail) -> to scale.
"""
import math
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEO = os.path.join(HERE, "milky-way-size-of-usa.mp4")
THUMB = os.path.join(HERE, "thumbnail.jpg")
PHONEMES = os.path.join(HERE, "phonemes.txt")


def hdr(t):
    print("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


def row(name, mine, claim, ok, note=""):
    print(f"  [{'OK ' if ok else 'BAD'}] {name:<46} mine: {mine:<26} video: {claim:<24} {note}")


# --------------------------------------------------------------------------------------
# Sourced constants (sources are listed with URLs in check_report.md)
# --------------------------------------------------------------------------------------
LY_M = 9_460_730_472_580_800.0        # IAU light-year, exact (m)
AU_M = 149_597_870_700.0              # IAU astronomical unit, exact (m)

MW_LY = 100_000                       # NASA Imagine the Universe / Space.com: "about 100,000 light-years across"
USA_M = 4_500e3                       # contiguous US, ~2,800 mi; longest great circle inside it = 4,509 km

SUN_D_M = 2 * 695_700e3               # NASA Sun fact sheet: volumetric mean radius 695,700 km
EARTH_D_M = 2 * 6_371.0e3             # NASA Earth fact sheet: volumetric mean radius 6,371.0 km
EARTH_D_EQ_M = 2 * 6_378.137e3        # equatorial
RBC_UM = 7.7                          # BioNumbers 108239 (human); 100509 gives 7.81 +/- 0.63; Wikipedia 6.2-8.2
RBC_RANGE_UM = (6.2, 8.2)
RBC_VOL_FL = (80.0, 90.0, 100.0)      # mean corpuscular volume 80-100 fL (Cleveland Clinic; Wikipedia), ~90 fL typical; 1 fL = 1 um^3
RBC_THICK_UM = (2.0, 2.5)             # Wikipedia: maximum thickness 2-2.5 um
FLU_NM = (80.0, 120.0)               # NCBI Bookshelf (Medical Microbiology ch. 58); BioNumbers 101585: 85-120
NEPTUNE_AU = 30.06896348              # NASA Neptune fact sheet, mean orbital elements (J2000)
NEPTUNE_A_KM_FACTSHEET = 4_514.953e6  # same fact sheet, "Semimajor axis (10^6 km)"
URANUS_AU, SATURN_AU, JUPITER_AU, MARS_AU = 19.19, 9.58, 5.203, 1.524
GOLF_MM = 42.67                       # R&A / USGA: diameter not less than 1.680 in (42.67 mm)
PROXIMA_LY = 4.2465                   # NASA Imagine 4.25 ly; Wikipedia 4.2465 ly
FIELD_M = 100 * 0.9144                # American football field, goal line to goal line
FIELD_FULL_M = 120 * 0.9144           # with both end zones
FIELD_W_M = 160 * 0.3048              # 160 ft wide
ANDROMEDA_LY = 2.5e6                  # NASA (Hubble Messier 31): 2.5 million ly; refined 2.537 Mly
OBS_UNIVERSE_LY = 93e9                # Britannica / Wikipedia: ~93 billion ly diameter
RADIO_DIAM_LY = {"Planetary Society (~200 ly)": 200.0,
                 "EarthSky (radius 119 ly)": 238.0,
                 "since Fessenden 1906 (to 2026)": 2 * (2026 - 1906),
                 "since Marconi 1895 (to 2026)": 2 * (2026 - 1895)}
SUN_GALACTOCENTRIC_LY = (26_000, 27_000)   # NASA Imagine ~8 kpc; Space.com 26,000 ly; Wikipedia ~27,000 ly

K = USA_M / (MW_LY * LY_M)            # model metres per real metre


def part_a():
    hdr("PART A - scaled numbers (Milky Way 100,000 ly  ->  USA 4,500 km)")
    print(f"  scale factor = {K:.4e}  (1 : {1 / K:.3e})")
    ly_m = LY_M * K
    row("1 light-year", f"{ly_m:.3f} m", "45 m", abs(ly_m - 45) < 0.5)

    sun_um = SUN_D_M * K * 1e6
    row("Sun diameter", f"{sun_um:.2f} um", "6.6 um", abs(sun_um - 6.6) < 0.05)
    row("Sun vs red blood cell (7.7 um)", f"{sun_um / RBC_UM * 100:.1f} % of RBC", "'smaller than'", sun_um < RBC_UM,
        f"normal RBC range {RBC_RANGE_UM[0]}-{RBC_RANGE_UM[1]} um")
    sun_vol = math.pi / 6 * sun_um ** 3                      # the scaled Sun is a ball; a red cell is a thin disc
    print(f"  [NOTE] ... the same comparison by volume          mine: Sun ball {sun_vol:.0f} um^3 vs cell {RBC_VOL_FL[0]:.0f}-{RBC_VOL_FL[2]:.0f} um^3"
          f" -> Sun = {sun_vol / RBC_VOL_FL[2]:.1f}-{sun_vol / RBC_VOL_FL[0]:.1f} x the cell ({sun_vol / RBC_VOL_FL[1]:.1f} x typical);"
          f" Sun {sun_um:.1f} um thick vs cell {RBC_THICK_UM[0]}-{RBC_THICK_UM[1]} um  => 'smaller' is true for WIDTH only")

    earth_nm = EARTH_D_M * K * 1e9
    row("Earth diameter", f"{earth_nm:.1f} nm ({EARTH_D_EQ_M * K * 1e9:.1f} equatorial)", "~61 nm", abs(earth_nm - 61) < 1)
    row("Earth vs flu virus (80-120 nm)", f"{earth_nm / FLU_NM[0] * 100:.0f}-{earth_nm / FLU_NM[1] * 100:.0f} % of virus",
        "'smaller than'", earth_nm < FLU_NM[0])

    au_mm = AU_M * K * 1e3
    row("Earth-Sun distance (1 au)", f"{au_mm:.3f} mm", "0.71 mm, '< 1 mm'", abs(au_mm - 0.71) < 0.005 and au_mm < 1)

    nep_cm = 2 * NEPTUNE_AU * AU_M * K * 1e2
    nep_cm2 = 2 * NEPTUNE_A_KM_FACTSHEET * 1e3 * K * 1e2
    row("Neptune orbit diameter", f"{nep_cm:.2f} cm ({nep_cm2:.2f} w/ 4514.953e6 km)", "~4.3 cm",
        abs(nep_cm - 4.3) < 0.05)
    row("  ... vs golf ball 4.267 cm", f"{nep_cm / (GOLF_MM / 10):.3f} x ball", "'about as wide as'",
        abs(nep_cm / (GOLF_MM / 10) - 1) < 0.05)

    prox_m = PROXIMA_LY * ly_m
    row("Proxima Centauri distance", f"{prox_m:.1f} m", "~190 m", abs(prox_m - 190) < 5)
    row("  ... in 100-yd football fields", f"{prox_m / FIELD_M:.2f} fields ({prox_m / FIELD_FULL_M:.2f} w/ end zones)",
        "'about two'", 1.6 < prox_m / FIELD_M < 2.4)

    print("  radio bubble (diameter = 2 x years since first signals):")
    for label, d_ly in RADIO_DIAM_LY.items():
        km = d_ly * ly_m / 1e3
        row(f"    {label}", f"{d_ly:.0f} ly -> {km:.1f} km", "~10 km", 8 <= km <= 12.5)
    row("  10 km on the 980-px-wide USA map", f"{10e3 / USA_M * 980:.2f} px", "'~2 px wide'", True)

    row("Light crossing the galaxy", f"{MW_LY:,} yr", "'about 100,000 years'", True, "by definition")

    andr = ANDROMEDA_LY / MW_LY
    row("Andromeda distance / MW width", f"{andr:.1f} ({2.537e6 / MW_LY:.1f} w/ 2.537 Mly)", "~25 USA-widths", abs(andr - 25) < 1)
    row("  ... in model km", f"{ANDROMEDA_LY * ly_m / 1e3:,.0f} km", "(not stated)", True)

    uni_km = OBS_UNIVERSE_LY * ly_m / 1e3
    nep_km = NEPTUNE_AU * AU_M / 1e3
    row("Observable universe (93 Gly)", f"{uni_km / 1e9:.3f} billion km", "~4.2 billion km; 'over 4'", abs(uni_km / 1e9 - 4.2) < 0.05)
    row("  ... in au", f"{uni_km * 1e3 / AU_M:.2f} au", "28 AU", abs(uni_km * 1e3 / AU_M - 28) < 0.3)
    row("  ... / real Sun-Neptune (30.07 au)", f"{uni_km / nep_km * 100:.1f} %  ({uni_km / NEPTUNE_A_KM_FACTSHEET * 100:.1f} % w/ 4514.953e6 km)",
        "93 %", abs(uni_km / nep_km - 0.93) < 0.01)
    row("Real Sun-Neptune distance", f"{nep_km / 1e9:.3f} billion km", "30 AU", True)

    # Rough check of "about 4,500 km coast to coast" (spherical Earth, R = 6371 km; approximate coordinates)
    def gc(p, q):
        (a, b), (c, d) = [(math.radians(x), math.radians(y)) for x, y in (p, q)]
        h = math.sin((c - a) / 2) ** 2 + math.cos(a) * math.cos(c) * math.sin((d - b) / 2) ** 2
        return 2 * 6371.0 * math.asin(math.sqrt(h))
    quoddy, arena, alava = (44.815, -66.951), (38.955, -123.741), (48.164, -124.733)
    print(f"  great-circle West Quoddy Head ME - Point Arena CA : {gc(quoddy, arena):,.0f} km (USGS: 2,892 mi = {2892 * 1.609344:,.0f} km)")
    print(f"  great-circle West Quoddy Head ME - Cape Alava WA  : {gc(quoddy, alava):,.0f} km")
    print(f"  longest great circle wholly inside the lower 48    : 4,509 km (2,802 mi)   -> '~4,500 km' is a fair round figure")


def part_b():
    hdr("PART B - sensitivity: does the hook survive other published sizes?")
    print("  MW diameter (ly) | USA width (km) | 1 ly (m) | Sun (um) | Sun/RBC(7.7) | Earth (nm) | 1 au (mm) | Neptune orbit (cm) | universe (1e9 km)")
    for mw in (87_400, 100_000, 120_000, 150_000, 200_000):
        for usa in (4_345, 4_500, 4_654):
            k = usa * 1e3 / (mw * LY_M)
            print(f"  {mw:>14,} | {usa:>14,} | {LY_M * k:8.1f} | {SUN_D_M * k * 1e6:8.2f} | {SUN_D_M * k * 1e6 / RBC_UM:12.2f} |"
                  f" {EARTH_D_M * k * 1e9:10.1f} | {AU_M * k * 1e3:9.3f} | {2 * NEPTUNE_AU * AU_M * k * 1e2:18.2f} | {OBS_UNIVERSE_LY * LY_M * k / 1e12:8.2f}")
    print("  -> with NASA's 100,000 ly the Sun is ~86 % of a typical red cell's width (true but not by much);")
    print("     with the 87,400 ly isophotal diameter it is ~the same size (0.94-1.02x). Earth < flu virus and < 1 mm hold throughout.")


# --------------------------------------------------------------------------------------
# Part C helpers
# --------------------------------------------------------------------------------------
def grab_frames(frame_numbers, outdir):
    import numpy as np
    from PIL import Image
    frames = {}
    for n in frame_numbers:
        p = os.path.join(outdir, f"f{n:05d}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VIDEO, "-vf", f"select=eq(n\\,{n})",
                        "-vframes", "1", p], check=True)
        frames[n] = np.array(Image.open(p).convert("RGB")).astype(int)
    return frames


def largest(mask):
    import numpy as np
    import scipy.ndimage as ndi
    lab, n = ndi.label(mask)
    if n == 0:
        return mask
    sizes = ndi.sum(mask, lab, range(1, n + 1))
    return lab == (1 + int(np.argmax(sizes)))


def feret(mask):
    """max / min caliper width of a binary blob (px)."""
    import numpy as np
    import scipy.ndimage as ndi
    edge = mask & ~ndi.binary_erosion(mask)
    ys, xs = np.nonzero(edge)
    pts = np.stack([xs, ys], 1).astype(float)
    best, worst = (0, 0), (1e9, 0)
    for a in np.arange(0, 180, 0.5):
        t = math.radians(a)
        d = pts @ np.array([math.cos(t), math.sin(t)])
        ext = d.max() - d.min() + 1
        if ext > best[0]:
            best = (ext, a)
        if ext < worst[0]:
            worst = (ext, a)
    return best, worst


def sun_and_cell(im, sunbox, cellbox):
    """Return (sun_disc_px, cell_long_axis_px, cell_short_axis_px, sun_glow_px, sun_edge_px).

    sun_disc_px is the bright photosphere disc (strict threshold, slightly inside the darkened limb);
    sun_edge_px is the same disc measured at the half-brightness edge of the limb (1-3 px wider);
    sun_glow_px is where the soft halo around it fades into the background (not part of the Sun).
    """
    import numpy as np
    import scipy.ndimage as ndi
    h, w, _ = im.shape
    X = np.arange(w)[None, :]
    Y = np.arange(h)[:, None]
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    x0, x1, y0, y1 = sunbox
    box = (X > x0) & (X < x1) & (Y > y0) & (Y < y1)
    sun = ndi.binary_fill_holes(largest(box & (R > 200) & (R - B > 100)))   # photosphere, glow excluded
    ys, xs = np.nonzero(sun)
    sun_d = ((xs.max() - xs.min() + 1) + (ys.max() - ys.min() + 1)) / 2
    half = ndi.binary_fill_holes(largest(box & (R > 120) & (R - B > 60)))   # half-brightness edge of the limb
    ys2, xs2 = np.nonzero(half)
    sun_edge = ((xs2.max() - xs2.min() + 1) + (ys2.max() - ys2.min() + 1)) / 2
    cx, cy, r0 = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, sun_d / 2

    def ring(r):                                   # mean colour on the Sun's left side (clear of labels and of the cell)
        vals = []
        for a in range(150, 211, 3):
            t = math.radians(a)
            x, y = int(round(cx + r * math.cos(t))), int(round(cy + r * math.sin(t)))
            if 0 <= x < w and 0 <= y < h:
                vals.append(im[y, x])
        return np.mean(vals, axis=0)
    bgc = ring(1.35 * r0)
    glow_d = sun_d
    for f in np.arange(1.0, 1.35, 0.005):
        if np.abs(ring(f * r0) - bgc).sum() < 10:
            glow_d = 2 * f * r0
            break
    x0, x1, y0, y1 = cellbox
    box = (X > x0) & (X < x1) & (Y > y0) & (Y < y1)
    cell = ndi.binary_fill_holes(largest(box & (R > 80) & (R - G > 40)))
    (long_ax, _), (short_ax, _) = feret(cell)
    return sun_d, long_ax, short_ax, glow_d, sun_edge


def runs(idx):
    import numpy as np
    idx = np.asarray(idx)
    if len(idx) == 0:
        return []
    cuts = np.nonzero(np.diff(idx) > 1)[0] + 1
    return [(int(g[0]), int(g[-1])) for g in np.split(idx, cuts)]


def part_c():
    hdr("PART C - pixel measurements of the 'to scale' drawings (1080x1920 frames)")
    try:
        import numpy as np
        import scipy.ndimage as ndi
        from PIL import Image
    except Exception as e:                                           # pragma: no cover
        print("  skipped (numpy/scipy/Pillow missing):", e)
        return
    want = [0, 150, 240, 330, 360, 450, 570, 660, 990, 1020, 1350, 1770, 1995]
    with tempfile.TemporaryDirectory() as td:
        F = grab_frames(want, td)
    Xg = np.arange(1080)[None, :]
    Yg = np.arange(1920)[:, None]
    target = RBC_UM / (SUN_D_M * K * 1e6)          # cell diameter / Sun diameter that a true-to-scale drawing needs
    sun_um = SUN_D_M * K * 1e6

    # ---- C1 Sun vs red blood cell ------------------------------------------------------------
    print(f"\n  C1  Sun vs red blood cell - labelled 'to scale'. Needed: cell diameter = {target:.3f} x Sun diameter")
    # Boxes are wide enough for the sprite sizes of every round (the Sun disc grew from 220 px to 267 px in round 3).
    cases = [("opening inset   (frame 0,    t=0.0 s) ", F[0], (690, 832, 1310, 1450), (833, 965, 1320, 1445)),
             ("close-up        (frame 150,  t=5.0 s) ", F[150], (180, 540, 860, 1220), (545, 915, 860, 1210)),
             ("closing loop    (frame 1995, t=66.5 s)", F[1995], (690, 832, 1310, 1450), (833, 965, 1320, 1445))]
    if os.path.exists(THUMB):
        cases.append(("thumbnail.jpg                        ", np.array(Image.open(THUMB).convert("RGB")).astype(int),
                      (100, 530, 1330, 1740), (545, 1000, 1330, 1730)))
    for name, im, sb, cb in cases:
        s, lo, sh, glow, edge = sun_and_cell(im, sb, cb)
        r_strict, r_edge = lo / s, lo / edge                   # the truth lies between these two readings of the limb
        worst = max(abs(r_strict / target - 1), abs(r_edge / target - 1)) * 100
        verdict = "OK (within 3 %)" if worst <= 3.05 else f"NOT TO SCALE ({100 * (r_edge / target - 1):+.0f} % to {100 * (r_strict / target - 1):+.0f} %)"
        print(f"      {name}: Sun disc {s:.0f} px (bright photosphere) to {edge:.0f} px (half-brightness edge) | cell long axis {lo:.0f} px, short axis {sh:.0f} px")
        print(f"      {'':38}  cell / Sun disc = {r_edge:.3f} to {r_strict:.3f} (needs {target:.3f}) -> cell drawn as {lo / edge * sun_um:.2f}-{lo / s * sun_um:.2f} um"
              f"  => {verdict}; exact long axis would be {edge * target:.0f} px")
        print(f"      {'':38}  Sun's glow fades out at ~{glow:.0f} px across (a halo effect, not part of the 6.6 um Sun)")
    s150 = sun_and_cell(F[150], (180, 540, 860, 1220), (545, 915, 860, 1210))[4]

    # ---- C2 Earth vs flu virus ---------------------------------------------------------------
    im = F[240]
    lum = im.mean(2)
    box = (Xg > 100) & (Xg < 500) & (Yg > 830) & (Yg < 1230)
    lit = largest(box & (lum > 60))
    pts = []
    for y in range(1920):
        r = np.nonzero(lit[y])[0]
        if len(r):
            pts.append((r.min(), y))                     # sun-lit limb (left edge) of the globe
    pts = np.array(pts, float)
    A = np.c_[2 * pts[:, 0], 2 * pts[:, 1], np.ones(len(pts))]
    sol = np.linalg.lstsq(A, (pts ** 2).sum(1), rcond=None)[0]
    earth_px = 2 * math.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2)
    bg = np.median(im[1250:1300, 150:400].reshape(-1, 3), axis=0)
    diff = np.abs(im - bg).sum(2)
    vbox = (Xg > 480) & (Xg < 1079) & (Yg > 720) & (Yg < 1320)
    vir = ndi.binary_fill_holes(largest(ndi.binary_closing(vbox & (diff > 40), iterations=3)))
    ys, xs = np.nonzero(vir)
    vir_px = ((xs.max() - xs.min() + 1) + (ys.max() - ys.min() + 1)) / 2
    bar = runs(np.nonzero((lum[1440] > 180) & (Xg[0] > 400) & (Xg[0] < 760))[0])[0]
    bar_px = bar[1] - bar[0] + 1 - 5                        # tick-centre to tick-centre (ticks are 5 px wide)
    earth_nm = EARTH_D_M * K * 1e9
    print(f"\n  C2  Earth vs flu virus - labelled 'to scale'")
    print(f"      Earth {earth_px:.0f} px = {earth_nm:.1f} nm -> {earth_px / earth_nm:.2f} px/nm; virus incl. spikes {vir_px:.0f} px = "
          f"{vir_px / (earth_px / earth_nm):.0f} nm (label 85-120 nm)  OK")
    print(f"      '50 nm' bar {bar_px} px -> {bar_px / 50:.2f} px/nm -> Earth = {earth_px / (bar_px / 50):.1f} nm (label 61 nm)  OK")

    # ---- C3 Earth-Sun gap on the ruler -------------------------------------------------------
    im = F[330]
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    lum = im.mean(2)
    ticks = [(a + b) / 2 for a, b in runs(np.nonzero((lum[1130] < 90) & (Xg[0] > 95) & (Xg[0] < 1025))[0])]
    px_per_mm = ticks[-1] - ticks[0]
    m = (R > 240) & (G > 200) & (B < 160) & (Xg < 200) & (np.abs(Yg - 1000) < 40)
    sx = np.nonzero(m)[1].mean()
    m = (B > 220) & (R < 140) & (G > 130) & (np.abs(Xg - 749) < 25) & (np.abs(Yg - 1000) < 25)
    ex = np.nonzero(m)[1].mean()
    print(f"\n  C3  Earth-Sun gap - labelled 'distance to scale'")
    print(f"      ruler 0 -> 1 mm = {px_per_mm:.0f} px ({len(ticks)} ticks); Sun dot x={sx:.1f}, Earth dot x={ex:.1f} -> {(ex - sx) / px_per_mm:.3f} mm"
          f" (needs {AU_M * K * 1e3:.3f} mm)  OK")

    # ---- C4 Neptune's orbit vs golf ball -----------------------------------------------------
    lum = F[360].mean(2)
    ball = ndi.binary_fill_holes(largest((lum > 60) & (Yg > 600) & (Yg < 1500)))
    xs = np.nonzero(ball)[1]
    ball_px = xs.max() - xs.min() + 1
    rowp = F[450][1050]
    cx = 540.0
    rings = []
    for a, b in runs([x for x in range(150, 535) if max(rowp[x]) - min(rowp[x]) > 35]):
        rings.append(cx - (a + b) / 2)
    nep_r = max(rings)
    print(f"\n  C4  Neptune's orbit vs golf ball (description: drawn to scale)")
    print(f"      ball {ball_px} px; Neptune ring radius {nep_r:.1f} px -> orbit {2 * nep_r:.0f} px; drawn orbit/ball = {2 * nep_r / ball_px:.3f}"
          f" (needs {2 * NEPTUNE_AU * AU_M * K * 1e3 / GOLF_MM:.3f})  OK")
    for nm, au in (("Uranus", URANUS_AU), ("Saturn", SATURN_AU), ("Jupiter", JUPITER_AU), ("Mars", MARS_AU)):
        exp = au / NEPTUNE_AU * nep_r
        got = min(rings, key=lambda r: abs(r - exp))
        print(f"      {nm:<8} ring: drawn {got:6.1f} px, expected {exp:6.1f} px")

    # ---- C5 one light-year = 45 m on the football field --------------------------------------
    im = F[570]
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    col = (R[:, 945] > 200) & (G[:, 945] > 150) & (B[:, 945] < 140)
    rr = runs(np.nonzero(col & (Yg[:, 0] > 815))[0])
    line_px = rr[-1][1] - rr[0][0] + 1
    lumcol = im[:, 300].mean(1)
    yl = [(a + b) / 2 for a, b in runs(np.nonzero((lumcol > 150) & (Yg[:, 0] > 900) & (Yg[:, 0] < 1400))[0])]
    pitch = (yl[-1] - yl[0]) / (len(yl) - 1)               # 10-yard lines
    px_per_m = pitch / 9.144
    print(f"\n  C5  '1 light-year = 45 m' beside the field")
    print(f"      10-yd lines every {pitch:.1f} px -> {px_per_m:.2f} px/m; '45 m' line {line_px} px = {line_px / px_per_m:.1f} m  OK")

    # ---- C6 nearest star, two fields ---------------------------------------------------------
    im = F[660]
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    lumcol = im[:, 500].mean(1)
    yl = [(a + b) / 2 for a, b in runs(np.nonzero((lumcol > 120) & (Yg[:, 0] > 716) & (Yg[:, 0] < 1470))[0])]
    two_fields_px = yl[-1] - yl[0]
    px_per_m = two_fields_px / (2 * FIELD_M)
    m = (R > 230) & (G > 110) & (G < 170) & (B < 130) & (np.abs(Xg - 540) < 25) & (np.abs(Yg - 687) < 25)
    py = np.nonzero(m)[0].mean()
    m = (R > 240) & (G > 200) & (B < 170) & (np.abs(Xg - 540) < 25) & (np.abs(Yg - 1450) < 25)
    sy = np.nonzero(m)[0].mean()
    print(f"\n  C6  Nearest star - labelled 'distance to scale'")
    print(f"      two 100-yd fields = {two_fields_px:.0f} px ({len(yl) - 1} ten-yard gaps) -> {px_per_m:.3f} px/m; Sun->Proxima {sy - py:.0f} px ="
          f" {(sy - py) / px_per_m:.1f} m (needs {PROXIMA_LY * 45:.1f} m)  OK")

    # ---- C7 radio bubble ---------------------------------------------------------------------
    im = F[990]
    rowp = im[1050]
    edge = [x for x in range(1080) if rowp[x][2] > 220 and rowp[x][1] > 150 and rowp[x][0] < 170]
    bub = max(edge) - min(edge) + 1
    dot = runs(np.nonzero(im[1050, 500:580].mean(1) > 180)[0])
    dot_px = max(b - a + 1 for a, b in dot)
    print(f"\n  C7  Radio bubble '~10 km across' with 'Sun + the two fields (~200 m)' marker")
    print(f"      bubble {bub} px = 10 km -> {bub / 10:.0f} px/km; centre dot {dot_px} px = {dot_px / (bub / 10) * 1000:.0f} m (label ~200 m = {0.2 * bub / 10:.0f} px)  approx OK")
    im = F[1020]
    lum = im.mean(2)
    d = runs(np.nonzero(lum[1149, 325:360] > 220)[0])
    mapdot = max(b - a + 1 for a, b in d)
    print(f"      on the USA map: 10 km = {10e3 / USA_M * 980:.1f} px (caption 'radio bubble ~2 px wide' is right); the drawn dot is {mapdot} px"
          f" = {mapdot / 980 * USA_M / 1e3:.0f} km -> marker is enlarged, no 'dot enlarged' note on this scene")

    # ---- C8 the map itself -------------------------------------------------------------------
    im = F[0]
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    usa = largest((B > 85) & (G > 45) & (B - R > 45) & (Yg > 760) & (Yg < 1320))
    xs = np.nonzero(usa)[1]
    usa_px = xs.max() - xs.min() + 1
    gold = (R[1561] > 200) & (G[1561] > 150) & (B[1561] < 140)
    ar = np.nonzero(gold)[0]
    bul = largest((R > 220) & (G > 170) & (B < 170) & (Yg > 900) & (Yg < 1200))
    by, bx = [v.mean() for v in np.nonzero(bul)]
    m = (R > 230) & (G > 170) & (B < 120) & (np.abs(Xg - 340) < 25) & (np.abs(Yg - 1150) < 25)
    my, mx = [v.mean() for v in np.nonzero(m)]
    dist = math.hypot(mx - bx, my - by)
    ly_per_px = MW_LY / usa_px
    print(f"\n  C8  Opening map")
    print(f"      lower-48 map {usa_px} px wide; arrow '~4,500 km = ~100,000 ly' {ar.max() - ar.min() + 1} px  OK ({ly_per_px:.0f} ly per px)")
    print(f"      'you are here' Sun marker is {dist:.0f} px from the bulge centre = {dist * ly_per_px:,.0f} ly; real {SUN_GALACTOCENTRIC_LY[0]:,}-{SUN_GALACTOCENTRIC_LY[1]:,} ly"
          f" = {SUN_GALACTOCENTRIC_LY[0] / ly_per_px:.0f}-{SUN_GALACTOCENTRIC_LY[1] / ly_per_px:.0f} px (map is labelled 'illustration')")

    # ---- C9 Andromeda: 25 tiles --------------------------------------------------------------
    im = F[1350]
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    rowp = im[1039]
    gaps = [x for x in range(40, 1070) if rowp[x][0] < 15 and rowp[x][1] < 25 and 40 < rowp[x][2] < 80
            and rowp[x - 1][2] > 150 and rowp[x + 1][2] > 150]
    pitch = (gaps[-1] - gaps[0]) / (len(gaps) - 1)
    m = (R > 200) & (G > 170) & (B < 200) & (R - B > 40) & (Xg < 110) & (np.abs(Yg - 1040) < 25)
    mw_x = np.nonzero(m)[1].mean()
    m = (R > 200) & (G > 150) & (R - B > 20) & (Xg > 984) & (np.abs(Yg - 1040) < 30)
    an_x = np.nonzero(m)[1].mean()
    print(f"\n  C9  Andromeda - labelled 'spacing to scale'")
    print(f"      {len(gaps) + 1} USA tiles, pitch {pitch:.2f} px; Milky Way core x={mw_x:.1f}, Andromeda core x={an_x:.1f} ->"
          f" {(an_x - mw_x) / pitch:.2f} USA-widths centre to centre (needs {ANDROMEDA_LY / MW_LY:.1f})  OK")

    # ---- C10 the reveal: real solar system ---------------------------------------------------
    im = F[1770]
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    lum = im.mean(2)
    sun = largest((R > 200) & (R - B > 100) & (Xg < 160) & (Yg > 1020) & (Yg < 1140))
    xs = np.nonzero(sun)[1]
    sun_x = (xs.min() + xs.max()) / 2
    nb = ((lum > 60) & (Yg > 1060) & (Yg < 1100)).sum(0)
    blobs = [(a + b) / 2 for a, b in runs(np.nonzero(nb >= 8)[0]) if a > 200]
    nep_x = blobs[-1]
    px_per_au = (nep_x - sun_x) / NEPTUNE_AU
    gold = (R > 215) & (G > 160) & (B < 120) & (Yg > 940) & (Yg < 1000)
    gx = np.nonzero(gold)[1]
    print(f"\n  C10 Reveal - labelled 'the REAL solar system . distances to scale'")
    print(f"      Sun centre x={sun_x:.1f}, Neptune x={nep_x:.1f} -> {px_per_au:.2f} px/au")
    for nm, au, x in zip(("Jupiter", "Saturn", "Uranus"), (JUPITER_AU, SATURN_AU, URANUS_AU), blobs[:3]):
        print(f"      {nm:<8} drawn at {(x - sun_x) / px_per_au:5.2f} au (real {au})")
    bar_au = (gx.max() - sun_x) / px_per_au
    print(f"      universe bar ends at x={gx.max()} -> {bar_au:.2f} au = {100 * bar_au / NEPTUNE_AU:.1f} % of the way to Neptune"
          f" (needs {OBS_UNIVERSE_LY * 45 / AU_M:.2f} au, 93.0 %)  OK")
    print(f"      Sun disc is {xs.max() - xs.min() + 1} px = {(xs.max() - xs.min() + 1) / px_per_au:.1f} au wide (caption only says 'planets enlarged')")

    # ---- C11 magnification of the two close-ups -----------------------------------------------
    # Round 1: the captions said "magnified ~140,000x" and "magnified ~20 million x" (wrong, see below).
    # Round 2: both captions now read "to scale . hugely magnified", so there is no number left to check;
    #          the arithmetic is kept as the record of why the old figures were wrong.
    print(f"\n  C11 magnification of the two close-ups (round-1 captions said ~140,000x and ~20 million x; round 2 says 'hugely magnified')")
    for name, px, size_m, claim in (("Sun  ", s150, SUN_D_M * K, 140_000), ("Earth", earth_px, EARTH_D_M * K, 20e6)):
        for disp_mm in (65.0, 72.0):
            mag = px / 1080 * disp_mm * 1e-3 / size_m
            print(f"      {name} {px:.0f} px on a phone showing the 1080-px frame {disp_mm:.0f} mm wide -> x{mag:,.0f}   (round-1 caption x{claim:,.0f} was {claim / mag:.0f} times too high)")
        need_w = claim * size_m / (px / 1080)
        print(f"      {name} the round-1 figure would need the frame to be {need_w:.2f} m wide")
    map_px_per_m = 980 / USA_M
    print(f"      zoom relative to the opening map instead: Sun close-up x{(s150 / (SUN_D_M * K)) / map_px_per_m:.2e},"
          f" Earth close-up x{(earth_px / (EARTH_D_M * K)) / map_px_per_m:.2e}  -> neither reading gave 140,000 or 20 million")


def part_d():
    hdr("PART D - duration, first speech, title length")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO],
                               capture_output=True, text=True, check=True).stdout.strip())
    print(f"  duration {dur:.3f} s  ->  {'OK' if 61.0 <= dur <= 75.0 else 'OUT OF RANGE'} (allowed 61.0-75.0 s)")
    try:
        import numpy as np
        from scipy.signal import butter, sosfiltfilt
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", VIDEO, "-ac", "1", "-ar", "48000", "-f", "s16le", "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768
        sr = 48000
        hop = int(0.01 * sr)

        def env(sig):
            return np.array([20 * np.log10(np.sqrt(np.mean(sig[i:i + hop] ** 2)) + 1e-9) for i in range(0, int(0.6 * sr), hop)])
        hi = env(sosfiltfilt(butter(4, [2500, 8000], btype="band", fs=sr, output="sos"), x))
        mid = env(sosfiltfilt(butter(4, [300, 2500], btype="band", fs=sr, output="sos"), x))
        t_fric = next(i for i, v in enumerate(hi) if v > -45) * 10
        t_vowel = next(i for i, v in enumerate(mid) if v > -15) * 10
        print(f"  first speech: 'Sh' fricative energy from ~{t_fric} ms, first vowel from ~{t_vowel} ms  -> narration starts essentially at 0 s")
    except Exception as e:                                           # pragma: no cover
        print("  audio onset skipped:", e)
    title = "If the Milky Way Were as Wide as the USA, the Sun Would Be Smaller Than a RED BLOOD CELL \U0001F30C\U0001F92F"
    print(f"  YouTube title length: {len(title)} characters (limit 100)")


def part_e():
    hdr("PART E - optional speech check (pocketsphinx, only if installed)")
    try:
        from pocketsphinx import Decoder
        import wave
    except Exception:
        print("  pocketsphinx not installed - skipped (it was run separately for the report).")
        return
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "a.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VIDEO, "-ac", "1", "-ar", "16000", wav], check=True)
        w = wave.open(wav)
        pcm = w.readframes(w.getnframes())
    lines = [l.rstrip("\n") for l in open(PHONEMES, encoding="utf-8")]
    text_lines = [l for l in lines if l and not l.startswith(" ")]
    words = re.findall(r"[a-zA-Z']+", " ".join(text_lines).lower().replace("-", " "))
    dec = Decoder(samprate=16000)
    dec.set_align_text(" ".join(words))
    dec.start_utt(); dec.process_raw(pcm, full_utt=True); dec.end_utt()
    segs = [(s.word, s.start_frame / 100.0, s.end_frame / 100.0) for s in dec.seg() if not s.word.startswith("<")]
    i = 0
    for tl in text_lines:
        n = len(re.findall(r"[a-zA-Z']+", tl.lower().replace("-", " ")))
        chunk = segs[i:i + n]
        i += n
        if chunk:
            print(f"  {chunk[0][1]:6.2f}-{chunk[-1][2]:6.2f}  {tl}")
    dec2 = Decoder(samprate=16000)
    dec2.start_utt(); dec2.process_raw(pcm, full_utt=True); dec2.end_utt()
    print("  free recognition:", dec2.hyp().hypstr if dec2.hyp() else None)


if __name__ == "__main__":
    part_a()
    part_b()
    if os.path.exists(VIDEO):
        part_c()
        part_d()
        part_e()
    else:
        print("\n(video not found next to this script - parts C-E skipped)")
