import numpy as np,cv2,subprocess,sys,math
from caps import *
SRC="/root/.claude/uploads/7584293f-fa1b-5cf8-b74a-4b5c4afb9db7/09aba60d-IMG_3793.mp4"
AUD="clean.wav"
OUTF=sys.argv[1]; TEST=[float(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else None
W,H,FPS=1080,1920,30
SW,SH0=512,910; CY=200
VX,VY,VW,VH=159,502,762,1060
CB=910
bg=cv2.imread("bg.png").astype(np.float32)
Q={k:cv2.imread(f"{k}.png",cv2.IMREAD_UNCHANGED).astype(np.float32) for k in ["q1","q2","q3","q4","q5"]}
caps=[cv2.imread(f"cap{k}.png",cv2.IMREAD_UNCHANGED).astype(np.float32) for k in range(len(CAP))]
m=np.zeros((VH,VW),np.float32); r=36
cv2.rectangle(m,(r,0),(VW-r,VH),1,-1); cv2.rectangle(m,(0,r),(VW,VH-r),1,-1)
for cx,cy in [(r,r),(VW-r,r),(r,VH-r),(VW-r,VH-r)]: cv2.circle(m,(cx,cy),r,1,-1)
m=cv2.GaussianBlur(m,(3,3),0)[...,None]
PM=np.zeros((SH0,SW),np.uint8); cv2.rectangle(PM,(148,764),(374,817),255,-1)
Y0,Y1,X0,X1=764,818,148,376
PMK=np.zeros((SH0,SW),np.float32)
cv2.rectangle(PMK,(X0+27,Y0),(X1-27,Y1),1,-1); cv2.circle(PMK,(X0+27,(Y0+Y1)//2),27,1,-1); cv2.circle(PMK,(X1-27,(Y0+Y1)//2),27,1,-1)
HARD=(cv2.dilate(PMK,np.ones((9,9)))>0.5).astype(np.uint8)*255
SOFT=cv2.GaussianBlur(cv2.dilate(PMK,np.ones((15,15))),(0,0),5)[...,None]
RY0,RY1,RX0,RX1=Y0-60,Y1+60,X0-60,X1+60
HH=Y1-Y0+12
def clean(src):
    s2=src.astype(np.float32)
    reg=src[RY0:RY1,RX0:RX1]
    sm=cv2.resize(reg,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA)
    mk=cv2.resize(HARD[RY0:RY1,RX0:RX1],None,fx=0.5,fy=0.5,interpolation=cv2.INTER_NEAREST)
    base=cv2.inpaint(sm,mk,6,cv2.INPAINT_NS)
    base=cv2.resize(base,(reg.shape[1],reg.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    base=cv2.GaussianBlur(base,(0,0),2.2)
    # texture from reflected neighbourhood
    up=s2[Y0-6-HH:Y0-6][::-1]; dn=s2[Y1+6:Y1+6+HH][::-1]
    refl=dn
    det=refl-cv2.GaussianBlur(refl,(0,0),3)
    tex=base.copy(); tex[Y0-6-RY0:Y0-6-RY0+HH]+=det[:,RX0:RX1]*0.4
    m=SOFT[RY0:RY1,RX0:RX1]
    s2[RY0:RY1,RX0:RX1]=s2[RY0:RY1,RX0:RX1]*(1-m)+tex*m
    return np.clip(s2,0,255).astype(np.uint8)
TC=float(np.interp(CUTV,V+[VEND],OUT+[TOTAL]))
def eout(x): x=min(max(x,0),1); return 1-(1-x)**3
def src_time(t): return float(np.interp(t,OUT+[TOTAL],V+[VEND]))
def blit(fr,sp,cx,cy,a):
    h,w=sp.shape[:2]; x0,y0=int(cx-w/2),int(cy-h/2)
    al=sp[...,3:4]/255*a; fr[y0:y0+h,x0:x0+w]=fr[y0:y0+h,x0:x0+w]*(1-al)+sp[...,:3]*al
def frame(t,src):
    fr=bg.copy()
    v=src[CY:CB,:].astype(np.float32)
    v=cv2.resize(v,(VW,VH),interpolation=cv2.INTER_CUBIC)
    v=np.clip(v*1.5-cv2.GaussianBlur(v,(0,0),2)*0.5,0,255)
    fr[VY:VY+VH,VX:VX+VW]=fr[VY:VY+VH,VX:VX+VW]*(1-m)+v*m
    if t>CTA-0.05:
        bl=eout((t-CTA+0.05)/0.45)
        reg=fr[VY:VY+VH,VX:VX+VW]
        bb=cv2.GaussianBlur(cv2.resize(reg,(VW//4,VH//4)),(0,0),6); bb=cv2.resize(bb,(VW,VH))*0.62+np.array([31,43,40],np.float32)*0.38
        fr[VY:VY+VH,VX:VX+VW]=reg*(1-bl*m)+bb*(bl*m)
        for key,ts,y in [("q1",CTA+0.45,800),("q2",CTA+0.9,965),("q3",CTA+1.6,1120),("q4",CTA+1.95,1245),("q5",CTA+2.45,1385)]:
            if t>=ts:
                e=eout((t-ts)/0.3)
                if key in("q2","q4"):
                    sc=0.6+0.4*e+0.12*np.sin(min(1,(t-ts)/0.35)*np.pi)
                    sp=Q[key]; sp=cv2.resize(sp,None,fx=sc,fy=sc)
                    if key=="q4" and t>ts+0.6: 
                        p=1+0.03*np.sin((t-ts-0.6)*5); sp=cv2.resize(Q[key],None,fx=p,fy=p)
                    blit(fr,sp,540,y,min(1,(t-ts)/0.12))
                else: blit(fr,Q[key],540,y+30*(1-e),e)
    for k in range(len(CAP)):
        if t>=CTA: break
        a,b=OUT[k],OUT[k+1]
        if a-0.02<=t<b:
            e=eout((t-a)/0.18); fo=min(1,(b-t)/0.08) if k<len(CAP)-1 else min(1,(CTA-t)/0.2)
            blit(fr,caps[k],540,372+24*(1-e),e*fo)
    return np.clip(fr,0,255).astype(np.uint8)
dec=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
fsz=SW*SH0*3; cur=-1; cache={}
def get(idx):
    global cur
    idx=max(0,min(idx,1139))
    while cur<idx:
        b=dec.stdout.read(fsz)
        if len(b)<fsz: idx=cur; break
        cur+=1; cache[cur]=clean(np.frombuffer(b,np.uint8).reshape(SH0,SW,3))
        for k in [k for k in cache if k<cur-40]: del cache[k]
    return cache[idx]
CF=0.5
def srcframe(t):
    st=src_time(t)
    if abs(t-TC)<CF/2:
        a=(t-TC+CF/2)/CF; a=a*a*(3-2*a)
        f1=get(int(CUTV*FPS)-1).astype(np.float32); f2=get(int(round(max(st,CUTV)*FPS))).astype(np.float32)
        if a<1e-3: return get(min(int(round(st*FPS)),int(CUTV*FPS)-1))
        return (f1*(1-a)+f2*a).astype(np.uint8)
    return get(int(round(st*FPS)))
if TEST:
    for t in TEST:
        cv2.imwrite(f"cf_{t}.png",frame(t,srcframe(t)))
    sys.exit()
N=int(math.ceil(TOTAL*FPS))
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-i",AUD,"-i","sfx2.wav","-filter_complex",f"[1:a]atrim=start={SH},asetpts=PTS-STARTPTS,aresample=48000,pan=stereo|c0=c0|c1=c0,volume=1.9,apad,atrim=end={TOTAL}[v];[2:a]aresample=48000,volume=1.9[s];[v][s]amix=inputs=2:normalize=0:duration=first,afade=t=out:st={TOTAL-0.5}:d=0.5[a]",
 "-map","0:v","-map","[a]","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","-t",str(TOTAL),OUTF],stdin=subprocess.PIPE)
for i in range(N):
    t=i/FPS; enc.stdin.write(frame(t,srcframe(t)).tobytes())
enc.stdin.close(); enc.wait(); print("frames",N)
