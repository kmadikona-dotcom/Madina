import numpy as np,wave
SR=44100;DUR=43.2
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
# hook
place(whoosh(0.5),0.02,g=-17)
place(impact(),1.40,g=-9); place(chime(1046.5,1.4),1.42,g=-21); place(whoosh(0.7,2000,9000),1.38,g=-24)
place(pop(700,350),1.98,g=-17)
place(whoosh(0.6,200,5000,rev=True),2.95,g=-15)
# callouts
for t,f0 in [(5.9,820),(8.15,780),(8.85,900),(10.55,820),(13.9,860)]: place(pop(f0,f0*0.45),t,g=-15)
for i,t in enumerate([19.85,20.45,21.05,21.75,22.35]): place(pop(700+i*110,(700+i*110)*0.5,0.1),t,g=-16)
place(pop(820,380),23.75,g=-15); place(chime(1568,1.0),23.8,g=-22)
place(pop(760,360),25.8,g=-16)
for t in [32.75,34.45,35.95]: place(whoosh(0.3,800,6000),t-0.05,g=-24); place(tick(2400),t+0.18,g=-17); place(chime(1760,0.6),t+0.2,g=-27)
place(pop(840,400),37.8,g=-14); place(chime(1318.5,1.2),37.85,g=-21)
place(whoosh(0.5),40.05,g=-17); place(pop(760,340),40.3,g=-14)
out=np.clip(out,-1,1)
with wave.open("sfx.wav","wb") as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok",np.abs(out).max())
