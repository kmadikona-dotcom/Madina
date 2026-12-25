import numpy as np,cv2,subprocess,sys,math
from caps import *
SRC="/root/.claude/uploads/7584293f-fa1b-5cf8-b74a-4b5c4afb9db7/09aba60d-IMG_3793.mp4"
AUD="/root/.claude/uploads/7584293f-fa1b-5cf8-b74a-4b5c4afb9db7/497fb2ce-Karaganda_3.m4a"
OUTF=sys.argv[1]; TEST=[float(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else None
W,H,FPS=1080,1920,30
SW,SH0=512,910; CY=200
VX,VY,VW,VH=159,502,762,1060
bg=cv2.imread("bg.png").astype(np.float32)
caps=[cv2.imread(f"cap{k}.png",cv2.IMREAD_UNCHANGED).astype(np.float32) for k in range(len(CAP))]
m=np.zeros((VH,VW),np.float32); r=36
cv2.rectangle(m,(r,0),(VW-r,VH),1,-1); cv2.rectangle(m,(0,r),(VW,VH-r),1,-1)
for cx,cy in [(r,r),(VW-r,r),(r,VH-r),(VW-r,VH-r)]: cv2.circle(m,(cx,cy),r,1,-1)
m=cv2.GaussianBlur(m,(3,3),0)[...,None]
def eout(x): x=min(max(x,0),1); return 1-(1-x)**3
def src_time(t): return float(np.interp(t,OUT+[TOTAL],V+[VEND]))
def blit(fr,sp,cx,cy,a):
    h,w=sp.shape[:2]; x0,y0=int(cx-w/2),int(cy-h/2)
    al=sp[...,3:4]/255*a; fr[y0:y0+h,x0:x0+w]=fr[y0:y0+h,x0:x0+w]*(1-al)+sp[...,:3]*al
def frame(t,src):
    fr=bg.copy()
    v=src[CY:,:].astype(np.float32)
    v=cv2.resize(v,(VW,VH),interpolation=cv2.INTER_CUBIC)
    v=np.clip(v*1.5-cv2.GaussianBlur(v,(0,0),2)*0.5,0,255)
    fr[VY:VY+VH,VX:VX+VW]=fr[VY:VY+VH,VX:VX+VW]*(1-m)+v*m
    for k in range(len(CAP)):
        a,b=OUT[k],OUT[k+1]
        if a-0.02<=t<b:
            e=eout((t-a)/0.18); fo=1 if k==len(CAP)-1 else min(1,(b-t)/0.08)
            blit(fr,caps[k],540,372+24*(1-e),e*fo)
    return np.clip(fr,0,255).astype(np.uint8)
dec=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
fsz=SW*SH0*3; cur=-1; buf=None
def get(idx):
    global cur,buf
    while cur<idx:
        b=dec.stdout.read(fsz)
        if len(b)<fsz: break
        buf=np.frombuffer(b,np.uint8).reshape(SH0,SW,3); cur+=1
    return buf
if TEST:
    for t in TEST:
        cv2.imwrite(f"cf_{t}.png",frame(t,get(int(round(src_time(t)*FPS)))))
    sys.exit()
N=int(math.ceil(TOTAL*FPS))
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-i",AUD,"-filter_complex",f"[1:a]atrim=start={SH},asetpts=PTS-STARTPTS,apad,atrim=end={TOTAL},afade=t=out:st={TOTAL-0.6}:d=0.6[a]",
 "-map","0:v","-map","[a]","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","-t",str(TOTAL),OUTF],stdin=subprocess.PIPE)
for i in range(N):
    t=i/FPS; enc.stdin.write(frame(t,get(min(int(round(src_time(t)*FPS)),1139))).tobytes())
enc.stdin.close(); enc.wait(); print("frames",N)
