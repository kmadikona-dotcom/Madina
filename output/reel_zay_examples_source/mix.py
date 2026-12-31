import numpy as np,subprocess,json,sys
sys.path.insert(0,"/tmp/claude-0/s/345568740893/scratchpad/kar")
D="/tmp/claude-0/s/345568740893/scratchpad/mk2/"
J=json.load(open(D+"tl.json")); E=J["dur"]-0.55; TOT=E+7.45
src=open("/tmp/claude-0/s/345568740893/scratchpad/kar/sfx3.py").read().split("place(whoosh(0.5),0.0")[0].replace("DUR=36.7",f"DUR={TOT}")
exec(src)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+'cut.wav','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
out[:len(v)]+=v
def thump(d=0.22):
    n=int(d*SR);t=np.arange(n)/SR;f=70+180*np.exp(-t*35)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*18);s[:30]*=np.linspace(0,1,30);return s/np.abs(s).max()
place(whoosh(0.4,200,5000),E-0.05,g=-17)
place(pop(700,330),E+0.3,g=-16)
place(pop(620,300,0.09),E+0.75,g=-21)
for k in range(6): place(tick(2300+k*90,0.03),E+1.1+k*0.08,g=-20)
place(impact(0.8),E+1.6,g=-12); place(chime(1318.5,1.0),E+1.65,g=-21)
place(pop(820,400),E+1.9,g=-16); place(chime(1568,0.7),E+2.0,g=-24)
place(whoosh(0.45,200,5000,rev=True),E+3.00,g=-16)
place(pop(700,330),E+3.50,g=-16)
place(pop(820,400),E+3.85,g=-16)
place(whoosh(0.3,600,6000),E+4.15,g=-24); place(pop(760,360),E+4.20,g=-17)
place(thump(),E+4.85,g=-9); place(thump(),E+5.03,g=-10); place(chime(1760,0.5),E+5.07,g=-24)
place(pop(820,400),E+5.50,g=-16)
place(impact(0.7),E+5.85,g=-12)
for k in range(6): place(tick(2600+k*120,0.035),E+6.05+0.14*k,g=-14)
place(chime(1318.5,1.4),E+6.85,g=-18)
out[:]=np.clip(out,-1,1)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-',D+'final.wav'],input=out.astype(np.float32).tobytes(),check=True)
print("ok",TOT,np.abs(out).max())
