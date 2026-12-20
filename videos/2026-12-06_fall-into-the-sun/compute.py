import math
GM = 1.32712440018e20      # m^3/s^2 Sun
AU = 1.495978707e11
Rsun = 6.957e8
day = 86400.0
yr = 365.25

def t_fall(a, r_end=0.0, mu=GM):
    """time to fall from rest at a to r_end (point mass)"""
    x = r_end / a
    T = math.pi * math.sqrt(a**3 / (8*mu))          # to centre
    return T * (2/math.pi) * (math.acos(math.sqrt(x)) + math.sqrt(x*(1-x)))

def v_at(a, r, mu=GM):
    return math.sqrt(2*mu*(1/r - 1/a))

planets = [("Mercury",0.387098,87.969),("Venus",0.723332,224.701),("Earth",1.0,365.256),
           ("Mars",1.523679,686.980),("Jupiter",5.2044,4332.59),("Saturn",9.5826,10759.22),
           ("Uranus",19.2184,30688.5),("Neptune",30.07,60182.0)]
print("planet   to-centre d | to-surface d | yr | P/(4rt2) d | frac of year")
for n,a,P in planets:
    tc = t_fall(a*AU)/day
    ts = t_fall(a*AU, Rsun)/day
    print(f"{n:8s} {tc:10.2f} {ts:10.2f} {ts/yr:8.3f} yr  {P/(4*math.sqrt(2)):10.2f}  {ts/P:.4f}  months={ts/30.44:.2f}")

a = AU
T_surf = t_fall(a, Rsun)
print("\nEarth to surface: %.3f d ; to centre %.3f d ; diff min %.1f" % (T_surf/day, t_fall(a)/day, (t_fall(a)-T_surf)/60))
print("impact speed km/s", v_at(a,Rsun)/1e3, "mph", v_at(a,Rsun)*2.23694, "km/h", v_at(a,Rsun)*3.6)
print("NY-LA 3940 km in s:", 3940e3/v_at(a,Rsun))
# time to reach r: t(r) = T_centre - t_from_r_to_0 ... use t_fall(a, r)
for label, r in [("halfway 0.5 AU",0.5*AU),("Venus orbit",0.723332*AU),("Mercury orbit",0.387098*AU),("0.1 AU",0.1*AU),("10 Rsun",10*Rsun),("2 Rsun",2*Rsun)]:
    t = t_fall(a, r)
    print(f"{label:16s} day {t/day:6.2f}  v={v_at(a,r)/1e3:7.2f} km/s  sunlight x{(a/r)**2:8.1f}  Sun ang diam deg {2*math.degrees(math.asin(Rsun/r)):6.2f}  left: {(T_surf-t)/day:.2f} d = {(T_surf-t)/3600:.1f} h")
# distance fallen after N days (numerically invert)
def r_at(t):
    lo, hi = Rsun, a
    for _ in range(200):
        mid = (lo+hi)/2
        if t_fall(a, mid) > t: lo = mid
        else: hi = mid
    return (lo+hi)/2
for d in [1,7,14,30,45,60,63,64]:
    r = r_at(d*day)
    print(f"day {d:3d}: fallen {(a-r)/1e3:14,.0f} km = {(a-r)/a*100:6.2f}% ; v={v_at(a,r)/1e3:7.2f} km/s; sunlight x{(a/r)**2:7.2f}; Sun diam {2*math.degrees(math.asin(Rsun/r)):.2f} deg")
print("Earth diam 12742 km; g toward Sun at 1 AU m/s2:", GM/a**2, " half a t^2 1 day km:", 0.5*GM/a**2*day**2/1e3)
# Sun apparent size 1 hour, 1 day before impact
for h in [24, 6, 1, 0.25]:
    r = r_at(T_surf - h*3600)
    print(f"{h} h before impact: r={r/1e3:,.0f} km = {r/Rsun:.2f} Rsun, Sun diam {2*math.degrees(math.asin(Rsun/r)):.1f} deg, v={v_at(a,r)/1e3:.0f} km/s, sunlight x{(a/r)**2:,.0f}")

# integrated intercepted solar energy during fall
S0 = 1361.0; Re = 6.371e6
N = 2000000
E = 0.0; 
import numpy as np
r = np.linspace(a*(1-1e-9), Rsun, N)
v = np.sqrt(2*GM*(1/r - 1/a))
# use substitution to avoid singularity at start: integrate in time instead
ts = np.linspace(0, T_surf, 400001)
# r(t) via inversion table
xs = np.linspace(Rsun/a, 1, 400001)
tt = (math.pi*math.sqrt(a**3/(8*GM)))*(2/math.pi)*(np.arccos(np.sqrt(xs))+np.sqrt(xs*(1-xs)))
rr = np.interp(ts, tt[::-1], xs[::-1])*a
P = S0*(a/rr)**2*math.pi*Re**2
Ecum = np.concatenate([[0], np.cumsum((P[1:]+P[:-1])/2*np.diff(ts))])
print("\nTotal intercepted solar energy over the fall: %.3e J (no albedo)" % Ecum[-1])
print("Ocean heat to boiling ~ 1.4e21 kg*4186*85K = %.2e J ; vaporise = %.2e J" % (1.4e21*4186*85, 1.4e21*2.26e6))
for d in [30,50,60,63,64]:
    print("  by day", d, "intercepted %.2e J" % np.interp(d*day, ts, Ecum))
print("  normal 64.56 d at 1 AU: %.2e J" % (S0*math.pi*Re**2*T_surf))

# Moon to Earth
GMe = 3.986004418e14*(1+1/81.30057)
am = 3.844e8
tc = t_fall(am, 0, GMe)/day; tsf = t_fall(am, 6.371e6+1.7374e6, GMe)/day
print("\nMoon->Earth to centre %.3f d, to contact %.3f d ; P/(4rt2)=%.3f d" % (tc, tsf, 27.321661/(4*math.sqrt(2))))
print("Moon contact speed km/s", v_at(am, 6.371e6+1.7374e6, GMe)/1e3)

# delta-v twist
vc = math.sqrt(GM/a); vesc = math.sqrt(2)*vc
vap = vc*math.sqrt(2*Rsun/(a+Rsun))
print("\nv_orb %.2f km/s = %.0f km/h = %.0f mph; escape at 1 AU %.2f; extra to escape %.2f; to graze Sun cancel %.2f; to stop dead %.2f" % (vc/1e3, vc*3.6, vc*2.23694, vesc/1e3, (vesc-vc)/1e3, (vc-vap)/1e3, vc/1e3))
print("energy ratio (v_inf^2) Sun-graze vs solar escape: %.2f ; vs Mars Hohmann v_inf:" % (((vc-vap)/(vesc-vc))**2))
# Mars Hohmann departure v_inf
am_ = 1.523679*AU
v_dep = math.sqrt(GM*(2/a - 2/(a+am_)))
print("Mars Hohmann v_inf %.2f km/s ; (Sun graze / Mars)^2 = %.1f ; (stop dead/Mars)^2 = %.1f" % ((v_dep-vc)/1e3, ((vc-vap)/(v_dep-vc))**2, (vc/(v_dep-vc))**2))
