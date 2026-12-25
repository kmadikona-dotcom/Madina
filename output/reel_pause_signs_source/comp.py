import numpy as np,cv2,subprocess,sys,math
from caps import *
SRC="/root/.claude/uploads/7584293f-fa1b-5cf8-b74a-4b5c4afb9db7/09aba60d-IMG_3793.mp4"
AUD="clean.wav"
OUTF=sys.argv[1]; TEST=[float(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else None
W,H,FPS=1080,1920,30
SW,SH0=512,910; CY=200
VX,VY,VW,VH=145,470,790,1095
CB=910
bg=cv2.imread("bg.png").astype(np.float32)
Q={k:cv2.imread(f"{k}.png",cv2.IMREAD_UNCHANGED).astype(np.float32) for k in ["q1","q2"]}
SB={(k,c):cv2.imread(f"sb{k}_{c}.png",cv2.IMREAD_UNCHANGED).astype(np.float32) for k in range(7) for c in (0,1)}
LT=[CTA+2.05+0.17*k for k in range(6)]
NB={n:cv2.imread(f"nb{n}.png",cv2.IMREAD_UNCHANGED).astype(np.float32) for n in range(1,6)}
SPAN={1:(6,8),2:(8,11),3:(11,13),4:(13,16),5:(16,19)}
BADGE=cv2.imread("badge.png",cv2.IMREAD_UNCHANGED).astype(np.float32)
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
SOFT=cv2.GaussianBlur(cv2.dilate(PMK,np.ones((9,9))),(0,0),2.5)[...,None]
RY0,RY1,RX0,RX1=Y0-60,Y1+60,X0-60,X1+60
HH=Y1-Y0+12
def spatial(src):
    s2=src.astype(np.float32)
    reg=src[RY0:RY1,RX0:RX1]
    sm=cv2.resize(reg,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA)
    mk=cv2.resize(HARD[RY0:RY1,RX0:RX1],None,fx=0.5,fy=0.5,interpolation=cv2.INTER_NEAREST)
    base=cv2.inpaint(sm,mk,6,cv2.INPAINT_NS)
    base=cv2.resize(base,(reg.shape[1],reg.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    base=cv2.GaussianBlur(base,(0,0),2.2)
    out=s2.copy(); out[RY0:RY1,RX0:RX1]=base; return out
FY0,FY1=560,910
MF=(HARD[FY0:FY1]>0).astype(np.uint8)
MFd=cv2.dilate(MF,np.ones((11,11)))
GX,GY=np.meshgrid(np.arange(SW,dtype=np.float32),np.arange(FY1-FY0,dtype=np.float32))
ST={"prev":None,"pg":None,"i":-1}
CUTS=[int(x*30) for x in (2.30,3.90,4.20,9.50,25.93,28.17,32.13)]
def fill_flow(fl):
    # replace flow inside dilated mask by normalized-convolution of outside flow
    w=(1-MFd).astype(np.float32)
    out=fl.copy()
    for c in range(2):
        num=cv2.GaussianBlur(fl[...,c]*w,(0,0),18); den=cv2.GaussianBlur(w,(0,0),18)+1e-6
        out[...,c]=np.where(MFd>0,num/den,fl[...,c])
    return out
def clean(src):
    g=cv2.cvtColor(src[FY0:FY1],cv2.COLOR_BGR2GRAY)
    s2=src.astype(np.float32)
    ST["i"]+=1; i=ST["i"]; paper=int(4.2*30)<i<int(9.5*30)
    prev=ST["prev"]
    cut = prev is None or i in CUTS or np.abs(g.astype(np.float32)-ST["pg"].astype(np.float32))[MFd==0].mean()>22
    if cut:
        filled=spatial(src)
    else:
        fl=cv2.calcOpticalFlowFarneback(g,ST["pg"],None,0.5,4,21,4,5,1.1,0)
        fl=fill_flow(fl)
        warped=cv2.remap(prev[FY0:FY1],GX+fl[...,0],GY+fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sp=spatial(src); filled=sp.copy(); filled[FY0:FY1]=warped if paper else warped*0.8+sp[FY0:FY1]*0.2
    m=SOFT
    out=s2*(1-m)+filled*m
    ST["prev"]=out; ST["pg"]=g
    return np.clip(out,0,255).astype(np.uint8)
TC=float(np.interp(CUTV,V+[VEND],OUT+[TOTAL]))
def eback(x):
    x=min(max(x,0),1); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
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
    if t<CTA+0.2: blit(fr,BADGE,VX+262*VW/SW,VY+(791-CY)*VH/(SH0-CY),1.0 if t<CTA-0.05 else max(0,1-(t-CTA+0.05)/0.25))
    if t>CTA-0.05:
        bl=eout((t-CTA+0.05)/0.45)
        reg=fr[VY:VY+VH,VX:VX+VW]
        bb=cv2.GaussianBlur(cv2.resize(reg,(VW//4,VH//4)),(0,0),6); bb=cv2.resize(bb,(VW,VH))*0.62+np.array([31,43,40],np.float32)*0.38
        fr[VY:VY+VH,VX:VX+VW]=reg*(1-bl*m)+bb*(bl*m)
        for key,ts,y in [("q1",CTA+0.45,880),("q2",CTA+0.9,1045)]:
            if t>=ts:
                e=eout((t-ts)/0.3)
                if key=="q2":
                    sc=0.6+0.4*e+0.12*np.sin(min(1,(t-ts)/0.35)*np.pi)
                    blit(fr,cv2.resize(Q[key],None,fx=sc,fy=sc),540,y,min(1,(t-ts)/0.12))
                else: blit(fr,Q[key],540,y+30*(1-e),e)
        ts=CTA+1.6
        if t>=ts:
            e=eout((t-ts)/0.35); n=sum(1 for x in LT if t>=x)
            cur=1 if (n<6 or int((t-LT[-1])*2.5)%2==0) else 0
            sp=SB[(n,cur)]; sc=0.7+0.3*e+0.06*np.sin(min(1,(t-ts)/0.4)*np.pi)
            if n==6 and t>LT[-1]+0.2: sc*=1+0.025*np.sin((t-LT[-1])*5)
            blit(fr,cv2.resize(sp,None,fx=sc,fy=sc),540,1235,min(1,(t-ts)/0.15))
    for k in range(len(CAP)):
        if t>=CTA: break
        a,b=OUT[k],OUT[k+1]
        if a-0.02<=t<b:
            e=eout((t-a)/0.18); fo=min(1,(b-t)/0.08) if k<len(CAP)-1 else min(1,(CTA-t)/0.2)
            sc=0.86+0.14*eback((t-a)/0.32)
            sp=caps[k] if abs(sc-1)<0.004 else cv2.resize(caps[k],None,fx=sc,fy=sc)
            blit(fr,sp,540,338+18*(1-e),e*fo)
            for n,(i0,i1) in SPAN.items():
                if i0<=k<i1:
                    ta=OUT[i0]+0.12; ch,cw=caps[k].shape[:2]
                    bx=540+(cw-60)/2-6; by=338-(ch-70)/2+4
                    if t>=ta:
                        x=(t-ta)/0.35; bs=max(0.05,eback(x)); bb=cv2.resize(NB[n],None,fx=bs,fy=bs)
                        bfo=1 if k<i1-1 else min(1,(OUT[i1]-t)/0.12)
                        if x<1.2:
                            rr=int(40+70*min(1,x/1.2)); al=0.6*(1-min(1,x/1.2))
                            ov=fr.copy(); cv2.circle(ov,(int(bx),int(by)),rr,(47,116,232),6,cv2.LINE_AA); fr[:]=fr*(1-al)+ov*al
                        blit(fr,bb,bx,by,min(1,x*4)*bfo)
    return np.clip(fr,0,255).astype(np.uint8)
dec=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
fsz=SW*SH0*3; cur=-1; cache={}
def get(idx):
    global cur
    idx=max(0,min(idx,1139))
    while cur<idx:
        b=dec.stdout.read(fsz)
        if len(b)<fsz: idx=cur; break
        cur+=1; cache[cur]=np.frombuffer(b,np.uint8).reshape(SH0,SW,3)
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
 "-i",AUD,"-i","sfx3.wav","-filter_complex",f"[1:a]atrim=start={SH},asetpts=PTS-STARTPTS,aresample=48000,pan=stereo|c0=c0|c1=c0,volume=1.9,apad,atrim=end={TOTAL}[v];[2:a]aresample=48000,volume=1.9[s];[v][s]amix=inputs=2:normalize=0:duration=first,afade=t=out:st={TOTAL-0.5}:d=0.5[a]",
 "-map","0:v","-map","[a]","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","-t",str(TOTAL),OUTF],stdin=subprocess.PIPE)
for i in range(N):
    t=i/FPS; enc.stdin.write(frame(t,srcframe(t)).tobytes())
enc.stdin.close(); enc.wait(); print("frames",N)
