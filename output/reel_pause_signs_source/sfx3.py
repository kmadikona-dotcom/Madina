import numpy as np,wave
SR=48000;DUR=36.7
out=np.zeros((int(SR*DUR),2),np.float32)
rng=np.random.default_rng(7)
def db(x):return 10**(x/20)
def place(sig,t,pan=0.0,g=0.0):
    i=int(t*SR); n=min(len(sig),len(out)-i)
    if sig.ndim==1: sig=np.stack([sig*(1-max(0,pan)),sig*(1+min(0,pan))],1)
    out[i:i+n]+=sig[:n]*db(g)
def band(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F[(f<lo)|(f>hi)]=0;return np.fft.irfft(F,len(x))
def whoosh(d=0.55,lo=250,hi=4000,rev=False):
    n=int(d*SR);x=np.linspace(0,1,n);nz=band(rng.standard_normal(n),lo,hi)
    env=np.sin(np.pi*x**(0.6 if not rev else 1.6))**2
    s=nz*env;s/=np.abs(s).max()
    L=s*(1-x*0.6);R=s*(0.4+x*0.6)
    return np.stack([L,R],1)
def pop(f0=900,f1=380,d=0.12):
    n=int(d*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*40)
    ph=2*np.pi*np.cumsum(f)/SR;s=np.sin(ph)*np.exp(-t*30)
    s[:40]*=np.linspace(0,1,40);return s/np.abs(s).max()
def chime(f=1318.5,d=1.2):
    n=int(d*SR);t=np.arange(n)/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*(3+m*2)) for m,a in [(1,1),(1.5,.5),(2,.35),(3,.15)])
    s[:200]*=np.linspace(0,1,200);return s/np.abs(s).max()
def impact(d=0.9):
    n=int(d*SR);t=np.arange(n)/SR;f=45+70*np.exp(-t*9)
    b=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5)
    nz=band(rng.standard_normal(n),60,1800)*np.exp(-t*14)*0.5
    s=b+nz;s[:60]*=np.linspace(0,1,60);return s/np.abs(s).max()
def tick(f=2200,d=0.05):
    n=int(d*SR);t=np.arange(n)/SR;s=np.sin(2*np.pi*f*t)*np.exp(-t*90);return s/np.abs(s).max()

place(whoosh(0.5),0.0,g=-18); place(impact(0.7),0.05,g=-17)
place(pop(620,300,0.09),2.4799999999999995,g=-25)
place(pop(620,300,0.09),3.5999999999999996,g=-25)
place(pop(620,300,0.09),4.9399999999999995,g=-25)
place(whoosh(0.8,300,7000),7.09,g=-20); place(pop(700,330),7.4399999999999995,g=-17)
place(pop(620,300,0.09),8.76,g=-25)
place(pop(880,420),10.140000000000002,g=-15); place(chime(1318.5,0.9),10.260000000000002,g=-23); place(whoosh(0.35,1500,8000),10.190000000000003,g=-28)
place(pop(620,300,0.09),11.040000000000001,g=-25)
place(pop(880,420),12.62,g=-15); place(chime(1318.5,0.9),12.739999999999998,g=-23); place(whoosh(0.35,1500,8000),12.67,g=-28)
place(pop(620,300,0.09),13.780000000000003,g=-25)
place(pop(620,300,0.09),14.92,g=-25)
place(pop(880,420),16.52,g=-15); place(chime(1318.5,0.9),16.64,g=-23); place(whoosh(0.35,1500,8000),16.57,g=-28)
place(pop(620,300,0.09),17.88,g=-25)
place(pop(880,420),19.919999999999998,g=-15); place(chime(1318.5,0.9),20.04,g=-23); place(whoosh(0.35,1500,8000),19.97,g=-28)
place(pop(620,300,0.09),20.4,g=-25)
place(pop(620,300,0.09),21.919999999999998,g=-25)
place(pop(880,420),23.419999999999998,g=-15); place(chime(1318.5,0.9),23.54,g=-23); place(whoosh(0.35,1500,8000),23.47,g=-28)
place(pop(620,300,0.09),24.6,g=-25)
place(pop(620,300,0.09),25.8,g=-25)
place(impact(0.8),27.419999999999998,g=-16)
place(pop(820,380),28.9,g=-17); place(chime(1568,0.8),29.0,g=-24)
place(whoosh(0.6,300,6000),27.363,g=-22)
place(whoosh(0.6,200,5000,rev=True),30.419999999999998,g=-16)
place(pop(760,360),30.97,g=-16)
place(impact(),31.4,g=-10); place(chime(1046.5,1.3),31.419999999999998,g=-22)
place(pop(820,400),32.12,g=-16)
place(tick(2600+0*120,0.035),32.57,g=-15)
place(tick(2600+1*120,0.035),32.74,g=-15)
place(tick(2600+2*120,0.035),32.910000000000004,g=-15)
place(tick(2600+3*120,0.035),33.08,g=-15)
place(tick(2600+4*120,0.035),33.25,g=-15)
place(tick(2600+5*120,0.035),33.42,g=-15)
place(chime(1318.5,1.3),33.57,g=-19)
out=np.clip(out,-1,1)
with wave.open("sfx3.wav","wb") as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok",np.abs(out).max())
