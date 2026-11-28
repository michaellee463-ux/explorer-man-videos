# Explorer Man - "If Earth were a basketball, how thick is the air?" - every derived figure
import math
IN = 2.54
ball_circ_in = 29.5                      # Spalding size 7 (official) circumference
ball_d_cm = ball_circ_in * IN / math.pi  # diameter
earth_d_km = 12742.0                     # NASA mean diameter (2 x 6,371 km)
mm_per_km = ball_d_cm * 10 / earth_d_km
print(f"basketball diameter = {ball_d_cm:.2f} cm ({ball_circ_in/math.pi:.2f} in)")
print(f"scale: 1 km on Earth = {mm_per_km:.5f} mm on the ball; 1 mm on ball = {1/mm_per_km:.1f} km; ratio 1:{earth_d_km*1e5/ball_d_cm:,.0f}")
items = {
 'Everest 8.849 km': 8.84886,
 'Challenger Deep 10.935 km': 10.935,
 'average ocean depth 3.682 km': 3.682,
 'jet cruise 35,000 ft': 35000*0.3048/1000,
 'half the air below 5.5 km': 5.5,
 '90% of air below 16 km': 16.0,
 'Karman line 100 km': 100.0,
}
for k,v in items.items():
    print(f"{k:32s} -> {v*mm_per_km:.3f} mm")
# check 'half' and '90%' with the US Standard Atmosphere (barometric, troposphere + isothermal lower stratosphere)
P0,T0,L,g,M,R = 101325,288.15,0.0065,9.80665,0.0289644,8.3144598
def p(h):
    if h<=11000: return P0*(1-L*h/T0)**(g*M/(R*L))
    p11=P0*(1-L*11000/T0)**(g*M/(R*L)); return p11*math.exp(-g*M*(h-11000)/(R*216.65))
print(f"std atmosphere: p(5.5 km)/p0 = {p(5500)/P0:.3f} (mass above); p(16 km)/p0 = {p(16000)/P0:.3f}")
print(f"=> below 5.5 km: {1-p(5500)/P0:.1%}; below 16 km: {1-p(16000)/P0:.1%}")
paper=(0.05,0.10); hair=(0.017,0.18); nickel=1.95
print(f"half-air layer {5.5*mm_per_km:.3f} mm vs copy paper {paper} mm; ocean {3.682*mm_per_km:.3f} mm vs hair {hair} (typical ~0.07-0.1)")
print(f"Everest {8.84886*mm_per_km:.3f} mm vs 2 sheets {2*paper[0]:.2f}-{2*paper[1]:.2f} mm")
print(f"space {100*mm_per_km:.2f} mm vs US nickel {nickel} mm thick -> thinner: {100*mm_per_km<nickel}")
print(f"Earth diameter / Karman height = {earth_d_km/100:.0f}x")
for h in (400, 420): print(f"ISS at {h} km -> {h*mm_per_km:.2f} mm (< 10 mm: {h*mm_per_km<10})")
