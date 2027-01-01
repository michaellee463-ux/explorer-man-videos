import math
RHO=19300; OZ=31.1034768; PRICE=3596.70; POP=8.34e9
side=lambda m:(m/RHO)**(1/3)
print("== mined"); 
for t in (219891,222600,224200): print(t,'t -> cube',round(side(t*1e3),2),'m =',round(side(t*1e3)/.3048,1),'ft =',round(side(t*1e3)/.9144,1),'yd')
M=224200e3; print('value at',PRICE,': $',round(M*1000/OZ*PRICE/1e12,1),'trillion')
for t in (219891,224200):
    g=t*1e6/POP; print('share',round(g,1),'g =',round(g/OZ,2),'oz = $',round(g/OZ*PRICE),' cube',round((g/19.3)**(1/3),2),'cm (board-game die 1.6 cm)')
print('side in storeys of 10-11 ft:',round(22.6/.3048/10.5,1),' NBA court 94 ft, tennis court 78 ft')
print("== core: 32.5 % of 5.972e24 kg")
mc=.325*5.972e24
for n,ppb in (('Wang 2018 low',481-182),('Wang 2018',481),('McDonough',500),('Wang 2018 high',481+182)):
    m=mc*ppb*1e-9; v=m/RHO; print(n,ppb,'ppb:',f'{m/1e3:.2e} t, cube {v**(1/3)/1e3:.1f} km = {v**(1/3)/1609.344:.1f} mi, x Everest {v**(1/3)/8848.86:.2f}, x mined {m/M:.2e}, layer on land {v/1.489e14*100:.0f} cm, whole Earth {v/5.101e14*100:.0f} cm')
print('core top 2,891 km =',round(2891/1.609344),'mi')
print("== GW170817, 3-13 Earth masses (Cote 2018), others: ~10 gold+platinum (Berger), ~200 (Kasen)")
for k in (3,13,200):
    v=k*5.972e24/RHO; r=(3*v/4/math.pi)**(1/3); print(k,'Earth masses: ball',round(2*r/1e3),'km wide =',round(2*r/12.742e6,2),'Earth diameters (Earth 12,742)')
