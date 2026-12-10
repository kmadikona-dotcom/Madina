import pathlib, asyncio

D = pathlib.Path(__file__).parent
OUT = pathlib.Path("/home/user/Madina/output/stories_ru")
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
  <div class=ar>السَّلَامُ عَلَيْكُمْ</div>
  <div class=kicker>Как у вас дела?</div>
  <div class=h style="font-size:84px">У нас для вас сразу<br><span class=o>три прекрасные новости!</span></div>
  {img("p_man2", 520, "center 20%")}
  <div class=t style="margin-top:30px;font-size:38px">А самую неожиданную и долгожданную мы оставили <span class=o>напоследок</span></div>
 """, moon=True),
 page("cream", f"""
  <div class=h style="font-size:96px">Первая новость<br><span class=o>−30% на все книги</span></div>
  <div class=cut style="height:600px;position:relative;display:block">
   <img src="img/c_arabic.png" style="position:absolute;left:40px;top:0;height:380px">
   <img src="img/c_juz.png" style="position:absolute;right:40px;top:20px;height:330px">
   <img src="img/c_kids.png" style="position:absolute;left:50%;transform:translateX(-50%);bottom:0;height:270px">
  </div>
  <div class=card>В честь <b>Дня независимости Казахстана</b> дарим вам скидку <span class=o style="color:#F7B183">30%</span> на ВСЕ наши книги 😍</div>
  <div class=t style="font-size:38px">Акция действует <span class=o>до&nbsp;16&nbsp;декабря включительно</span></div>
 """),
 page("cream", f"""
  <div class=h style="font-size:92px">Вторая новость<br><span class=o>Бестселлер снова<br>в наличии!</span></div>
  <div class=cut style="height:470px"><img src="img/c_illus.png" style="height:470px"></div>
  <div class=card style="font-size:35px"><b>«Иллюстрированный таджвид»</b> — книга шейха доктора Аймана Рушди Сувейда, которую многие из вас так долго ждали</div>
  <div class=t style="font-size:35px">Количество ограничено — <b>всего 2&nbsp;000 экземпляров.</b><br>До&nbsp;16&nbsp;декабря — <span class=o>со скидкой 30%!</span></div>
 """),
 page("green", f"""
  <div class=kicker>А теперь —</div>
  <div class=h style="font-size:108px">наша <span class=o>главная</span><br>новость</div>
  <div class=t style="margin-top:12px;font-size:38px">к которой мы так долго готовились…</div>
  {img("p_blur", 420, "center 55%")}
  <div class=t style="font-size:37px">Для нашей команды это по-настоящему исторический и волнительный момент!</div>
  <div class=t style="font-size:36px;margin-top:22px">Как думаете, что мы для вас подготовили?<br><span class=o>Подсказка: это связано с книгой</span> 👀</div>
 """, moon=True),
 page("cream", f"""
  <div class=kicker style="color:#4F6F67;font-weight:800">Альхамдулиллях!</div>
  <div class=h style="font-size:84px">Третья новость<br><span class=o>Вышла новая книга</span></div>
  {img("p_book", 380, "center 50%")}
  <div class=card style="font-size:32px;padding:30px 42px"><b>«Хильят ат-тилява»</b> («Украшение чтения Корана») — ценный труд, который позволит глубже познать тонкости искусства прекрасного чтения Корана</div>
  <div class=card style="font-size:32px;padding:30px 42px">Не просто книга по таджвиду: она <b>глубоко и всесторонне</b> охватывает таджвид и науки Корана. Внутри — ответы <span class=o style="color:#F7B183">более чем на 80&nbsp;вопросов</span> о Коране</div>
 """),
 page("green", f"""
  <div class=h style="font-size:96px">Станьте одним<br>из первых<br><span class=o>обладателей книги</span></div>
  <div class=cut style="height:380px"><img src="img/c_cover.png" style="height:360px"><img src="img/c_spread.png" style="height:380px"></div>
  <div class=t style="font-size:40px">Тираж — <span class=o>всего 2&nbsp;000 экземпляров</span></div>
  <div class=t style="font-size:35px;margin-top:22px">Пусть эта книга станет ещё одним шагом на вашем пути к глубокому познанию Корана и совершенствованию его чтения</div>
 """),
]

for i,h in enumerate(slides,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
