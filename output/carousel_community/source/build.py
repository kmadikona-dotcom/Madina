import pathlib
D=pathlib.Path(__file__).parent
svg=(D/"girl.svg").read_text().replace("<svg ",'<svg style="display:block;width:1080px;height:560px;margin-top:-35px" ',1)
CSS="""
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;0,900;1,700&family=Noto+Color+Emoji&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Montserrat,'Noto Color Emoji',sans-serif;position:relative;background:var(--bg);color:var(--ink)}
.cream{--bg:#F7F3EC;--ink:#1F2B28;--line:#ACADA7;--badge:#4F6F67;--brand:#555D59;--dot:#D6D1C6;--dotOn:#4F6F67}
.green{--bg:#4F6F67;--ink:#FFFFFF;--line:#8CA19C;--badge:#67837C;--brand:#D3DBD9;--dot:#7E9690;--dotOn:#FFFFFF}
.top{position:absolute;top:70px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:26px}
.top i{display:block;width:140px;height:3px;background:var(--line)}
.badge{background:var(--badge);color:#fff;font-weight:700;font-size:28px;padding:9px 24px;border-radius:10px}
.num{position:absolute;top:80px;right:60px;font-weight:700;font-size:24px;letter-spacing:3px;color:var(--brand)}
.foot{position:absolute;bottom:56px;left:0;right:0;text-align:center}
.dots{display:flex;gap:12px;justify-content:center;margin-bottom:22px}
.dots b{width:12px;height:12px;border-radius:50%;background:var(--dot)}.dots b.on{background:var(--dotOn);width:34px;border-radius:6px}
.brand{font-weight:800;font-size:24px;letter-spacing:9px;color:var(--brand)}
.wrap{position:absolute;top:190px;left:90px;right:90px;bottom:170px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
.kick{font-weight:800;font-size:24px;letter-spacing:8px;color:#E8742F;text-transform:uppercase;margin-bottom:26px}
.h{font-family:Oswald,sans-serif;font-weight:700;text-transform:uppercase;line-height:1.05;letter-spacing:1px}
.o{color:#E8742F}.green .o{color:#F28A4A}
.t{font-weight:600;font-size:38px;line-height:1.4}
.t b{font-weight:800}
.card{width:900px;background:#4F6F67;color:#fff;border-radius:28px;padding:38px 48px;text-align:left;font-weight:600;font-size:36px;line-height:1.4}
.green .card{background:#65817A}
.list{list-style:none;width:900px;text-align:left;display:flex;flex-direction:column;gap:18px;margin-top:30px}
.list li{background:var(--li);border-radius:22px;padding:24px 30px 24px 92px;position:relative;font-weight:700;font-size:34px;line-height:1.3}
.cream .list li{--li:#fff;box-shadow:0 8px 22px rgba(31,43,40,.06)}
.green .list li{--li:#65817A}
.list li:before{content:attr(data-n);position:absolute;left:28px;top:50%;transform:translateY(-50%);width:44px;height:44px;border-radius:50%;background:#E8742F;color:#fff;font-family:Oswald;font-size:24px;display:flex;align-items:center;justify-content:center}
.moon{position:absolute;width:460px;height:460px;border-radius:50%;background:#65817A;top:140px;right:-250px}
.moon:after{content:"";position:absolute;width:460px;height:460px;border-radius:50%;background:#4F6F67;top:-36px;left:110px}
.quote{display:grid;grid-template-columns:auto auto 1fr;column-gap:22px;row-gap:6px;align-items:baseline;text-align:left}
.quote .m{font-family:Oswald;font-weight:700;font-size:84px;text-transform:uppercase;color:#E8742F;text-align:right;line-height:1.1}
.quote .d{font-weight:600;font-size:40px;color:#ACADA7}
.quote .w{font-weight:700;font-size:44px}
.rule{width:80px;height:4px;background:#E8742F;border-radius:2px;margin:30px auto}
.pill{display:inline-block;border:2.5px solid #E8742F;color:#E8742F;border-radius:40px;padding:10px 26px;font-weight:800;font-size:21px;letter-spacing:4px;margin-top:22px}
.cta{background:#E8742F;color:#fff;border-radius:26px;padding:30px 40px;font-family:Oswald;font-weight:700;font-size:64px;letter-spacing:2px;margin-top:34px}
"""
N=6
def page(i,theme,body,moon=False,extra=""):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}{extra}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>0{i} / 0{N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""

slides=[
 page(1,"cream","", extra='''<img src="girl3.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover;transform:translateY(130px);mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 16%)">
  <div style="position:absolute;left:0;right:0;bottom:0;height:230px;background:linear-gradient(to bottom,rgba(247,243,236,0),rgba(247,243,236,.92) 60%)"></div>
  <div style="position:absolute;left:0;right:0;top:138px;display:flex;justify-content:center">
   <div style="background:rgba(247,243,236,.9);border-radius:32px;padding:26px 46px 24px;box-shadow:0 16px 40px rgba(31,43,40,.10);border-top:6px solid #E8742F">
    <div class=quote style="column-gap:20px;row-gap:4px">
     <div class=m style="font-size:80px">Раджаб</div><div class=d style="font-size:40px">—</div><div class=w style="font-size:42px">месяц посева</div>
     <div class=m style="font-size:80px">Шаабан</div><div class=d style="font-size:40px">—</div><div class=w style="font-size:42px">месяц полива</div>
     <div class=m style="font-size:80px">Рамадан</div><div class=d style="font-size:40px">—</div><div class=w style="font-size:42px">месяц урожая</div>
    </div>
   </div>
  </div>'''),
 page(2,"green",f"""
  <div class=kick style="color:#F28A4A">Дорогая сестра</div>
  <div class=h style="font-size:92px">Правильное окружение<br>влияет на наш иман<br><span class=o>гораздо сильнее,<br>чем мы думаем…</span></div>
  <div class=t style="margin-top:46px;font-size:34px;color:#D3DBD9">Листайте →</div>
 """, moon=True),
 page(3,"cream",f"""
  <div class=h style="font-size:76px">Как важно иметь рядом<br><span class=o>сестёр, которые</span></div>
  <ul class=list>
   <li data-n=1>разделяют твои ценности</li>
   <li data-n=2>напоминают об Аллахе</li>
   <li data-n=3>вдохновляют на благие дела</li>
   <li data-n=4>поддерживают на пути к знаниям</li>
  </ul>
 """),
 page(4,"cream",f"""
  <div class=h style="font-size:76px">Именно поэтому<br>мы создали<br><span class=o>женское пространство</span></div>
  <div class=card style="margin-top:40px">где каждая сестра может <b>духовно расти</b>, <b>получать знания</b> и <b>чувствовать поддержку</b></div>
 """),
 page(5,"green",f"""
  <div class=h style="font-size:84px">Вместе <span class=o>мы</span></div>
  <ul class=list>
   <li data-n=1>читаем Коран</li>
   <li data-n=2>работаем над ошибками в чтении</li>
   <li data-n=3>изучаем адаб</li>
   <li data-n=4>делимся полезными знаниями</li>
   <li data-n=5>вдохновляем друг друга становиться лучше ради Аллаха</li>
  </ul>
 """, moon=True),
 page(6,"cream",f"""
  <div class=t style="font-size:34px;line-height:1.45">Если ты ищешь окружение единомышленниц, сестёр, с которыми можно вместе <b>укреплять иман</b>, стремиться к знаниям и становиться ближе к Аллаху, —</div>
  <div class=h style="font-size:72px;margin-top:34px">мы будем рады<br>видеть тебя в нашем<br><span class=o>женском коммьюнити</span></div>
  <div class=t style="font-size:34px;margin-top:40px">Напиши в комментариях, чтобы присоединиться 💛</div>
  <div class=cta>«КОММЬЮНИТИ»</div>
 """),
]
for i,h in enumerate(slides,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
