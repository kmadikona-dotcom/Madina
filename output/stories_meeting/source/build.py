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
.tm img{width:100%;height:100%;object-fit:contain;display:block}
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
<style>
.an{{opacity:0;animation:up .7s cubic-bezier(.2,1.2,.4,1) forwards}}
@keyframes up{{from{{opacity:0;transform:translateY(60px)}}to{{opacity:1;transform:none}}}}
.hl{{display:block;opacity:0;animation:hl .7s cubic-bezier(.2,1.3,.4,1) forwards}}
@keyframes hl{{from{{opacity:0;transform:translateY(70px) scale(.9)}}to{{opacity:1;transform:none}}}}
.qrow div{{opacity:0;animation:sl .65s cubic-bezier(.2,1.4,.4,1) forwards}}
@keyframes sl{{from{{opacity:0;transform:translateX(-140px)}}to{{opacity:1;transform:none}}}}
.qrow div:before{{animation:qb 1.6s ease-in-out infinite}}
@keyframes qb{{0%,100%{{transform:translateY(-50%) scale(1)}}50%{{transform:translateY(-50%) scale(1.18)}}}}
.person2{{width:520px;margin-top:40px;overflow:visible}}
.person2 .ln{{fill:none;stroke:#fff;stroke-width:8;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1000;stroke-dashoffset:1000;animation:dr .8s cubic-bezier(.6,0,.3,1) forwards}}
@keyframes dr{{to{{stroke-dashoffset:0}}}}
.person2 .spin{{transform-origin:260px 220px;animation:spin 9s linear infinite,fi .6s ease 2.4s backwards}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes fi{{from{{opacity:0}}}}
.person2 .body{{transform-origin:260px 220px;animation:br 2.2s ease-in-out 3.2s infinite}}
@keyframes sf{{to{{opacity:.16}}}}
@keyframes br{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.05)}}}}
.person2 .q{{opacity:0;animation:pop .55s cubic-bezier(.3,1.8,.5,1) forwards,fl 2s ease-in-out infinite}}
@keyframes pop{{from{{opacity:0;transform:scale(.2) rotate(-30deg)}}to{{opacity:1;transform:none}}}}
@keyframes fl{{0%,100%{{translate:0 0}}50%{{translate:0 -16px}}}}
.person2 .sp{{opacity:0;transform-box:fill-box;transform-origin:center;animation:tw 1.4s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:0;transform:scale(.3)}}50%{{opacity:1;transform:scale(1)}}}}
.moon{{animation:mo 6s ease-in-out infinite alternate}}
@keyframes mo{{to{{transform:translate(-30px,20px)}}}}
</style>
  <div class="kicker an" style="animation-delay:.1s">А вы когда-нибудь задумывались,</div>
  <div class=h style="font-size:92px"><span class=hl style="animation-delay:.3s">кто стоит</span><span class=hl style="animation-delay:.45s">за разработкой</span><span class="hl o" style="animation-delay:.65s">книг и курсов</span><span class="hl o" style="animation-delay:.8s">Global Tajweed?</span></div>
  <div class=qrow>
   <div style="animation-delay:1.2s">С чего всё начиналось?</div>
   <div style="animation-delay:1.45s">Какая идея легла в основу компании?</div>
   <div style="animation-delay:1.7s">Кто стоит за её развитием?</div>
  </div>
  <svg class=person2 viewBox="0 0 520 420">
   <circle class=spin cx="260" cy="220" r="185" fill="none" stroke="#8CA19C" stroke-width="4" stroke-dasharray="6 18" stroke-linecap="round"/>
   <defs><clipPath id=cc><circle cx="260" cy="220" r="160"/></clipPath></defs>
   <circle class=ln pathLength="1000" cx="260" cy="220" r="160" transform="rotate(-90 260 220)" style="stroke:#F7F3EC;stroke-width:5;animation-delay:1.9s"/>
   <g class=body clip-path="url(#cc)">
    <g transform="translate(84 78) scale(.5)">
     <path d="M696 593 Q679 544 665.0 519.5 Q651 495 629.5 468.5 Q608 442 599.5 433.5 Q591 425 579.0 417.5 Q567 410 510.0 382.0 Q453 354 446.0 346.5 Q439 339 435.5 331.5 Q432 324 428.0 319.5 Q424 315 425.5 282.0 Q427 249 432.0 228.5 Q437 208 436.5 201.0 Q436 194 432.0 185.0 Q428 176 420.5 172.0 Q413 168 412.5 140.0 Q412 112 409.0 100.5 Q406 89 398.5 74.0 Q391 59 381.5 47.0 Q372 35 366.5 30.0 Q361 25 346.0 17.5 Q331 10 315.0 6.5 Q299 3 285.0 4.0 Q271 5 263.5 2.5 Q256 0 242.5 1.5 Q229 3 201.0 19.0 Q173 35 162.5 50.5 Q152 66 145.5 80.5 Q139 95 135.5 107.0 Q132 119 131.5 135.0 Q131 151 134.5 164.0 Q138 177 144.0 187.0 Q150 197 152.0 205.0 Q154 213 151.0 219.0 Q148 225 148.0 233.0 Q148 241 150.0 247.5 Q152 254 157.5 263.0 Q163 272 164.0 284.0 Q165 296 169.0 311.5 Q173 327 180.5 340.5 Q188 354 199.0 365.0 Q210 376 201.5 381.0 Q193 386 162.0 396.0 Q131 406 106.5 424.5 Q82 443 65.0 477.0 Q48 511 34.5 551.0 L21 591 L21 760 L696 760 Z" fill="#fff" style="opacity:0;animation:sf .8s ease 3.4s forwards"/>
     <path class=ln pathLength="1000" d="M696 593 Q679 544 665.0 519.5 Q651 495 629.5 468.5 Q608 442 599.5 433.5 Q591 425 579.0 417.5 Q567 410 510.0 382.0 Q453 354 446.0 346.5 Q439 339 435.5 331.5 Q432 324 428.0 319.5 Q424 315 425.5 282.0 Q427 249 432.0 228.5 Q437 208 436.5 201.0 Q436 194 432.0 185.0 Q428 176 420.5 172.0 Q413 168 412.5 140.0 Q412 112 409.0 100.5 Q406 89 398.5 74.0 Q391 59 381.5 47.0 Q372 35 366.5 30.0 Q361 25 346.0 17.5 Q331 10 315.0 6.5 Q299 3 285.0 4.0 Q271 5 263.5 2.5 Q256 0 242.5 1.5 Q229 3 201.0 19.0 Q173 35 162.5 50.5 Q152 66 145.5 80.5 Q139 95 135.5 107.0 Q132 119 131.5 135.0 Q131 151 134.5 164.0 Q138 177 144.0 187.0 Q150 197 152.0 205.0 Q154 213 151.0 219.0 Q148 225 148.0 233.0 Q148 241 150.0 247.5 Q152 254 157.5 263.0 Q163 272 164.0 284.0 Q165 296 169.0 311.5 Q173 327 180.5 340.5 Q188 354 199.0 365.0 Q210 376 201.5 381.0 Q193 386 162.0 396.0 Q131 406 106.5 424.5 Q82 443 65.0 477.0 Q48 511 34.5 551.0 L21 591" style="stroke-width:13;animation-duration:1.4s;animation-delay:2.2s"/>
    </g>
   </g>
   <g class=q style="animation-delay:3.0s,3.6s"><g transform="translate(372 40)"><path d="M0 34 c0 -20 16 -34 36 -34 c20 0 36 14 36 32 c0 26 -34 28 -34 52" fill="none" stroke="#E8742F" stroke-width="13" stroke-linecap="round"/><circle cx="38" cy="110" r="9" fill="#E8742F"/></g></g>
   <g class=q style="animation-delay:3.25s,3.9s"><g transform="translate(52 90) scale(.6)"><path d="M0 34 c0 -20 16 -34 36 -34 c20 0 36 14 36 32 c0 26 -34 28 -34 52" fill="none" stroke="#F7F3EC" stroke-width="14" stroke-linecap="round"/><circle cx="38" cy="110" r="10" fill="#F7F3EC"/></g></g>
   <g class=q style="animation-delay:3.5s,4.2s"><g transform="translate(410 270) scale(.45)"><path d="M0 34 c0 -20 16 -34 36 -34 c20 0 36 14 36 32 c0 26 -34 28 -34 52" fill="none" stroke="#F28A4A" stroke-width="16" stroke-linecap="round"/><circle cx="38" cy="110" r="12" fill="#F28A4A"/></g></g>
   <path class=sp d="M110 60 l6 16 l16 6 l-16 6 l-6 16 l-6 -16 l-16 -6 l16 -6z" fill="#fff" style="animation-delay:3.3s"/>
   <path class=sp d="M470 190 l5 12 l12 5 l-12 5 l-5 12 l-5 -12 l-12 -5 l12 -5z" fill="#F7F3EC" style="animation-delay:3.8s"/>
   <path class=sp d="M80 330 l5 12 l12 5 l-12 5 l-5 12 l-5 -12 l-12 -5 l12 -5z" fill="#E8742F" style="animation-delay:4.2s"/>
  </svg>
 """, moon=True),
 page("cream", f"""
  <div class=kicker style="color:#E8742F;font-weight:800">Уже завтра</div>
  <div class=h style="font-size:92px">История<br><span class=o>из первых уст</span></div>
  {img("p_founder", 640, "center 47%")}
  <div class=card>Наш гость — основатель Global Tajweed <b>Жолдас Дуйсенбин</b></div>
  <div class=t style="font-size:36px">Поговорим о его пути и <span class=o>истории появления компании</span></div>
 """),
 page("green", f"""
  <div class=kicker>И это ещё не всё!</div>
  <div class=h style="font-size:100px">VR-очки<br><span class=o>и новые технологии</span></div>
  <div class=cut style="margin-top:46px"><img src="img/c_vr.png" style="width:960px"></div>
  <div class=card style="margin-top:50px">А также узнаем, <b>какие проекты готовит Global Tajweed</b></div>
 """, moon=True),
 page("cream", f"""
  <div class=kicker style="color:#4F6F67;font-weight:800">Особенная часть встречи</div>
  <div class=h style="font-size:84px">Онлайн-презентация книги<br><span class=o>«Украшение<br>чтения Корана»</span></div>
  <div class=cut style="margin-top:40px"><img src="img/c_cover.png" style="height:680px"></div>
 """),
 page("green", f"""<style>
.hl{{display:block;opacity:0;animation:hl .7s cubic-bezier(.2,1.3,.4,1) forwards}}
@keyframes hl{{from{{opacity:0;transform:translateY(70px) scale(.9)}}to{{opacity:1;transform:none}}}}
.info div{{opacity:0;animation:pp .6s cubic-bezier(.3,1.6,.5,1) forwards}}
@keyframes pp{{from{{opacity:0;transform:scale(.5)}}to{{opacity:1;transform:none}}}}
.fu{{opacity:0;animation:fu .6s ease forwards}}
@keyframes fu{{from{{opacity:0;transform:translateY(30px)}}to{{opacity:1;transform:none}}}}
.cta2{{position:relative;background:#E8742F;color:#fff;border-radius:28px;padding:30px 60px;font-family:Oswald;font-weight:700;font-size:84px;letter-spacing:3px;margin-top:26px;opacity:0;animation:pp .5s cubic-bezier(.3,1.6,.5,1) 2.0s forwards,pu 1.6s ease-in-out 4.6s infinite}}
@keyframes pu{{0%,100%{{box-shadow:0 0 0 0 rgba(232,116,47,.55)}}50%{{box-shadow:0 0 0 26px rgba(232,116,47,0)}}}}
.lt{{position:relative;opacity:0;animation:sh 0s linear forwards}}
@keyframes sh{{to{{opacity:1}}}}
.car{{position:absolute;right:-6px;top:12%;height:76%;width:5px;background:#fff;opacity:0;border-radius:3px}}
@keyframes cv{{0%{{opacity:1}}100%{{opacity:1}}}}
@keyframes blk{{0%{{opacity:1}}50%{{opacity:0}}}}
.c0{{position:absolute;left:58px;top:24%;height:52%;width:5px;background:#fff;border-radius:3px;opacity:0;animation:blk .5s steps(1) 2.0s 1}}
.arr{{display:block;margin-top:30px;width:400px;overflow:visible}}
.arr .ln{{fill:none;stroke:#fff;stroke-width:9;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1000;stroke-dashoffset:1000;animation:dr 1s cubic-bezier(.6,0,.3,1) 3.8s forwards}}
.arr .hd{{stroke-dasharray:1000;stroke-dashoffset:1000;animation:dr .4s ease 4.7s forwards}}
@keyframes dr{{to{{stroke-dashoffset:0}}}}
.arr .bob{{animation:bob 1.2s ease-in-out 5.1s infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(18px)}}}}
.moon{{animation:mo 6s ease-in-out infinite alternate}}
@keyframes mo{{to{{transform:translate(-30px,20px)}}}}
</style>
  <div class=h style="font-size:84px"><span class=hl style="animation-delay:.2s">Будем рады</span><span class=hl style="animation-delay:.35s">провести этот вечер</span><span class="hl o" style="animation-delay:.55s">вместе с вами!</span></div>
  <div class=info>
   <div style="animation-delay:1.0s"><small>Дата</small><b>12 декабря</b></div>
   <div style="animation-delay:1.2s"><small>Время</small><b>19:00</b><i>по времени Астаны</i></div>
  </div>
  <div class="t fu" style="font-size:36px;margin-top:50px;animation-delay:1.5s">Чтобы присоединиться к онлайн-встрече,<br>напишите в Direct слово</div>
  <div class=cta2><i class=c0></i><span class=lt style="animation-delay:2.35s">«<i class=car style="animation:cv 0.15s steps(1) 2.35s"></i></span><span class=lt style="animation-delay:2.50s">В<i class=car style="animation:cv 0.15s steps(1) 2.50s"></i></span><span class=lt style="animation-delay:2.65s">С<i class=car style="animation:cv 0.15s steps(1) 2.65s"></i></span><span class=lt style="animation-delay:2.80s">Т<i class=car style="animation:cv 0.15s steps(1) 2.80s"></i></span><span class=lt style="animation-delay:2.95s">Р<i class=car style="animation:cv 0.15s steps(1) 2.95s"></i></span><span class=lt style="animation-delay:3.10s">Е<i class=car style="animation:cv 0.15s steps(1) 3.10s"></i></span><span class=lt style="animation-delay:3.25s">Ч<i class=car style="animation:cv 0.15s steps(1) 3.25s"></i></span><span class=lt style="animation-delay:3.40s">А<i class=car style="animation:cv 0.15s steps(1) 3.40s"></i></span><span class=lt style="animation-delay:3.55s">»<i class=car style="animation:blk 1s steps(1) 3.55s infinite"></i></span></div>
  <svg class=arr viewBox="0 0 300 280"><g class=bob>
   <path class=ln pathLength="1000" d="M210 10 C 300 60 250 140 170 120 C 100 102 110 40 160 60 C 210 82 190 190 150 255"/>
   <path class="ln hd" pathLength="1000" d="M112 222 L 150 258 L 178 214"/>
  </g></svg>
 """, moon=True),
 page("green", f"""<style>
.an{{opacity:0;animation:up .7s cubic-bezier(.2,1.2,.4,1) forwards}}
@keyframes up{{from{{opacity:0;transform:translateY(50px)}}to{{opacity:1;transform:none}}}}
.hl{{display:block;opacity:0;animation:hl .7s cubic-bezier(.2,1.3,.4,1) forwards}}
@keyframes hl{{from{{opacity:0;transform:translateY(70px) scale(.9)}}to{{opacity:1;transform:none}}}}
.tm{{width:900px;background:#F7F3EC;color:#1F2B28;border-radius:30px;padding:26px 30px 24px;margin-top:40px;opacity:0;animation:pp .6s cubic-bezier(.3,1.6,.5,1) 1.0s forwards}}
@keyframes pp{{from{{opacity:0;transform:scale(.5)}}to{{opacity:1;transform:none}}}}
.tm small{{display:block;font-weight:800;font-size:24px;letter-spacing:6px;color:#4F6F67;text-transform:uppercase}}
.tm b{{display:block;font-family:Oswald;font-weight:700;font-size:150px;line-height:1;color:#E8742F;animation:tk 1.6s ease-in-out 2.4s infinite}}
@keyframes tk{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.06)}}}}
.tm i{{display:block;font-style:normal;font-weight:700;font-size:32px}}
.lst{{width:900px;display:flex;flex-direction:column;gap:14px;margin-top:30px}}
.lst div{{background:#65817A;border-radius:22px;padding:20px 30px 20px 86px;text-align:left;font-weight:600;font-size:32px;line-height:1.3;position:relative;opacity:0;animation:sl .6s cubic-bezier(.2,1.4,.4,1) forwards}}
.lst div b{{font-weight:800}}
.lst div:before{{content:"";position:absolute;left:28px;top:50%;width:36px;height:36px;margin-top:-18px;border-radius:50%;background:#E8742F}}
.lst div:after{{content:"";position:absolute;left:39px;top:50%;width:9px;height:17px;margin-top:-12px;border:solid #fff;border-width:0 5px 5px 0;transform:rotate(45deg)}}
@keyframes sl{{from{{opacity:0;transform:translateX(-140px)}}to{{opacity:1;transform:none}}}}
.lk{{position:absolute;left:0;right:0;top:1395px;text-align:center;font-weight:800;font-size:30px;letter-spacing:5px;text-transform:uppercase;color:#F7F3EC;opacity:0;animation:up .6s ease 2.6s forwards}}
.lk svg{{display:block;margin:10px auto 0;width:60px;animation:bb 1.1s ease-in-out 3.2s infinite}}
@keyframes bb{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(16px)}}}}
.moon{{animation:mo 6s ease-in-out infinite alternate}}
@keyframes mo{{to{{transform:translate(-30px,20px)}}}}

.clk .rg{{stroke-dasharray:1000;stroke-dashoffset:0;animation:rg 6s linear 1.2s forwards}}
@keyframes rg{{to{{stroke-dashoffset:930}}}}
.clk .hh{{transform-origin:100px 100px;transform:rotate(210deg);animation:hr 2.2s cubic-bezier(.3,0,.2,1) 1.0s backwards}}
@keyframes hr{{from{{transform:rotate(-30deg)}}to{{transform:rotate(210deg)}}}}
.clk .mh{{transform-origin:100px 100px;animation:mn 2.2s cubic-bezier(.3,0,.2,1) 1.0s backwards}}
@keyframes mn{{from{{transform:rotate(-2880deg)}}to{{transform:rotate(0deg)}}}}
.clk .sh{{transform-origin:100px 100px;animation:sc 60s steps(60) 1.0s infinite}}
@keyframes sc{{to{{transform:rotate(360deg)}}}}
.tm b{{font-size:140px}}
</style>
  <div class="kicker an" style="animation-delay:.1s">Напоминаем!</div>
  <div class=h style="font-size:104px"><span class=hl style="animation-delay:.25s">Уже сегодня</span><span class="hl o" style="animation-delay:.45s">онлайн-встреча</span></div>
  <div class=tm style="display:flex;align-items:center;justify-content:center;gap:40px;text-align:left">
   <svg class=clk viewBox="0 0 200 200" width="210" height="210">
    <circle cx="100" cy="100" r="88" fill="none" stroke="#E6DED0" stroke-width="12"/>
    <circle class=rg cx="100" cy="100" r="88" fill="none" stroke="#E8742F" stroke-width="12" stroke-linecap="round" pathLength="1000" transform="rotate(-90 100 100)"/>
    <circle cx="100" cy="100" r="70" fill="#4F6F67"/>
    <g stroke="#F7F3EC" stroke-width="4" stroke-linecap="round">
     <path d="M100 38 v10"/><path d="M162 100 h-10"/><path d="M100 162 v-10"/><path d="M38 100 h10"/>
    </g>
    <path class=hh d="M100 100 L100 62" stroke="#F7F3EC" stroke-width="8" stroke-linecap="round"/>
    <path class=mh d="M100 100 L100 46" stroke="#F7F3EC" stroke-width="6" stroke-linecap="round"/>
    <path class=sh d="M100 112 L100 44" stroke="#E8742F" stroke-width="3" stroke-linecap="round"/>
    <circle cx="100" cy="100" r="7" fill="#E8742F"/>
   </svg>
   <div><small>Начало</small><b>19:00</b><i>по времени Астаны</i></div>
  </div>
  <div class=lst>
   <div style="animation-delay:1.5s">История Global Tajweed от основателя <b>Жолдаса Дуйсенбина</b></div>
   <div style="animation-delay:1.7s"><b>VR-очки</b> и новые технологии</div>
   <div style="animation-delay:1.9s">Презентация книги <b>«Украшение чтения Корана»</b></div>
  </div>
 """, moon=True, ) .replace('<div class=brand>','<div class=lk>Ссылка на встречу<svg viewBox="0 0 60 60"><path d="M30 6 V50 M12 34 L30 52 L48 34" fill="none" stroke="#E8742F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class=brand>'),
]
for i,h in enumerate(slides,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
