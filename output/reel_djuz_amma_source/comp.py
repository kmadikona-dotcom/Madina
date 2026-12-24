import numpy as np,cv2,json,subprocess,sys,math
V="/mnt/user-data/uploads/3e53ec6f-61aa-484a-ab2d-333ad1073db7/copy_639833F2-CC5A-4E44-85A5-5EC35E86CEC4.MOV"
OUT=sys.argv[1] if len(sys.argv)>1 else "/home/user/Madina/output/reel_djuz_amma.mp4"
ONLY=[float(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else None
W,H,FPS=1080,1920,30
caps=json.load(open("caps.json")); bbs=json.load(open("capbb.json"))
SP={}
def sp(n):
    if n not in SP:
        im=cv2.imread(f"sp/{n}.png",cv2.IMREAD_UNCHANGED).astype(np.float32)/255.0
        SP[n]=im
    return SP[n]
CREAM=np.array([236,243,247],np.float32)/255  # BGR
DARK=np.array([40,43,31],np.float32)/255
ORANGE=np.array([47,116,232],np.float32)/255
def clamp(x):return max(0.0,min(1.0,x))
def eout(x):x=clamp(x);return 1-(1-x)**3
def eback(x):
    x=clamp(x);c1=1.70158;c3=c1+1;return 1+c3*(x-1)**3+c1*(x-1)**2
def blit(fr,spr,cx,cy,s=1.0,a=1.0):
    if a<=0.003 or s<=0.02:return
    h,w=spr.shape[:2]
    if abs(s-1)>0.004: spr=cv2.resize(spr,(max(1,int(w*s)),max(1,int(h*s))),interpolation=cv2.INTER_LINEAR); h,w=spr.shape[:2]
    x0=int(round(cx-w/2));y0=int(round(cy-h/2))
    X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return
    s_=spr[Y0-y0:Y1-y0,X0-x0:X1-x0]; al=s_[...,3:4]*a
    fr[Y0:Y1,X0:X1]=fr[Y0:Y1,X0:X1]*(1-al)+s_[...,:3]*al
def rmask(w,h,r):
    m=np.zeros((h,w),np.uint8); r=min(r,h//2,w//2)
    cv2.rectangle(m,(r,0),(w-r-1,h-1),255,-1);cv2.rectangle(m,(0,r),(w-1,h-r-1),255,-1)
    for cx,cy in [(r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1)]: cv2.circle(m,(cx,cy),r,255,-1,cv2.LINE_AA)
    return m.astype(np.float32)/255
def glass(fr,rect,a=1.0,r=36,tint=0.62):
    if a<=0.003:return
    x0,y0,x1,y1=[int(round(v)) for v in rect]; x0=max(0,x0);y0=max(0,y0);x1=min(W,x1);y1=min(H,y1)
    w,h=x1-x0,y1-y0
    if w<10 or h<10:return
    M=40; X0,Y0,X1,Y1=max(0,x0-M),max(0,y0-M),min(W,x1+M),min(H,y1+M)
    reg=fr[Y0:Y1,X0:X1]
    bl=cv2.GaussianBlur(reg,(0,0),18)[y0-Y0:y0-Y0+h,x0-X0:x0-X0+w]
    g=bl*(1-tint)+CREAM*tint
    acc=int(min(7,h*0.05))
    g[h-acc:]=ORANGE
    m=rmask(w,h,r)[...,None]*a
    # soft shadow
    sh=np.zeros((h+40,w+40),np.float32); sh[20:20+h,20:20+w]=rmask(w,h,r); sh=cv2.GaussianBlur(sh,(0,0),10)*0.18*a
    sx0,sy0=x0-20,y0-12; SX0,SY0=max(0,sx0),max(0,sy0); SX1,SY1=min(W,sx0+w+40),min(H,sy0+h+40)
    fr[SY0:SY1,SX0:SX1]*=(1-sh[SY0-sy0:SY1-sy0,SX0-sx0:SX1-sx0,None])
    fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-m)+g*m
def lerp(a,b,x):return [ai+(bi-ai)*x for ai,bi in zip(a,b)]
def uni(a,b):return [min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3])]
# caption rects
R=[]
for k,((a,b,t),bb) in enumerate(zip(caps,bbs)):
    s=sp(f"cap{k}"); sw,sh=s.shape[1]-60,s.shape[0]-60
    cx=(bb[0]+bb[2])/2; cy=(bb[1]+bb[3])/2
    w=max(bb[2]-bb[0]+56,sw+64); h=max(bb[3]-bb[1]+40,sh+44)
    R.append([cx-w/2,cy-h/2,cx+w/2,cy+h/2])
def capglass(t):
    for k,(a,b,_) in enumerate(caps):
        s,e=a-0.12,b+0.05
        if s<=t<=e:
            prev=k>0 and caps[k-1][1]+0.05>=s-0.4
            if prev:
                x=eout((t-s)/0.28); return lerp(uni(R[k-1],R[k]),R[k],x),1.0
            return R[k],clamp((t-s)/0.1)
        nxt=k+1<len(caps) and caps[k+1][0]-0.12-e<=0.4
        if e<t<caps[k+1][0]-0.12 if nxt else False: return R[k],1.0
        if not nxt and e<t<=e+0.15: return R[k],1-(t-e)/0.15
    return None
def captext(fr,t):
    n=len(caps)
    for k,(a,b,_) in enumerate(caps):
        s=a-0.04
        e=b+0.05
        if k+1<n: e=min(e,caps[k+1][0]-0.04)
        if s<=t<=e:
            x=(t-s)/0.32; al=clamp((t-s)/0.16)*clamp((e-t)/0.1)
            cx=(R[k][0]+R[k][2])/2; cy=(R[k][1]+R[k][3])/2+22*(1-eout(x))
            blit(fr,sp(f"cap{k}"),cx,cy,1.0,al)
def pop(fr,n,cx,cy,t,ti,to,dur=0.4):
    if t<ti or t>to+0.25:return
    x=(t-ti)/dur; s=0.55+0.45*eback(x); a=clamp((t-ti)/0.15)
    if t>to: q=(t-to)/0.25; a*=1-q; s*=1-0.12*q
    blit(fr,sp(n),cx,cy,s,a)
def slide(fr,n,cx,cy,t,ti,to,dx=-120):
    if t<ti or t>to+0.25:return
    x=eout((t-ti)/0.4); a=clamp((t-ti)/0.2)
    if t>to: a*=1-(t-to)/0.25
    blit(fr,sp(n),cx+dx*(1-x),cy,1.0,a)
def ring(fr,cx,cy,t,ti,to,r0=110):
    if t<ti+0.3 or t>to:return
    for ph in (0,0.6):
        q=((t-ti-0.3+ph)%1.2)/1.2
        r=int(r0+70*q); a=(1-q)*0.7
        ov=fr.copy(); cv2.circle(ov,(int(cx),int(cy)),r,tuple(float(v) for v in ORANGE),6,cv2.LINE_AA)
        fr[:]=fr*(1-a)+ov*a
TITLE=[([40,330,1040,515],0.10,"ta",(540,424)),([118,522,962,692],1.42,"tb",(540,607)),([55,696,1025,884],1.98,"tc",(540,790))]
RULES=[("r_mad",19.85),("r_gun",20.45),("r_kal",21.05),("r_ihf",21.75),("r_idg",22.35)]
def rulepos():
    rows=[RULES[:3],RULES[3:]]; out={}
    for ri,row in enumerate(rows):
        ws=[sp(n).shape[1]-60 for n,_ in row]; tot=sum(ws)+22*(len(ws)-1); x=540-tot/2
        for (n,_),w in zip(row,ws): out[n]=(x+w/2,330+ri*120); x+=w+22
    return out
RP=None
def frame(fr,t):
    global RP
    if RP is None: RP=rulepos()
    # hook: blurred, tinted background + kinetic title
    if t<3.55:
        f=1.0 if t<3.2 else 1-eout((t-3.2)/0.3)
        if f>0.002:
            sm=cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA)
            sm=cv2.GaussianBlur(sm,(0,0),12)
            bg=cv2.resize(sm,(W,H),interpolation=cv2.INTER_LINEAR)
            bg=bg*0.42+DARK*0.58
            fr[:]=fr*(1-f)+bg*f
        ex=clamp((t-3.0)/0.25); es=1+0.18*eout(ex); ea=1-ex
        if t>=0.08:
            x=(t-0.08)/0.45; blit(fr,sp("ha"),540,730+40*(1-eout(x)),es,clamp((t-0.08)/0.25)*ea)
        if t>=1.40:
            x=(t-1.40)/0.32; sc=1+0.35*(1-eout(x)); al=clamp((t-1.40)/0.08)*ea
            if t<1.75:
                q=clamp((t-1.40)/0.35); blit(fr,sp("hb"),540,880,sc*(1+0.25*q),al*(1-q)*0.35)
            blit(fr,sp("hb"),540,880,sc*es,al)
        if t>=1.62:
            w=int(520*eout((t-1.62)/0.35)*es); y=1000
            if w>4: 
                ov=fr.copy(); cv2.rectangle(ov,(540-w//2,y),(540+w//2,y+12),tuple(float(v) for v in ORANGE),-1); fr[:]=fr*(1-ea)+ov*ea
        if t>=1.98:
            x=(t-1.98)/0.45; blit(fr,sp("hc"),540,1090+40*(1-eout(x)),es,clamp((t-1.98)/0.25)*ea)
    g=capglass(t)
    if g: glass(fr,g[0],g[1])
    captext(fr,t)
    pop(fr,"b4",850,420,t,5.9,7.85)
    pop(fr,"c1",540,330,t,8.15,10.25); pop(fr,"c3",540,450,t,8.85,10.25)
    pop(fr,"cjuz",540,350,t,10.55,13.65); pop(fr,"csur",540,350,t,13.9,15.65)
    for n,ti in RULES: pop(fr,n,RP[n][0],RP[n][1],t,ti,23.25)
    ring(fr,830,420,t,23.75,25.55); pop(fr,"qr",830,420,t,23.75,25.55)
    pop(fr,"aud",540,350,t,25.8,27.55)
    for n,ti,y in [("k1",32.75,330),("k2",34.45,440),("k3",35.95,550)]: slide(fr,n,540,y,t,ti,37.45)
    ring(fr,840,420,t,37.8,40.15,120); pop(fr,"one",840,420,t,37.8,40.15)
    if t>=40.12:
        a=clamp((t-40.12)/0.1); glass(fr,[150,972,930,1512],a,r=44)
        pop(fr,"arr",540,1105+16*math.sin(2*math.pi*1.4*max(0,t-40.5)),t,40.3,99)
        x=(t-40.45)/0.35
        if t>40.45: blit(fr,sp("cta"),540,1340+24*(1-eout(x)),1.0,clamp((t-40.45)/0.2))
def run():
    if ONLY:
        for t in ONLY:
            raw=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",V,"-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
            fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)/255; frame(fr,t)
            cv2.imwrite(f"cf_{t}.png",(fr*255).clip(0,255).astype(np.uint8))
        return
    dec=subprocess.Popen(["ffmpeg","-v","error","-i",V,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",V,"-i","sfx.wav","-filter_complex","[1:a]aresample=44100[va];[va][2:a]amix=inputs=2:normalize=0:duration=first[aout]","-map","0:v","-map","[aout]","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",OUT],stdin=subprocess.PIPE)
    n=0
    while True:
        raw=dec.stdout.read(W*H*3)
        if len(raw)<W*H*3:break
        fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)/255
        frame(fr,n/FPS)
        enc.stdin.write((fr*255+0.5).clip(0,255).astype(np.uint8).tobytes()); n+=1
    enc.stdin.close(); enc.wait(); print("frames",n)
run()
