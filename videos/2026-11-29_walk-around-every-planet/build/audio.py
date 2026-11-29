import numpy as np, soundfile as sf
import render as R
SR=24000; L=int(R.TOTAL*SR); v=np.zeros(L,np.float32)
for a,t0 in zip(R.AUD,R.T0):
    w,sr=sf.read(a['file'],dtype='float32'); assert sr==SR
    w=w/ max(1e-6,np.sqrt(np.mean(w**2))) * 0.12   # level each clip
    i=int(t0*SR); v[i:i+len(w)]+=w[:max(0,L-i)]
v=v/np.abs(v).max()*0.9
t=np.arange(L)/SR; rng=np.random.default_rng(1)
pad=np.zeros(L)
for f,amp in ((55,1),(82.4,0.6),(110,0.45),(164.8,0.25)):
    pad+=amp*np.sin(2*np.pi*f*t+0.3*np.sin(2*np.pi*0.07*t))
pad*=0.6+0.4*np.sin(2*np.pi*t/8)**2
pad=pad/np.abs(pad).max()*0.045
fx=np.zeros(L)
def whoosh(t0,dur=0.5,amp=0.09):
    n=int(dur*SR); i=int(max(0,t0-dur*0.6)*SR); x=rng.standard_normal(n); out=np.zeros(n); seg=n//8
    for k in range(8):
        win=int(40-4.5*k); out[k*seg:(k+1)*seg]=np.convolve(x,np.ones(win)/win,'same')[k*seg:(k+1)*seg]
    env=np.sin(np.linspace(0,np.pi,n))**2; e=min(L,i+n); fx[i:e]+=(out*env*amp*4)[:e-i]
def impact(t0,amp=0.35,f0=70):
    n=int(0.9*SR); i=int(t0*SR); tt=np.arange(n)/SR
    s=np.sin(2*np.pi*(f0*tt-20*tt**2))*np.exp(-tt*5)+0.3*rng.standard_normal(n)*np.exp(-tt*30)
    e=min(L,i+n); fx[i:e]+=(s*amp)[:e-i]
def ding(t0,amp=0.06,f=1320):
    n=int(0.5*SR); i=int(t0*SR); tt=np.arange(n)/SR
    s=np.sin(2*np.pi*f*tt)*np.exp(-tt*8); e=min(L,i+n); fx[i:e]+=(s*amp)[:e-i]
impact(0.0,0.45)
for k in R.KEYS[1:]: whoosh(R.st(k))
for n,tc in R.CLOSE.items(): ding(tc,0.07,1320 if R.DAYS[n]<365 else 990)
impact(R.st('year'),0.35,60); impact(R.st('tease')+0.3,0.45,50); whoosh(R.st('tease')+0.1,1.0,0.13)
impact(R.st('sun'),0.45,48); impact(R.en('lap')-0.2,0.3,60); impact(R.st('laps'),0.3,65)
drop=R.st('reveal'); impact(drop,0.65,42); whoosh(drop,0.9,0.14)
for k in range(6): ding(drop+0.3+k*0.3, 0.05, 880*2**(k/6))
impact(R.st('life'),0.25,60); whoosh(R.st('light')+0.3,0.6,0.15)
beat=60/100; kick=np.zeros(L); tb=R.st('pluto')
while tb<R.TOTAL-0.3:
    if not (R.st('ask')<=tb<drop):
        n=int(0.35*SR); i=int(tb*SR); tt=np.arange(n)/SR
        k_=np.sin(2*np.pi*(55*tt+60*tt*np.exp(-tt*25)))*np.exp(-tt*9)
        e=min(L,i+n); kick[i:e]+=(k_*(0.09 if tb<drop else 0.12))[:e-i]
    tb+=beat
mix=v+pad+fx+kick
sf.write('mix.wav',np.clip(mix/max(1,np.abs(mix).max()/0.98),-1,1).astype(np.float32),SR)
print('ok',R.TOTAL)
