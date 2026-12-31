import numpy as np,cv2,subprocess,json,sys
D="/tmp/claude-0/s/345568740893/scratchpad/mk2/"
SRC="/root/.claude/uploads/7584293f-fa1b-5cf8-b74a-4b5c4afb9db7/15b402ef-ScreenRecording_12-28-2026_20-47-53_1.mov"
OUT=sys.argv[1]; TEST=[float(x) for x in sys.argv[2:]]
g=json.load(open(D+"geo.json")); IT=g["items"]; CW,CH=g["CW"],g["CH"]
BG=cv2.imread(D+"bg.png").astype(np.float32)
rd=lambda f: cv2.imread(D+f,cv2.IMREAD_UNCHANGED).astype(np.float32)
ACT=[rd(f"act{k}.png") for k in range(12)]
DONE=[rd(f"done{k}.png") for k in range(12)]
CTAP=rd("ctap.png")
import subprocess as _sp
_a=np.frombuffer(_sp.run(['ffmpeg','-v','error','-i',D+'cut.wav','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
ENV=np.array([np.sqrt(np.mean(_a[int(i/30*48000):int((i+1)/30*48000)]**2)+1e-9) for i in range(int(len(_a)/48000*30))]); ENV=np.clip(ENV/ENV.max()*1.6,0,1)
def cta(fr,t):
    sc=1+0.025*np.sin(t*3.2)
    blit(fr,CTAP,540,1500,1,sc)
    w=CTAP.shape[1]*sc; cx=int(540-w/2+(30+20+44)*sc); cy=1500
    e=ENV[min(len(ENV)-1,int(t*30))]
    for j in range(5):
        h=int((14+44*e*(0.55+0.45*np.sin(t*14+j*1.3)**2))*sc)
        x=cx+int((j-2)*13*sc)
        cv2.line(fr,(x,cy-h//2),(x,cy+h//2),(255,255,255),int(7*sc),cv2.LINE_AA)
CAP=[None]+[rd(f"cap{k}.png") for k in range(1,g["NC"])]
J=json.load(open(D+"tl.json")); ST=J["starts"]; E=J["dur"]-0.55; DUR=E+9.0
EP={n:rd(f"e_{n}.png") for n in ["h1","l2","l4","st","h2","s1","s2","prof0","prof1","tease"]}
NUM={n:rd(f"e_n{n}.png") for n in list(range(0,100,5))+[100]}
BTN=[rd(f"e_b{k}.png") for k in range(7)]
P1=[("h1",0.25,560),("l2",0.7,780),("num",1.1,970),("l4",1.85,1165)]
P2=[("h2",3.45,420),("s1",3.8,650),("prof",4.15,855),("s2",5.45,1055)]
TAP=4.9
BT=5.85; TY=[6.05+0.14*k for k in range(6)]
FREEZE=None
CAPI=[1,2,3,4,5,6,7,5,8,9,10,11]
def blit(fr,sp,cx,cy,a=1.0,sc=1.0):
    if a<=0.001: return
    if abs(sc-1)>0.003: sp=cv2.resize(sp,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=sp.shape[:2]; x0=int(round(cx-w/2)); y0=int(round(cy-h/2))
    x1,y1=max(0,x0),max(0,y0); x2,y2=min(1080,x0+w),min(1920,y0+h)
    s=sp[y1-y0:y2-y0,x1-x0:x2-x0]; al=s[...,3:4]/255*a
    fr[y1:y2,x1:x2]=fr[y1:y2,x1:x2]*(1-al)+s[...,:3]*al
def eb(x):
    x=min(max(x,0),1); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def ss(x): x=min(max(x,0),1); return x*x*(3-2*x)
enc=None
if not TEST:
    enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-i",D+"final.wav","-map","0:v","-map","1:a","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",OUT],stdin=subprocess.PIPE)
frames=TEST and [int(round(t*30)) for t in TEST] or range(int(DUR*30))
for fi in frames:
    t=fi/30
    if t<E:
        fr=BG.copy()
        k=max([i for i in range(12) if ST[i]-0.12<=t],default=-1)
        for i in range(max(0,k)):
            x,y=IT[i]; blit(fr,DONE[i],x+CW/2,y+CH/2,min(1,(t-ST[i+1]+0.12)/0.25))
        cta(fr,t)
        if k>=0:
            st=ST[k]-0.12
            blit(fr,CAP[CAPI[k]],540,1338+14*(1-ss((t-st)/0.3)),min(1,(t-st)/0.2),0.92+0.08*eb((t-st)/0.4))
            x,y=IT[k]; blit(fr,ACT[k],x+CW/2,y+CH/2,min(1,(t-st)/0.12),1.0+0.08*eb((t-st)/0.3))
    else:
        if FREEZE is None:
            tt=E-0.01; fr0=BG.copy(); [blit(fr0,DONE[i],IT[i][0]+CW/2,IT[i][1]+CH/2) for i in range(11)]; cta(fr0,tt); k=11; x,y=IT[k]; blit(fr0,CAP[CAPI[k]],540,1338); blit(fr0,ACT[k],x+CW/2,y+CH/2,1,1.0)
            FREEZE=fr0
        r=(t-E)/0.3; s=ss(r)
        fr=cv2.GaussianBlur(FREEZE,(0,0),0.5+22*s) if s>0.01 else FREEZE.copy()
        fr=fr*(1-0.88*s)+np.array([236,243,247],np.float32)*0.88*s
        u=t-E
        out1=ss((u-3.15)/0.25)
        for n,t0,cy in P1:
            if u<t0: continue
            x=(u-t0)
            sp=EP[n] if n!="num" else NUM[min(100,int(min(1,x/0.5)*20)*5)]
            blit(fr,sp,540,cy+20*(1-ss(x/0.3))-60*out1,min(1,x/0.18)*(1-out1),0.88+0.12*eb(x/0.4))
        for n,t0,cy in P2:
            if u<t0: continue
            x=u-t0; sp=EP[n] if n!="prof" else EP["prof1" if u>=TAP+0.12 else "prof0"]
            blit(fr,sp,540,cy+24*(1-ss(x/0.3)),min(1,x/0.18),0.88+0.12*eb(x/0.4))
            if n=="prof" and TAP<=u<TAP+0.6:
                q=(u-TAP)/0.6; ov=fr.copy(); cv2.circle(ov,(795,855),int(20+90*q),(47,116,232),-1,cv2.LINE_AA); fr=fr*(1-0.35*(1-q))+ov*0.35*(1-q)
            if n=="prof" and TAP-0.25<=u<TAP+0.1:
                cv2.circle(fr,(795,855),30,(255,255,255),-1,cv2.LINE_AA)
        if u>=BT:
            x=u-BT; k=sum(1 for q in TY if u>=q)
            sc=0.85+0.15*eb(x/0.4)
            if u>TY[-1]+0.3: sc*=1+0.035*np.sin((u-TY[-1]-0.3)*5.5)
            blit(fr,BTN[k],540,1260,min(1,x/0.15),sc)
    o=np.clip(fr,0,255).astype(np.uint8)
    if TEST: cv2.imwrite(D+f"t_{t:.1f}.png",o)
    else:
        try: enc.stdin.write(o.tobytes())
        except BrokenPipeError: break
if enc:
    try: enc.stdin.close()
    except BrokenPipeError: pass
    enc.wait(); print("done")
