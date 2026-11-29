import math
# Equatorial diameters, km (NASA NSSDC fact sheet; JPL SSD equatorial radii x2 agree)
D = {"Moon":3475,"Pluto":2376,"Mercury":4879,"Mars":6792,"Venus":12104,"Earth":12756,
     "Neptune":49528,"Uranus":51118,"Saturn":120536,"Jupiter":142984}
JPL_R = {"Mercury":2440.53,"Venus":6051.8,"Earth":6378.1366,"Mars":3396.19,"Jupiter":71492,"Saturn":60268,"Uranus":25559,"Neptune":24764,"Pluto":1188.3}
SUN_R = 696000  # km, NASA radiojove, Space.com, HyperPhysics
v = 5.0  # km/h, typical walking speed (1.4 m/s; ~3 mph) - Wikipedia/Wikiwand, Healthline
c = 299792.458  # km/s
print("check JPL vs NSSDC diam:", {k: round(2*r - D[k],1) for k,r in JPL_R.items()})
rows = list(D.items()) + [("Sun", 2*SUN_R)]
for name, d in rows:
    C = math.pi*d; h = C/v; days = h/24; yrs = days/365.25
    print(f"{name:8s} circ {C:12,.0f} km  {C*0.621371:12,.0f} mi  {h:10,.0f} h  {days:9,.1f} d  {days/30.44:7.1f} mo  {yrs:6.2f} yr")
CS = math.pi*2*SUN_R
print("light around Sun s:", CS/c, " light laps of Earth per s:", c/(math.pi*12756))
print("Sun circ / Earth circ:", CS/(math.pi*12756))
print("Sun walk yrs at 4.8 km/h(3mph):", CS/4.828/24/365.25)
