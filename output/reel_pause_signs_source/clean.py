import numpy as np,json,wave,sys
SR=48000
a=np.fromfile("a48.raw",np.float32)
# highpass ~80Hz (one-pole x2)
def hp(x,fc=80):
    rc=1/(2*np.pi*fc); dt=1/SR; al=rc/(rc+dt); y=np.zeros_like(x); 
    from scipy.signal import butter,sosfiltfilt
    return sosfiltfilt(butter(4,fc,'hp',fs=SR,output='sos'),x)
from scipy.signal import butter,sosfiltfilt
a=sosfiltfilt(butter(4,80,'hp',fs=SR,output='sos'),a).astype(np.float32)
# speech band energy (300-3400) for VAD
sb=sosfiltfilt(butter(4,[250,3500],'bp',fs=SR,output='sos'),a)
hop=480; n=len(a)//hop
rms=np.sqrt((sb[:n*hop].reshape(n,hop)**2).mean(1))+1e-9
d=20*np.log10(rms)
TH=float(sys.argv[1]) if len(sys.argv)>1 else -44
on=d>TH
# remove short blips (<90ms) = clicks
segs=[];i=0
while i<n:
    if on[i]:
        j=i
        while j<n and on[j]: j+=1
        segs.append([i,j]); i=j
    else: i+=1
# merge gaps <140ms
m=[]
for s in segs:
    if m and s[0]-m[-1][1]<30: m[-1][1]=s[1]
    else: m.append(s)
m=[s for s in m if s[1]-s[0]>=9]
# require peak level inside segment > -30 (breaths are quieter)
m=[s for s in m if d[s[0]:s[1]].max()>-30]
END=33.86
g=np.zeros(n)
for s,e in m:
    g[max(0,s-8):min(n,e+28)]=1
g[int(END*100):]=0
END_I=int(END*100)
gs=np.repeat(g,hop); gs=np.pad(gs,(0,len(a)-len(gs)))
k=int(0.04*SR); ker=np.hanning(2*k); ker/=ker.sum()
gs=np.convolve(gs,ker,'same')
gs=0.12+0.88*gs
e0=int((END-0.08)*SR); gs[e0:int(END*SR)]*=np.linspace(1,0,int(END*SR)-e0); gs[int(END*SR):]=0
out=a*gs
for s,e in m:
    if s/100<END: print(f"{s/100:.2f}-{e/100:.2f} peak{d[s:e].max():.0f}")
w=wave.open("clean.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes()); w.close()
