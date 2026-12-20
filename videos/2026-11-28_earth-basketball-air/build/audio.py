import numpy as np, soundfile as sf
import render as R
SR=24000; L=int(R.TOTAL*SR); v=np.zeros(L,np.float32)
for a,t0 in zip(R.AUD,R.T0):
    w,sr=sf.read(a['file'],dtype='float32'); assert sr==SR
    i=int(t0*SR); v[i:i+len(w)]+=w[:max(0,L-i)]
v=v/np.abs(v).max()*0.9
t=np.arange(L)/SR; rng=np.random.default_rng(1)
pad=np.zeros(L)
for f,amp in ((55,1),(82.4,0.6),(110,0.45),(164.8,0.25)):
    pad+=amp*np.sin(2*np.pi*f*t+0.3*np.sin(2*np.pi*0.07*t))
pad*=0.6+0.4*np.sin(2*np.pi*t/8)**2
pad=pad/np.abs(pad).max()*0.045*np.clip(t/0.2,0,1)*np.clip((t[-1]-t)/0.4,0,1)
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
impact(R.st('shrink')+3.0,0.35,60); impact(R.st('everest')-0.3,0.4,55)
impact(R.st('trench')+0.8,0.3,70); impact(R.st('ocean')+0.8,0.3,70); impact(R.st('jet')+0.7,0.25,80)
impact(R.st('tease')+0.2,0.5,48); whoosh(R.st('tease')+0.8,1.2,0.14)
impact(R.st('space')+0.6,0.4,55); impact(R.st('space')+3.4,0.35,60); impact(R.st('iss')+0.7,0.3,70); impact(R.st('ninety')+0.7,0.35,60)
drop=R.st('half')+2.6
impact(drop,0.6,45); whoosh(drop,0.9,0.14)
for k in range(6): ding(drop+0.3+k*1.8/6, 0.05, 880*2**(k/6))
impact(R.st('breath')-0.3,0.35,55); impact(R.st('loop')-0.2,0.35,60)
beat=60/100; kick=np.zeros(L); tb=R.st('everest')
while tb<R.TOTAL-0.5:
    if not (R.st('tease')<tb<drop):
        n=int(0.35*SR); i=int(tb*SR); tt=np.arange(n)/SR
        k_=np.sin(2*np.pi*(55*tt+60*tt*np.exp(-tt*25)))*np.exp(-tt*9)
        e=min(L,i+n); kick[i:e]+=(k_*(0.10 if tb<drop else 0.14))[:e-i]
    tb+=beat
mix=v+pad+fx+kick
sf.write('mix.wav',np.clip(mix/max(1,np.abs(mix).max()/0.98),-1,1).astype(np.float32),SR)
print('ok',R.TOTAL)
