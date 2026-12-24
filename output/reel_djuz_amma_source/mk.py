import json,subprocess
V="/mnt/user-data/uploads/3e53ec6f-61aa-484a-ab2d-333ad1073db7/copy_639833F2-CC5A-4E44-85A5-5EC35E86CEC4.MOV"
DUR=43.14
CAPS=json.load(open("caps.json"))
L=[]  # (png, x, y, S, E, slide, fadein)
L.append(("tcard",50,315,0.0,3.25,0,0.0))
L.append(("t1",50,395,0.10,3.25,30,0.25))
L.append(("t2",50,478,0.35,3.25,40,0.25))
L.append(("t3",50,722,0.60,3.25,30,0.25))
for k,(a,b,t) in enumerate(CAPS): L.append((f"cap{k}",60,1288,a-0.16,b+0.05,34,0.08))
L.append(("ccard",140,960,40.12,DUR,40,0.1))
L.append(("carr",440,990,40.25,DUR,-1,0.25))
L.append(("ctext",140,1228,40.35,DUR,30,0.25))
punch=[3.3,10.4,23.6,29.3,37.6]
Z="1"+"".join(f"+0.035*pow(max(0\\,1-(t-{c})/0.45)\\,2)*gte(t\\,{c})" for c in punch)
args=["ffmpeg","-v","error","-y","-i",V]
for n,*_ in L: args+=["-loop","1","-framerate","30","-t",str(DUR),"-i",f"ov/{n}.png"]
f=[f"[0:v]scale=w='trunc(1080*({Z})/2)*2':h='trunc(1920*({Z})/2)*2':eval=frame,crop=1080:1920,setsar=1[b0]"]
prev="b0"
for i,(n,x,y,S,E,sl,fi) in enumerate(L,1):
    fo=min(0.15,E-S-0.05)
    chain=f"[{i}:v]format=rgba"
    if fi>0: chain+=f",fade=in:st={max(0,S)}:d={fi}:alpha=1"
    if E<DUR-0.01: chain+=f",fade=out:st={E-fo}:d={fo}:alpha=1"
    f.append(chain+f"[o{i}]")
    if sl==-1: ye=f"{y}+14*sin(2*PI*1.5*(t-{S}))"
    elif sl>0: ye=f"{y}+{sl}*pow(max(0\\,1-(t-{S})/0.3)\\,2)"
    else: ye=str(y)
    f.append(f"[{prev}][o{i}]overlay=x={x}:y='{ye}':eval=frame:enable='between(t\\,{max(0,S)}\\,{E})'[b{i}]")
    prev=f"b{i}"
f.append(f"[{prev}]drawbox=x=0:y=0:w=iw:h=10:color=0x4F6F67@0.85:t=fill,drawbox=x=0:y=0:w='iw*t/{DUR}':h=10:color=0xE8742F:t=fill[vout]")
args+=["-filter_complex",";".join(f),"-map","[vout]","-map","0:a","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","copy","-movflags","+faststart","-t",str(DUR),"/home/user/Madina/output/reel_djuz_amma.mp4"]
r=subprocess.run(args,capture_output=True,text=True); print(r.returncode,r.stderr[-2000:])
