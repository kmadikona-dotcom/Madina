import pathlib, asyncio

D = pathlib.Path(__file__).parent
OUT = pathlib.Path("/home/user/Madina/output/stories_meeting")
OUT.mkdir(parents=True, exist_ok=True)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Amiri:wght@700&family=Noto+Color+Emoji&family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;0,900;1,800;1,900&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:Montserrat,'Noto Color Emoji',sans-serif;position:relative;background:var(--bg);color:var(--ink)}
.cream{--bg:#F7F3EC;--ink:#1F2B28;--line:#ACADA7;--badge:#4F6F67;--brand:#555D59}
.green{--bg:#4F6F67;--ink:#FFFFFF;--line:#8CA19C;--badge:#67837C;--brand:#D3DBD9}
.top{position:absolute;top:240px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:26px}
.top i{display:block;width:220px;height:3px;background:var(--line)}
.badge{background:var(--badge);color:#fff;font-weight:700;font-size:30px;padding:10px 26px;border-radius:10px}
.brand{position:absolute;bottom:170px;left:0;right:0;text-align:center;font-weight:800;font-size:27px;letter-spacing:9px;color:var(--brand)}
.moon{position:absolute;width:520px;height:520px;border-radius:50%;background:#65817A;top:230px;right:-260px}
.moon:after{content:"";position:absolute;width:520px;height:520px;border-radius:50%;background:#4F6F67;top:-40px;left:125px}
.wrap{position:absolute;top:350px;left:90px;right:90px;display:flex;flex-direction:column;align-items:center;text-align:center}
.kicker{font-weight:600;font-size:40px;margin-bottom:18px}
.h{font-family:Oswald,sans-serif;font-weight:700;text-transform:uppercase;line-height:1.02;letter-spacing:1px}
.h .o{color:#E8742F}
.photo{width:900px;border-radius:28px;overflow:hidden;margin-top:38px;box-shadow:0 18px 40px rgba(31,43,40,.18)}
.photo img{filter:saturate(.8);display:block;width:100%;height:100%;object-fit:cover}
.card{width:900px;background:#4F6F67;color:#fff;border-radius:28px;padding:36px 46px;margin-top:34px;text-align:left;font-weight:600;font-size:38px;line-height:1.38}
.green .card{background:#65817A}
.card b{font-weight:800}
.card .o, .t .o{color:#E8742F;font-weight:800}
.green .t .o{color:#F28A4A}
.t{font-weight:600;font-size:40px;line-height:1.35;margin-top:34px}
.t b{font-weight:800}
.arrow{margin-top:34px;font-weight:700;font-size:40px;letter-spacing:6px;opacity:.95}
.ar{font-family:Amiri,serif;font-weight:700;font-size:88px;line-height:1.25;padding-top:40px;direction:rtl;margin-bottom:6px}
.card + .card{margin-top:18px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:18px;width:900px;margin-top:36px}
.tile{background:#fff;border-radius:24px;overflow:hidden;display:flex;align-items:center;justify-content:center;padding:14px;box-shadow:0 12px 30px rgba(31,43,40,.12)}
.tile img{width:100%;height:100%;object-fit:contain;display:block}
.tile.wide{grid-column:1/3}
.cut{display:flex;align-items:flex-end;justify-content:center;gap:24px;width:960px;margin-top:34px}
.cut img{display:block;object-fit:contain;filter:drop-shadow(0 18px 22px rgba(20,30,28,.28))}
.qrow{width:900px;display:flex;flex-direction:column;gap:16px;margin-top:40px}
.qrow div{background:#65817A;border-radius:22px;padding:24px 34px;text-align:left;font-weight:700;font-size:36px;line-height:1.3;position:relative;padding-left:86px}
.qrow div:before{content:"?";position:absolute;left:26px;top:50%;transform:translateY(-50%);width:42px;height:42px;border-radius:50%;background:#E8742F;color:#fff;font-family:Oswald;font-size:28px;display:flex;align-items:center;justify-content:center}
.info{display:grid;grid-template-columns:1fr 1fr;gap:20px;width:900px;margin-top:44px}
.info div{background:#F7F3EC;color:#1F2B28;border-radius:26px;padding:30px 20px;text-align:center}
.info small{display:block;font-weight:800;font-size:22px;letter-spacing:5px;color:#4F6F67;text-transform:uppercase;margin-bottom:8px}
.info b{display:block;font-family:Oswald;font-weight:700;font-size:72px;line-height:1.05;color:#E8742F}
.info i{display:block;font-style:normal;font-weight:700;font-size:26px;margin-top:6px}
.cta{background:#E8742F;color:#fff;border-radius:28px;padding:30px 60px;font-family:Oswald;font-weight:700;font-size:80px;letter-spacing:3px;margin-top:26px}
.cut img{display:block;filter:drop-shadow(0 20px 24px rgba(20,30,28,.28))}
.person{margin-top:60px;width:430px}
.person .ln{fill:none;stroke:#fff;stroke-width:7;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1000;stroke-dashoffset:1000;animation:dr 1.6s cubic-bezier(.6,0,.3,1) forwards}
.person .ring{stroke:#8CA19C;stroke-width:3;animation-duration:2s}
.person .q{opacity:0;transform-origin:340px 70px;animation:pop .6s cubic-bezier(.3,1.6,.5,1) 2.3s forwards, fl 2.4s ease-in-out 2.9s infinite}
@keyframes dr{to{stroke-dashoffset:0}}
@keyframes pop{from{opacity:0;transform:scale(.3)}to{opacity:1;transform:scale(1)}}
@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
.hint{position:absolute;bottom:250px;left:0;right:0;text-align:center;font-weight:600;font-size:34px;color:var(--brand)}
"""

def page(theme, body, moon=False):
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head>
<body class="{theme}">{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=wrap>{body}</div>
<div class=brand>GLOBAL TAJWEED</div></body></html>"""

def img(name, h, pos="center"):
    return f'<div class=photo style="height:{h}px"><img src="img/{name}.jpg" style="object-position:{pos}"></div>'

slides = [
 page("green", f"""
  <div class=kicker>А вы когда-нибудь задумывались,</div>
  <div class=h style="font-size:92px">кто стоит<br>за созданием<br><span class=o>книг и курсов<br>Global Tajweed?</span></div>
  <div class=qrow>
   <div>С чего всё начиналось?</div>
   <div>Какая идея легла в основу компании?</div>
   <div>Кто стоит за её развитием?</div>
  </div>
  <svg class=person viewBox="0 0 430 380">
   <circle class="ln ring" pathLength="1000" cx="200" cy="200" r="170" transform="rotate(-90 200 200)"/>
   <circle class=ln pathLength="1000" cx="200" cy="140" r="58" transform="rotate(-90 200 140)" style="animation-delay:.4s"/>
   <path class=ln pathLength="1000" d="M85 330 C 85 250 140 222 200 222 C 260 222 315 250 315 330" style="animation-delay:.9s"/>
   <path class=ln pathLength="1000" d="M168 226 L 200 266 L 232 226" style="animation-delay:1.5s;stroke-width:6"/>
   <g class=q><path d="M316 52 c0 -20 16 -34 36 -34 c20 0 36 14 36 32 c0 26 -34 28 -34 52" fill="none" stroke="#E8742F" stroke-width="12" stroke-linecap="round"/><circle cx="354" cy="128" r="8" fill="#E8742F"/></g>
  </svg>
 """, moon=True),
 page("cream", f"""
  <div class=kicker style="color:#E8742F;font-weight:800">Уже завтра</div>
  <div class=h style="font-size:92px">История<br><span class=o>из первых уст</span></div>
  {img("p_founder", 640, "center 47%")}
  <div class=card>Наш гость — основатель Global Tajweed <b>Жолдас Дуйсенбин</b></div>
  <div class=t style="font-size:36px">Поговорим о его пути и <span class=o>истории создания компании</span></div>
 """),
 page("green", f"""
  <div class=kicker>И это ещё не всё!</div>
  <div class=h style="font-size:100px">VR-очки<br><span class=o>и новые технологии</span></div>
  <div class=t style="margin-top:14px;font-size:38px">в изучении таджвида</div>
  <div class=cut style="margin-top:46px"><img src="img/c_vr.png" style="width:960px"></div>
  <div class=card style="margin-top:50px">А также узнаем, <b>какие проекты готовит Global Tajweed</b></div>
 """, moon=True),
 page("cream", f"""
  <div class=kicker style="color:#4F6F67;font-weight:800">Особенная часть встречи</div>
  <div class=h style="font-size:84px">Онлайн-презентация книги<br><span class=o>«Украшение<br>чтения Корана»</span></div>
  <div class=cut style="margin-top:40px"><img src="img/c_cover.png" style="height:560px"></div>
  <div class=t style="font-size:38px">Расскажем о её <b>создании</b> и <b>предназначении</b></div>
 """),
 page("green", f"""
  <div class=h style="font-size:84px">Будем рады<br>провести этот вечер<br><span class=o>вместе с вами!</span></div>
  <div class=info>
   <div><small>Дата</small><b>12 декабря</b></div>
   <div><small>Время</small><b>19:00</b><i>по времени Астаны</i></div>
  </div>
  <div class=t style="font-size:36px;margin-top:50px">Чтобы присоединиться к онлайн-встрече,<br>напишите в Direct слово</div>
  <div class=cta>«ВСТРЕЧА»</div>
 """, moon=True),
]
for i,h in enumerate(slides,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
