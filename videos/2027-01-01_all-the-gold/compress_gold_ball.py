"""How much would a self-gravitating ball of gold shrink? Hydrostatic equilibrium with a Vinet equation of state for gold (K0 = 167 GPa, K' = 5.9-6.0), cold."""
import numpy as np
G=6.674e-11; ME=5.972e24; rho0=19283.0
def P_of(x,K0,K1):   # x = rho/rho0
    X=x**(-1/3.); return 3*K0*(1-X)/X**2*np.exp(1.5*(K1-1)*(1-X))
def solve(M,K0=167e9,K1=5.9):
    xs=np.linspace(1,6,60001); Ps=P_of(xs,K0,K1); rho=lambda P: rho0*np.interp(P,Ps,xs)
    def shoot(Pc):
        r=1.0; P=Pc; m=4/3*np.pi*r**3*rho(P); dr=4000.
        while P>0 and r<5e7:
            d=rho(P); g=G*m/r**2; P2=P-d*g*dr/2; r2=r+dr/2; d2=rho(max(P2,0)); m2=m+4*np.pi*r**2*d*dr/2; P-=d2*G*m2/r2**2*dr; m+=4*np.pi*r2**2*d2*dr; r+=dr
        return m,r
    a,b=1e10,5e14
    for _ in range(60):
        c=np.sqrt(a*b); m,r=shoot(c)
        if m<M: a=c
        else: b=c
    return r,c
for n in (1,3,10,13):
    r,Pc=solve(n*ME); r0=(3*n*ME/(4*np.pi*rho0))**(1/3); print(f'{n} Earth masses: normal density {2*r0/1e3:.0f} km = {2*r0/1.2742e7:.2f} Earth widths; squeezed by its own gravity {2*r/1e3:.0f} km = {2*r/1.2742e7:.2f} ({Pc/1e12:.1f} TPa at the centre)')
