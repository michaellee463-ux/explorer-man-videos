"""Every derived figure in the video, computed from the sourced inputs in facts.md. Output saved in compute_output.txt."""
import math
NA = 6.02214076e23; R = 8.314462618; U = 1.66053906660e-27; C = 299792458.0; MEV = 1.602176634e-13; YR = 365.25 * 86400; AGE = 13.8e9
# ---- inputs (sources in facts.md)
M = dict(O=43.0, C=16.0, H=7.0, N=1.8, Ca=1.00, P=0.780, K=0.140, S=0.140, Na=0.100, Cl=0.095, Mg=0.019, Fe=0.0042)      # kg in a 70 kg reference person
AW = dict(O=15.999, C=12.011, H=1.008, N=14.007, Ca=40.078, P=30.974, K=39.098, S=32.06, Na=22.990, Cl=35.45, Mg=24.305, Fe=55.845, Ar=39.948)
XN2, XO2, XAR, XCO2 = 0.78084, 0.20946, 0.00934, 429.18e-6         # dry air, mole fractions (NOAA); CO2 = Mauna Loa monthly mean Nov 2026
T = 293.15; P0 = 101325.0; RH = 0.50                                # 20 C (68 F), sea level, 50 % humidity
print('== 1. the person'); tot = sum(M.values()); four = sum(M[k] for k in 'OCHN')
print(f'listed elements {tot:.3f} kg; O+C+H+N = {four:.1f} kg = {four / 70 * 100:.1f} % of 70 kg; the rest = {70 - four:.1f} kg ({(70 - four) / 70 * 100:.1f} %)')
n = {k: M[k] * 1000 / AW[k] for k in M}; nt = sum(n.values())
print(f'atoms {nt * NA:.3e}; share by atoms:', {k: f'{n[k] / nt * 100:.2f}%' for k in n}, ' O+C+H+N =', f"{sum(n[k] for k in 'OCHN') / nt * 100:.2f} %")
c = 0
for k in ('N', 'O', 'H', 'C'): c += M[k]; print(f'   after {k}: {c:.1f} kg = {c / 70 * 100:.1f} % of the body mass')
print('== 2. the air (20 C, 1 atm, 50 % RH)')
es = 611.2 * math.exp(17.62 * 20 / (243.12 + 20)); e = RH * es; nd = (P0 - e) / (R * T); nw = e / (R * T)       # Magnus formula; mol per m3
rho_dry = nd * (XN2 * 28.014 + XO2 * 31.998 + XAR * 39.948 + XCO2 * 44.009) / 1000; rho_w = nw * 18.015 / 1000; rho = rho_dry + rho_w
print(f'saturation vapour pressure {es:.0f} Pa; water vapour {rho_w * 1000:.2f} g/m3; density of the air {rho:.4f} kg/m3; CO2 {nd * XCO2 * 44.009:.3f} g/m3 (carbon {nd * XCO2 * 12.011:.4f} g/m3)')
print(f'water vapour = {nw / (nd + nw) * 100:.2f} % of the molecules; out of 10,000 dry-air molecules: N2 {XN2 * 1e4:.0f}, O2 {XO2 * 1e4:.0f}, Ar {XAR * 1e4:.0f}, CO2 {XCO2 * 1e4:.1f}')
print('== 3. machine 1: sort the atoms that are already there')
per = dict(N=nd * XN2 * 2 * 14.007e-3, O=nd * XO2 * 2 * 15.999e-3, H=nw * 2 * 1.008e-3, C=nd * XCO2 * 12.011e-3); V = {}
for k, nm in (('N', 'nitrogen from N2'), ('O', 'oxygen from O2'), ('H', 'hydrogen from water vapour'), ('C', 'carbon from CO2')):
    v = M[k] / per[k]; V[k] = v; s = v ** (1 / 3)
    print(f'{nm:28s} {M[k]:5.1f} kg / {per[k] * 1000:8.4f} g per m3 = {v:10,.2f} m3 = cube {s:6.2f} m = {s * 3.28084:6.1f} ft; mass of that air {v * rho:10,.0f} kg')
print(f'   water needed for the hydrogen: {7 / (2 * 1.008) * 18.015:.1f} kg; CO2 needed for the carbon: {16 / 12.011 * 44.009:.1f} kg')
for rh, tc in ((0.3, 20), (0.7, 25), (0.8, 30)):
    es2 = 611.2 * math.exp(17.62 * tc / (243.12 + tc)); print(f'   (hydrogen at {tc} C and {rh * 100:.0f} % humidity: {7 / (rh * es2 / (R * (tc + 273.15)) * 2.016e-3):,.0f} m3)')
v = V['C']; s = v ** (1 / 3)
print(f'BIGGEST CUBE = carbon: {v:,.0f} m3 = {s:.1f} m = {s * 3.28084:.0f} ft; Olympic pools (2,500 m3) {v / 2500:.1f}; tonnes of air {v * rho / 1000:.0f}; Statue of Liberty (heel to torch 46.05 m) {s / 46.05 * 100:.0f} %; floors at 3.3 m {s / 3.3:.1f}; US floors at 11 ft {s * 3.28084 / 11:.1f}')
for q in (15.7, 16.0): print(f'   breathing {q} m3/day: {v / q:,.0f} days = {v / q / 365.25:.1f} years')
print(f'   volume ratio carbon cube / nitrogen cube = {v / V["N"]:,.0f}')
print('   ideal (thermodynamic) minimum work to pull that CO2 out of the air, RT ln(1/x):', f"{16000 / 12.011 * R * T * math.log(1 / XCO2) / 3.6e6:.1f} kWh")
print('== 4. machine 2: rebuild the nuclei')
v2 = 70 / rho; print(f'70 kg of air = {v2:.1f} m3 = cube {v2 ** (1 / 3):.2f} m = {v2 ** (1 / 3) * 3.28084:.1f} ft; floor area with an 8 ft (2.44 m) ceiling {v2 / 2.4384:.1f} m2 = {v2 / 2.4384 * 10.7639:.0f} sq ft = about {(v2 / 2.4384 * 10.7639) ** 0.5:.1f} x {(v2 / 2.4384 * 10.7639) ** 0.5:.1f} ft; volume ratio machine 1 / machine 2 = {v / v2:,.0f}')
ma = dict(H=1.00782503223, C=12.0, N=14.00307400443, O=15.99491461957, Na=22.9897692820, Mg=23.985041697, P=30.97376199842, S=31.9720711744, Cl=34.968852682, K=38.9637064864, Ca=39.962590863, Fe=55.93493633, Ar=39.9623831237)
A = dict(H=1, C=12, N=14, O=16, Na=23, Mg=24, P=31, S=32, Cl=35, K=39, Ca=40, Fe=56, Ar=40); Z = dict(H=1, C=6, N=7, O=8, Na=11, Mg=12, P=15, S=16, Cl=17, K=19, Ca=20, Fe=26, Ar=18)
# human: exact isotopic masses of the main isotope of each element, scaled to the same number of nucleons (protons + neutrons) as the air used
def comp(moles):
    nuc = sum(moles[k] * A[k] for k in moles); mass = sum(moles[k] * ma[k] for k in moles); pr = sum(moles[k] * Z[k] for k in moles); return nuc, mass, pr
hum = {k: n[k] for k in n}; hn, hm, hp = comp(hum)
air = {'N': 2 * XN2 * nd, 'O': 2 * XO2 * nd + 2 * XCO2 * nd + nw, 'Ar': XAR * nd, 'C': XCO2 * nd, 'H': 2 * nw}
airdry = {'N': 2 * XN2, 'O': 2 * XO2 + 2 * XCO2, 'Ar': XAR, 'C': XCO2}
for nm, a in (('dry air', airdry), ('air at 50 % humidity', air)):
    an, am, ap = comp(a); f = hn / an; dm = hm - am * f                                       # grams gained per person when air nuclei are rebuilt into the human mix
    E = dm * 1e-3 * C ** 2
    print(f'{nm}: protons {ap / an * 100:.1f} % of the nucleons (human {hp / hn * 100:.1f} %); mass gained {dm:.1f} g -> minimum energy {E:.2e} J = {E / 4.184e15:.2f} million tonnes of TNT = {E / (15 * 4.184e12):.0f} x Hiroshima (15 kt)')
    if nm == 'dry air': EDRY = E
    else: EWET = E
for nm, E in (('dry', EDRY), ('50 % RH', EWET)):
    w = 10730 / 0.338; print(f'   {nm}: {E / 3.6e15:.2f} TWh; world electricity 2025 = 10,730 TWh / 33.8 % = {w:,.0f} TWh a year -> {E / 3.6e15 / w * 365.25 * 24 * 60:.0f} minutes of the whole world; a 1 GW power plant: {E / 1e9 / 86400:.0f} days')
q = {'H from O-16 (16 H per O)': (16 * ma['H'] - ma['O']) * 931.494 / 16, 'H from N-14 (14 H per N)': (14 * ma['H'] - ma['N']) * 931.494 / 14}
print('   energy to take a nucleus completely apart, MeV per nucleon:', {k: round(x, 2) for k, x in q.items()})
print(f"   hydrogen alone: {n['H'] * NA:.2e} atoms x 8 MeV = {n['H'] * NA * 8 * MEV:.2e} J")
mh, mo, mn = ma['H'], ma['O'], ma['N']; print('   Rutherford: N-14 + He-4 -> O-17 + H-1, Q =', round((mn + 4.00260325413 - 16.99913175650 - mh) * 931.494, 3), 'MeV; protons 7 + 2 = 8 + 1; nucleons 14 + 4 = 17 + 1')
print('== 5. carbon-14: nitrogen from the air turned into carbon')
Re = 6371000.0; area = 4 * math.pi * Re ** 2 * 1e4                                          # cm2
for q in (1.64, 1.88): print(f'   {q} atoms/cm2/s -> {q * area:.2e} atoms/s = {q * area * YR / NA * 14.003 / 1000:.1f} kg a year')
nc = n['C'] * NA; N14 = nc * 1.2e-12; lam = math.log(2) / (5700 * YR)
print(f'   carbon atoms in the body {nc:.2e}; C-14 atoms at 1.2e-12: {N14:.2e}; decays per second {N14 * lam:,.0f}')
print('== 6. building time'); at = 7e27
print(f'IBM: 35 atoms in 22 h -> {at / 35 * 22 / 24 / 365.25:.2e} years = {at / 35 * 22 / 24 / 365.25 / AGE:.2e} x the age of the universe')
print(f'one billion atoms per second: {at / 1e9 / YR:.2e} years = {at / 1e9 / YR / AGE:.1f} x the age of the universe')
print(f'one trillion atoms per second: {at / 1e12 / YR:.2e} years')
print('== 7. breathing it back out'); co2 = 2.3 * 0.45359237; cd = co2 * 12.011 / 44.009
print(f'2.3 lb CO2 a day = {co2:.3f} kg = {cd * 1000:.0f} g of carbon a day; 16 kg in {16 / cd:.0f} days')
print('== 8. how many people are in the sky'); gt = 429.18 * 2.124
print(f'atmosphere carbon {gt:.0f} Gt (2.124 Gt per ppm) / 16 kg = {gt * 1e12 / 16:.2e} people; / 8.3 billion = {gt * 1e12 / 16 / 8.3e9:,.0f} x everyone alive')
print('== 9. other checks for the pictures'); print(f'statue 46.05 m = {46.05 * 3.28084:.0f} ft; 1.75 m person beside a {V["N"] ** (1 / 3):.2f} m cube = {V["N"] ** (1 / 3) / 1.75 * 100:.0f} % of the height (chest); hydrogen cube / 3.2 m per storey = {V["H"] ** (1 / 3) / 3.2:.1f} storeys')
mfp = {k: round(v, 1) for k, v in V.items()}; print('the biggest cube contains enough of all four:', all(V['C'] >= V[k] for k in 'NOH'), mfp)
bq = 3080; print(f'C-14 decays: HPS gives 3.08 kBq for a 70 kg person = {bq:,} per second; from 16 kg of carbon {N14 * lam:,.0f} per second')
