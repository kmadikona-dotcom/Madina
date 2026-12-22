import cv2,numpy as np,subprocess,os
V="/root/.claude/uploads/7584293f-fa1b-5cf8-b74a-4b5c4afb9db7/7bbfe3d7-IMG_3706.mp4"
cap=cv2.VideoCapture(V); frames=[]
while True:
    ok,f=cap.read()
    if not ok: break
    frames.append(f)
print(len(frames),frames[0].shape)
X0,X1,Y0,Y1=250,1350,30,1180
def mask(f):
    hsv=cv2.cvtColor(f[Y0:Y1,X0:X1],cv2.COLOR_BGR2HSV)
    m=cv2.inRange(hsv,(5,40,150),(25,160,255)).astype(np.float32)/255
    return cv2.GaussianBlur(m,(0,0),3)
ref=mask(frames[299])
def bb(m):
    ys,xs=np.where(m>.5); return xs.min(),ys.min(),xs.max(),ys.max()
rb=bb(ref); fixed=0
for i,f in enumerate(frames):
    m=mask(f); b=bb(m)
    if max(abs(p-q) for p,q in zip(b,rb))<=4: continue
    W=np.eye(2,3,dtype=np.float32)
    # init from bbox
    sx=(rb[2]-rb[0])/(b[2]-b[0]); sy=(rb[3]-rb[1])/(b[3]-b[1]); s=(sx+sy)/2
    W[0,0]=W[1,1]=s; W[0,2]=rb[0]-s*b[0]; W[1,2]=rb[1]-s*b[1]
    # ECC maps template(ref) coords -> input; we want input->ref, so estimate warp of m onto ref via inverse
    Wi=cv2.invertAffineTransform(W)
    try:
        _,Wi=cv2.findTransformECC(ref,m,Wi,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6),None,5)
    except cv2.error as e: print("ecc fail",i)
    reg=f[Y0:Y1,X0:X1]
    out=cv2.warpAffine(reg,Wi,(X1-X0,Y1-Y0),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255))
    f[Y0:Y1,X0:X1]=out; fixed+=1
    if i in (320,): 
        print("after",bb(mask(f)),"ref",rb)
print("fixed frames",fixed)
# retime
fps=30
v=[0,.87,1.67,2.47,3.33,4.07,4.9,5.7,6.53,7.33,8.1,8.97,9.7,10.53,11.33,12.0,12.8,13.57,14.37,15.1,15.87,16.67,17.57,18.33,19.23,20.0,20.9]
a=[0.6,1.23,1.95,2.71,3.34,4.12,4.9,5.58,6.41,7.22,8.1,9.01,9.88,10.66,11.61,12.24,13.07,13.81,14.54,15.34,16.04,16.75,17.48,18.27,19.03,19.76,20.48]
lead=0.05
A=[0]+[x-lead for x in a[1:]]
end=21.62; vend=len(frames)/fps
V2=v+[vend]; A2=A+[end]
out=subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","840x1210","-r","30","-i","-","-c:v","libx264","-crf","12","-pix_fmt","yuv420p","mid.mp4"],stdin=subprocess.PIPE)
n=int(end*fps)
for k in range(n):
    T=k/fps; j=max(i for i in range(len(A2)-1) if A2[i]<=T) if T>=0 else 0
    j=min(j,len(A2)-2)
    st=V2[j]+(T-A2[j])*(V2[j+1]-V2[j])/(A2[j+1]-A2[j])
    idx=min(len(frames)-1,int(round(st*fps)))
    f=frames[idx][0:2390,180:1840]
    f=cv2.resize(f,(840,1210),interpolation=cv2.INTER_AREA)
    out.stdin.write(f.tobytes())
out.stdin.close(); out.wait(); print("done",n)
