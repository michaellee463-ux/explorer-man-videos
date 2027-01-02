"""Explorer Man 2027-01-02: every number in the video, computed. Ephemerides: astronomy-engine (VSOP87/NOVAS-checked) and ERFA epv00 as the second check."""
import numpy as np, astronomy as A, erfa, math
AU=149597870.7; MI=1.609344
def R(jd): # ERFA heliocentric earth, km ; jd TDB
    h,b=erfa.epv00(jd,0.0); return h['p']*AU
def dist(jd): return np.linalg.norm(R(jd),axis=-1)
def V(jd): h=1e-3; return float(np.linalg.norm(R(jd+h)-R(jd-h))/(2*h*86400))
def ext(jd0,s):
    g=jd0+np.arange(-12,12,1/24); g=g[np.argmin(s*dist(g))]+np.linspace(-.1,.1,20001); return g[np.argmin(s*dist(g))]
def utc(jd): return A.Time(jd-2451545.0-69.2/86400)
o={}
for n,(y,m,d),s in(('peri2027',(2027,1,3),1),('aph2027',(2027,7,5),-1),('aph2026',(2026,7,6),-1)):
    j0=erfa.cal2jd(y,m,d); t=ext(j0[0]+j0[1],s); r=float(dist(t)); o[n]=(t,r,V(t))
    print(n,'UTC',utc(t),'| km',round(r),'mi',round(r/MI),'| km/s',round(V(t),3),'mph',round(V(t)*3600/MI))
ap=A.SearchPlanetApsis(A.Body.Earth,A.Time.Make(2026,12,20,0,0,0)); print('astronomy-engine perihelion:',ap.time,round(ap.dist_km/MI))
tp,rp,vp=o['peri2027'];ta,ra,va=o['aph2027']; g=ra-rp
print('GAP',round(g),'km',round(g/MI),'mi; Moon distances',round(g/384400,2),'; Earth widths',round(g/12742,1))
print('if July = 100 steps, January =',round(100*rp/ra,2),'-> steps',round(100-100*rp/ra,2))
print('sunlight Jan vs Jul +%',round(((ra/rp)**2-1)*100,2),' Jul vs Jan -%',round((1-(rp/ra)**2)*100,2),'; Sun looks wider by %',round((ra/rp-1)*100,2))
print('speed difference mph',round((vp-va)*3600/MI))
s26=A.Seasons(2026);s27=A.Seasons(2027)
def D(a,b): return round(b.ut-a.ut,2)
print('N winter',s26.dec_solstice,'->',s27.mar_equinox,D(s26.dec_solstice,s27.mar_equinox)); print('spring',D(s27.mar_equinox,s27.jun_solstice),'summer',D(s27.jun_solstice,s27.sep_equinox),'autumn',D(s27.sep_equinox,s27.dec_solstice))
print('summer - winter days',round(D(s27.jun_solstice,s27.sep_equinox)-D(s26.dec_solstice,s27.mar_equinox),2))
# tilt at 40.7 N (New York)
def decl(jd): 
    e=A.Equator(A.Body.Sun,utc(jd),A.Observer(40.7,-74,0),True,True); return e.dec
for lat in(40.7,):
    res=[]
    for n,t,r in(('Jan 2',tp,rp),('Jul 5',ta,ra)):
        d=decl(t); alt=90-lat+d; la,de=math.radians(lat),math.radians(d); H=math.acos(-math.tan(la)*math.tan(de))
        Q=1361/math.pi*(AU/r)**2*(H*math.sin(la)*math.sin(de)+math.cos(la)*math.cos(de)*math.sin(H)); res.append((alt,math.sin(math.radians(alt)),2*H*12/math.pi,Q))
        print(n,'lat',lat,'decl',round(d,2),'noon Sun height',round(alt,1),'deg; beam spread over x',round(1/math.sin(math.radians(alt)),2),'; daylight h (geometric)',round(2*H*12/math.pi,2),'; daily-mean sunlight top of air W/m2',round(Q,1))
    print('beam spread ratio Jan/Jul',round(res[1][1]/res[0][1],2),'; sunlight per day, Jan as share of Jul',round(res[0][3]/res[1][3],3),'without distance effect',round(res[0][3]/res[1][3]/(ra/rp)**2,3))
print('drift: 1 day per 58 y -> half a year in',round(365.2422/2*58),'y; climatic precession mean period ~21,700 y, half',21700/2)
