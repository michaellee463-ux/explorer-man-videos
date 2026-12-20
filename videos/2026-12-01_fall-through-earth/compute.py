"""Derived numbers for 'How long to fall through the Earth' (2026-12-01). No air, no heat, straight tunnel through the centre.
Models: (1) uniform density, (2) constant surface gravity, (3) PREM (Dziewonski & Anderson 1981) density -> integrate."""
import numpy as np
G=6.674e-11; R=6.371e6; g0=9.81; RE_KM=6371
D_KM=2*6371.0  # mean diameter, NASA mean radius 6,371 km -> 12,742 km
print(f"diameter (mean) = {D_KM:,.0f} km")
# 1) uniform: SHM, half period = pi*sqrt(R/g)
Tu=np.pi*np.sqrt(R/g0); vu=np.sqrt(g0*R)
print(f"uniform: fall time {Tu/60:.2f} min = {int(Tu//60)} min {Tu%60:.0f} s; peak speed {vu/1000:.2f} km/s = {vu*3.6:,.0f} km/h = {vu*2.23694:,.0f} mph")
Torb=2*np.pi*np.sqrt(R/g0); print(f"orbit skimming surface: period {Torb/60:.1f} min, half = {Torb/120:.1f} min (equals uniform fall time)")
# 2) constant g all the way to centre
Tc=2*np.sqrt(2*R/g0); vc=np.sqrt(2*g0*R)
print(f"constant g: fall time {Tc/60:.2f} min = {int(Tc//60)} min {Tc%60:.0f} s; peak speed {vc/1000:.2f} km/s")
# 3) PREM density (g/cm^3), x=r/6371 km
def rho(rk):
    x=rk/6371.0
    if rk<1221.5: return 13.0885-8.8381*x**2
    if rk<3480.0: return 12.5815-1.2638*x-3.6426*x**2-5.5281*x**3
    if rk<3630.0: return 7.9565-6.4761*x+5.5283*x**2-3.0807*x**3
    if rk<5600.0: return 7.9565-6.4761*x+5.5283*x**2-3.0807*x**3
    if rk<5701.0: return 7.9565-6.4761*x+5.5283*x**2-3.0807*x**3
    if rk<5771.0: return 5.3197-1.4836*x
    if rk<5971.0: return 11.2494-8.0298*x
    if rk<6151.0: return 7.1089-3.8045*x
    if rk<6346.6: return 2.6910+0.6924*x
    if rk<6356.0: return 2.900
    if rk<6368.0: return 2.600
    return 1.020
r=np.linspace(0,6371.0,200001); dens=np.array([rho(v) for v in r])*1000.0; rm=r*1000
dm=4*np.pi*rm**2*dens; M=np.concatenate([[0],np.cumsum((dm[1:]+dm[:-1])/2*np.diff(rm))])
g=np.where(rm>0,G*M/np.maximum(rm,1)**2,0.0)
print(f"PREM total mass {M[-1]:.4e} kg (real 5.972e24); surface g {g[-1]:.3f} m/s^2")
i=np.argmax(g); print(f"PREM max g {g[i]:.2f} m/s^2 = {g[i]/g[-1]:.3f} x surface, at r = {r[i]:.0f} km (depth {6371-r[i]:.0f} km; core-mantle boundary at 2,891 km depth)")
# speed at radius r: v^2 = 2*int_r^R g dr
dr=np.diff(rm); work=np.concatenate([[0],np.cumsum(((g[1:]+g[:-1])/2*dr)[::-1])])[::-1]
v=np.sqrt(2*work); print(f"PREM peak speed at centre {v[0]/1000:.2f} km/s = {v[0]*3.6:,.0f} km/h = {v[0]*2.23694:,.0f} mph")
j=np.argmin(abs(r-3480)); print(f"PREM speed at core-mantle boundary {v[j]/1000:.2f} km/s; time to CMB: ", end='')
vv=np.maximum(v,1e-3); dt=dr/((vv[1:]+vv[:-1])/2)
tcum=np.concatenate([[0],np.cumsum(dt[::-1])])[::-1]  # time from surface down to radius r
print(f"{tcum[j]/60:.1f} min")
half=tcum[0]; T=2*half; print(f"PREM fall time surface->centre {half/60:.2f} min; through {T/60:.2f} min = {int(T//60)} min {T%60:.0f} s (Klotz: 38 min 11 s)")
for d in (1000,2000,2891,5150):
    k=np.argmin(abs(r-(6371-d))); print(f"  depth {d} km: t={tcum[k]/60:.1f} min v={v[k]/1000:.2f} km/s g={g[k]:.2f}")
print(f"there and back (one full swing) {2*T/60:.0f} min")
print(f"Kola 12.262 km / 12,742 km = {12.262/D_KM*100:.2f}% of the way through")
print(f"ISS orbital speed ~7.66 km/s (NASA ~17,500 mph=7.82 km/s): PREM peak / ISS = {v[0]/7660:.2f}")
print(f"average speed through = {D_KM/(T/3600):,.0f} km/h")
