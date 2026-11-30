# Explorer Man 2026-11-30: If the Milky Way were the size of the USA (all derived numbers)
LY_KM = 9.4607e12            # IAU light-year
AU_KM = 1.495978707e8
MW_LY = 100_000              # NASA Imagine / Space.com / WWU
for USA_KM in (4_509, 4_500, 4_648):   # contiguous US coast-to-coast (Wikipedia 4,509; NE outline 4,648)
    m_per_ly = USA_KM*1000/MW_LY
    s = m_per_ly/ (LY_KM*1000)           # model metres per real metre
    print(f"\n== USA width {USA_KM} km -> 1 light-year = {m_per_ly:.1f} m; scale 1 : {1/s:.3e}")
    sun = 1_391_400e3*s; earth = 12_742e3*s; au = AU_KM*1e3*s
    nep = 4_514.953e9*s
    print(f"Sun diameter      {sun*1e6:.2f} um  (RBC 7.7 um -> {sun*1e6/7.7:.2f}x)")
    print(f"Earth diameter    {earth*1e9:.0f} nm (influenza 85-120 nm)")
    print(f"Earth-Sun (1 AU)  {au*1e3:.2f} mm")
    print(f"Neptune orbit dia {2*nep*100:.2f} cm (golf ball 4.267 cm -> {2*nep*100/4.267:.2f}x); radius {nep*100:.2f} cm")
    for name, ly in (("Proxima 4.24", 4.24), ("Proxima 4.25", 4.25)):
        d = ly*m_per_ly; print(f"{name} ly       {d:.0f} m = {d/91.44:.2f} fields (100 yd) / {d/109.73:.2f} (120 yd)")
    for r in (100, 120, 125):
        print(f"radio bubble r={r} ly -> radius {r*m_per_ly/1000:.1f} km, width {2*r*m_per_ly/1000:.1f} km")
    for ly in (2_480_000, 2_500_000):
        d = ly*m_per_ly/1000; print(f"Andromeda {ly} ly -> {d:,.0f} km = {d/USA_KM:.1f} USA widths = {ly/MW_LY:.1f} MW diam; Earth circumferences {d/40075:.2f}; Moon dist frac {d/384400:.2f}")
    obs = 93e9*m_per_ly/1000
    print(f"Observable universe 93 bn ly -> {obs:,.3e} km = {obs/AU_KM:.1f} AU (Neptune 30.07, Uranus 19.2, Saturn 9.58); radius {obs/2/AU_KM:.1f} AU")
    print(f"Sun from galactic centre 25,000-27,000 ly -> {25000*m_per_ly/1000:.0f}-{27000*m_per_ly/1000:.0f} km")
    print(f"Person 1.7 m -> {1.7*s*1e15:.1f} fm")
