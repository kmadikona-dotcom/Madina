from parts import *
H=f'''<!DOCTYPE html><html><head><meta charset=utf-8><style>
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700;800&display=block');
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{font-family:Montserrat,sans-serif;background:radial-gradient(circle at 50% 30%,#22C3DC 0,#00AFCA 45%,#0095B0 100%);color:#fff;position:relative}}
.band{{position:absolute;top:0;bottom:0;width:120px}}
.band.l{{left:28px}}.band.r{{right:28px;transform:scaleX(-1)}}
.top{{position:absolute;top:110px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:26px}}
.top i{{display:block;width:140px;height:3px;background:rgba(255,255,255,.55)}}
.badge{{background:#4F6F67;color:#fff;font-weight:700;font-size:30px;padding:10px 26px;border-radius:12px}}
.sun{{position:absolute;left:300px;top:220px;width:480px;height:480px}}
.sun svg{{display:block;width:480px;height:480px}}
.wrap{{position:absolute;left:160px;right:160px;top:740px;text-align:center}}
.date{{font-family:Oswald;font-weight:700;font-size:56px;letter-spacing:10px;color:#FEC50C}}
.h{{font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:100px;line-height:1.04;margin-top:18px;text-shadow:0 6px 24px rgba(0,60,80,.25)}}
.h span{{color:#FEC50C}}
.kz{{font-weight:800;font-size:38px;margin-top:30px;letter-spacing:1px}}
.rule{{display:flex;justify-content:center;margin:34px 0 28px}}
.wish{{font-weight:600;font-size:35px;line-height:1.45;color:#EFFBFD}}
.foot{{position:absolute;bottom:100px;left:0;right:0;text-align:center;font-weight:800;font-size:26px;letter-spacing:10px;color:rgba(255,255,255,.85)}}
</style></head><body>
<svg class="band l" viewBox="0 0 120 1920" preserveAspectRatio="none" style="height:1920px"><defs>{PAT}</defs><rect width=120 height=1920 fill="url(#orn)"/></svg>
<svg class="band r" viewBox="0 0 120 1920" style="height:1920px"><defs>{PAT.replace("id=orn","id=orn2")}</defs><rect width=120 height=1920 fill="url(#orn2)"/></svg>
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=sun>{SUN}</div>
<div class=wrap>
 <div class=date>16 ДЕКАБРЯ</div>
 <div class=h>С Днём<br><span>Независимости,</span><br>Казахстан!</div>
 <div class=kz>Тәуелсіздік күні құтты болсын!</div>
 <div class=rule><svg viewBox="0 0 120 120" width=90 height=90 style="transform:rotate(180deg)">{MOT}</svg></div>
 <div class=wish>Пусть Аллах дарует нашей стране мир, единство и процветание, а нашему народу — благополучие, знания и баракат</div>
</div>
<div class=foot>GLOBAL TAJWEED</div>
</body></html>'''
open("kz.html","w").write(H)
