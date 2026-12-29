import numpy as np,cv2,subprocess,json,sys
D="/tmp/claude-0/s/345568740893/scratchpad/song/"
SRC="/tmp/claude-0/s/345568740893/scratchpad/ig8/v.mp4"
OUT=sys.argv[1]; TEST=sys.argv[2:]
g=json.load(open(D+"geo.json")); VX,VY,VW,VH,N=g["VX"],g["VY"],g["VW"],g["VH"],g["N"]
BG=cv2.imread(D+"bg.png").astype(np.float32)
CAPS=[cv2.imread(D+f"cap{k}.png",cv2.IMREAD_UNCHANGED).astype(np.float32) for k in range(N)]
CT=[float(x) for x in open("/tmp/claude-0/s/345568740893/scratchpad/ig8/ch.txt").read().split()]+[66.6]
assert len(CT)==N+1
r=36; m2=np.zeros((VH,VW),np.uint8); cv2.rectangle(m2,(r,0),(VW-r,VH),1,-1); cv2.rectangle(m2,(0,r),(VW,VH-r),1,-1)
for cx,cy in [(r,r),(VW-r,r),(r,VH-r),(VW-r,VH-r)]: cv2.circle(m2,(cx,cy),r,1,-1,cv2.LINE_AA)
M=cv2.GaussianBlur(m2.astype(np.float32),(0,0),0.8)[...,None]
def blit(fr,sp,cx,cy,a=1.0,sc=1.0):
    if a<=0.001: return
    if abs(sc-1)>0.003: sp=cv2.resize(sp,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=sp.shape[:2]; x0=int(cx-w/2); y0=int(cy-h/2)
    x1,y1=max(0,x0),max(0,y0); x2,y2=min(1080,x0+w),min(1920,y0+h)
    s=sp[y1-y0:y2-y0,x1-x0:x2-x0]; al=s[...,3:4]/255*a
    fr[y1:y2,x1:x2]=fr[y1:y2,x1:x2]*(1-al)+s[...,:3]*al
def eb(x):
    x=min(max(x,0),1); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def ss(x): x=min(max(x,0),1); return x*x*(3-2*x)
SW,SH=720,1280; Y0=45; Y1=Y0+640
dec=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
enc=None
if not TEST:
    enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-i",SRC,"-map","0:v","-map","1:a","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",OUT],stdin=subprocess.PIPE)
fi=0; tests=[float(t) for t in TEST]
while True:
    b=dec.stdout.read(SW*SH*3)
    if len(b)<SW*SH*3: break
    t=fi/30; fi+=1
    if tests and not any(abs(t-x)<0.017 for x in tests):
        if t>max(tests): break
        continue
    src=np.frombuffer(b,np.uint8).reshape(SH,SW,3)[Y0:Y1]
    v=cv2.resize(src,(VW,VH),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    bl=cv2.GaussianBlur(v,(0,0),1.2); v=np.clip(v+0.5*(v-bl),0,255)
    fr=BG.copy(); reg=fr[VY:VY+VH,VX:VX+VW]; fr[VY:VY+VH,VX:VX+VW]=reg*(1-M)+v*M
    for k in range(N):
        a,bb=CT[k],CT[k+1]
        if a-0.05<=t<bb:
            fo=min(1,(bb-t)/0.12) if k<N-1 else 1
            blit(fr,CAPS[k],540,1372+14*(1-ss((t-a)/0.25)),min(1,(t-a)/0.15+(1 if k==0 else 0))*fo,0.9+0.1*eb((t-a)/0.35) if k>0 else 1)
    o=np.clip(fr,0,255).astype(np.uint8)
    if tests: cv2.imwrite(D+f"t_{t:.1f}.png",o)
    else: enc.stdin.write(o.tobytes())
if enc: enc.stdin.close(); enc.wait(); print("frames",fi)
