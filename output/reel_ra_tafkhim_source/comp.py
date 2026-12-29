import numpy as np,cv2,subprocess,json,sys
D="/tmp/claude-0/s/345568740893/scratchpad/mk/"
SRC="/root/.claude/uploads/7584293f-fa1b-5cf8-b74a-4b5c4afb9db7/15b402ef-ScreenRecording_12-28-2026_20-47-53_1.mov"
OUT=sys.argv[1]; TEST=[float(x) for x in sys.argv[2:]]
g=json.load(open(D+"geo.json")); IT=g["items"]; CW,CH=g["CW"],g["CH"]
BG=cv2.imread(D+"bg.png").astype(np.float32)
rd=lambda f: cv2.imread(D+f,cv2.IMREAD_UNCHANGED).astype(np.float32)
ACT=[rd(f"act{k}.png") for k in range(8)]
CAP=[None]+[rd(f"cap{k}.png") for k in range(1,g["NC"])]
J=json.load(open(D+"tl.json")); ST=J["starts"]; DUR=J["dur"]
CAPI=[7,8,9,2,3,4,5,6]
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
    t=fi/30; fr=BG.copy()
    k=max([i for i in range(8) if ST[i]-0.12<=t],default=-1)
    if k>=0:
        st=ST[k]-0.12
        blit(fr,CAP[CAPI[k]],520,1372+14*(1-ss((t-st)/0.3)),min(1,(t-st)/0.2),0.92+0.08*eb((t-st)/0.4))
        x,y=IT[k]; blit(fr,ACT[k],x+CW/2,y+CH/2,min(1,(t-st)/0.12),1.0+0.08*eb((t-st)/0.3))
    o=np.clip(fr,0,255).astype(np.uint8)
    if TEST: cv2.imwrite(D+f"t_{t:.1f}.png",o)
    else: enc.stdin.write(o.tobytes())
if enc: enc.stdin.close(); enc.wait(); print("done")
