import numpy as np,cv2,subprocess,json,sys
D="/tmp/claude-0/s/345568740893/scratchpad/mk/"
SRC="/root/.claude/uploads/7584293f-fa1b-5cf8-b74a-4b5c4afb9db7/15b402ef-ScreenRecording_12-28-2026_20-47-53_1.mov"
OUT=sys.argv[1]; TEST=[float(x) for x in sys.argv[2:]]
g=json.load(open(D+"geo.json")); IT=g["items"]; CW,CH=g["CW"],g["CH"]
BG=cv2.imread(D+"bg.png").astype(np.float32)
rd=lambda f: cv2.imread(D+f,cv2.IMREAD_UNCHANGED).astype(np.float32)
ACT=[rd(f"act{k}.png") for k in range(8)]
CAP=[None]+[rd(f"cap{k}.png") for k in range(1,g["NC"])]
TL=[(0,[],0),(1.6,[0],7),(6.5,[1],8),(13.8,[2],9),(22.0,[0,1,2],1),(31.8,[0],7),(32.4,[1],8),(33.4,[2],9),(34.1,[0,1,2],1),(36.1,[0],7),(36.7,[1],8),(37.3,[2],9),(39.7,[3],2),(51.0,[4],3),(64.2,[5],4),(77.0,[6],5),(95.8,[7],6),(999,[],6)]
KEEP=[(1.5,21.6),(31.7,34.15),(36.0,37.8),(44.5,50.6),(55.1,64.0),(67.55,76.5),(87.4,95.0),(103.8,108.5)]
DUR=sum(b-a for a,b in KEEP)
def orig(t):
    acc=0
    for a,b in KEEP:
        if t<acc+(b-a): return a+(t-acc),a,acc
        acc+=b-a
    a,b=KEEP[-1]; return b-0.001,a,acc-(b-a)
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
    enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-i",D+"cut.wav","-map","0:v","-map","1:a","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",OUT],stdin=subprocess.PIPE)
frames=TEST and [int(round(t*30)) for t in TEST] or range(int(DUR*30))
for fi in frames:
    T=fi/30; t,ia,oacc=orig(T); fr=BG.copy()
    seg=max(i for i in range(len(TL)) if TL[i][0]<=t); st,act,cap=TL[seg]
    # caption: find when caption index started
    cs0=max(TL[i][0] for i in range(len(TL)) if TL[i][2]==cap and TL[i][0]<=t and (i==0 or TL[i-1][2]!=cap)); cs=max(cs0,ia)
    if cap: blit(fr,CAP[cap],520,1372+14*(1-ss((t-cs)/0.3)),min(1,(t-cs)/0.2) if cs>0 else 1,0.92+0.08*eb((t-cs)/0.4) if cs>0 else 1)
    for k in act:
        st2=max(st,ia); x,y=IT[k]; e=(t-st2)/0.3
        blit(fr,ACT[k],x+CW/2,y+CH/2,min(1,(t-st2)/0.12),1.0+0.08*eb(e))
    o=np.clip(fr,0,255).astype(np.uint8)
    if TEST: cv2.imwrite(D+f"t_{T:.1f}.png",o)
    else: enc.stdin.write(o.tobytes())
if enc: enc.stdin.close(); enc.wait(); print("done")
