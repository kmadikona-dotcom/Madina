import re
from parts import *
kz=open("build.py").read()
EAGLE=eval(kz.split("EAGLE=",1)[1].split("\n",1)[0])
I="../sale/sh/"
def b(img,w,o,n,name):
    return f'<div class=bk><img class={img[2:5]} src={I}{img} style="width:{w}px"><div class=nm>{name}</div><div class=pr><s>{o} ₸</s><b>{n} ₸</b></div></div>'
H=f'''<!DOCTYPE html><html><head><meta charset=utf-8><style>
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700;800&display=block');
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{font-family:Montserrat,sans-serif;background:radial-gradient(circle at 50% 30%,#22C3DC 0,#00AFCA 45%,#0095B0 100%);color:#fff;position:relative}}
.band{{position:absolute;top:0;bottom:0;width:100px}}.band.l{{left:22px}}.band.r{{right:22px;transform:scaleX(-1)}}
.top{{position:absolute;top:110px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:26px}}
.top i{{display:block;width:140px;height:3px;background:rgba(255,255,255,.55)}}
.badge{{background:#4F6F67;color:#fff;font-weight:700;font-size:30px;padding:10px 26px;border-radius:12px}}
.sun{{position:absolute;left:430px;top:190px;width:220px;height:220px}}.sun svg{{width:220px;height:220px;display:block}}
.eagle{{position:absolute;left:396px;top:306px}}
.w{{position:absolute;left:150px;right:150px;top:460px;text-align:center}}
.k{{font-weight:800;font-size:30px;letter-spacing:8px;color:#FEC50C;text-transform:uppercase}}
.h{{font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:80px;line-height:1.03;margin-top:10px;text-shadow:0 6px 24px rgba(0,60,80,.25)}}
.h span{{color:#FEC50C}}
.t{{font-weight:600;font-size:32px;line-height:1.4;margin-top:18px;color:#EFFBFD}}
.books{{position:absolute;left:130px;right:130px;top:925px;display:flex;flex-wrap:wrap;justify-content:center;align-items:flex-end;gap:34px 34px}}
.bk{{display:flex;flex-direction:column;align-items:center;text-align:center}}
.bk img{{display:block;filter:drop-shadow(0 14px 20px rgba(0,30,40,.4))}}
.bk img.juz{{filter:drop-shadow(0 0 1.5px #fff) drop-shadow(0 0 1.5px #fff) drop-shadow(0 14px 22px rgba(0,30,40,.55))}}
.nm{{font-weight:700;font-size:20px;margin-top:12px;max-width:260px;line-height:1.2}}
.pr{{display:flex;gap:10px;align-items:center;margin-top:6px}}
.pr s{{font-weight:600;font-size:20px;opacity:.75;text-decoration-color:#FEC50C;text-decoration-thickness:2px}}
.pr b{{font-family:Oswald;font-weight:700;font-size:28px;background:#FEC50C;color:#1F2B28;border-radius:10px;padding:0 10px}}
.arrow{{position:absolute;left:510px;top:1590px;width:60px;height:80px}}
.foot{{position:absolute;bottom:100px;left:0;right:0;text-align:center;font-weight:800;font-size:26px;letter-spacing:10px;color:rgba(255,255,255,.85)}}
</style></head><body>
<svg class="band l" viewBox="0 0 100 1920" style="height:1920px"><defs>{PAT.replace('width=120 height=120','width=100 height=100').replace('<path','<path transform="scale(.8333)"')}</defs><rect width=100 height=1920 fill="url(#orn)"/></svg>
<svg class="band r" viewBox="0 0 100 1920" style="height:1920px"><defs>{PAT.replace('id=orn','id=orn2').replace('width=120 height=120','width=100 height=100').replace('<path','<path transform="scale(.8333)"')}</defs><rect width=100 height=1920 fill="url(#orn2)"/></svg>
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=sun>{SUN}</div><div class=eagle>{EAGLE.replace('width=630 height=333','width=289 height=153')}</div>
<div class=w><div class=k>Напоминаем</div>
<div class=h>Сегодня —<br><span>последний день</span><br>акции</div>
<div class=t style="margin-top:14px">в честь <b style="color:#FEC50C;font-weight:800">Дня Независимости</b> —<br>все наши книги со скидкой <b style="color:#FEC50C;font-weight:800">−30%</b></div></div>
<div class=books>
{b("c_cover.png",150,"15 000","10 500","Хильят ат-тилява")}
{b("c_illus.png",140,"20 000","14 000","Иллюстрированный таджвид")}
{b("c_juz_hi.png",250,"16 000","11 200","Джуз Амма")}
{b("c_arabic.png",300,"55 000","38 500","Набор по арабскому языку")}
{b("c_kids.png",260,"15 000","10 500","Детский таджвид")}
</div>
<svg class=arrow viewBox="0 0 90 120"><path d="M45 6 V100 M14 72 L45 106 L76 72" fill=none stroke="#FEC50C" stroke-width=10 stroke-linecap=round stroke-linejoin=round /></svg>
<div class=foot>GLOBAL TAJWEED</div>
</body></html>'''
open("last.html","w").write(H)
