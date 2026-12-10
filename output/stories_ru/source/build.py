import pathlib, asyncio

D = pathlib.Path(__file__).parent
OUT = pathlib.Path("/home/user/Madina/output/stories_ru")
OUT.mkdir(parents=True, exist_ok=True)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;0,900;1,800;1,900&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:Montserrat,sans-serif;position:relative;background:var(--bg);color:var(--ink)}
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
 # 1 — тизер
 page("green", f"""
  <div class=kicker>Ассаляму алейкум! Как вы?</div>
  <div class=h style="font-size:100px">У нас для вас<br><span class=o>3 хорошие<br>новости</span></div>
  {img("teacher", 470, "center 30%")}
  <div class=arrow>- - - - - - - - - - - - &gt;</div>
  <div class=t style="margin-top:26px">Самую сильную расскажу <span class=o>в конце</span></div>
 """, moon=True),
 # 2 — новость 1
 page("cream", f"""
  <div class=h style="font-size:96px">Новость №1<br><span class=o>−30% на все книги</span></div>
  {img("stack", 450, "center 55%")}
  <div class=card>В честь <b>Дня Независимости 16 декабря</b> — скидка <span class=o style="color:#F7B183">30%</span> на все наши книги</div>
  <div class=t style="font-size:36px">Сколько книг взять — ограничений нет.<br>Себе и в подарок <span class=o>по выгодной цене</span></div>
 """),
 # 3 — новость 2
 page("cream", f"""
  <div class=h style="font-size:96px">Новость №2<br><span class=o>Бестселлер снова<br>в наличии</span></div>
  {img("cover", 430, "center 45%")}
  <div class=card>«Иллюстрированный таджвид | Көрнекі тәжуид» закончился — <b>мы его переиздали</b></div>
  <div class=t style="font-size:35px">Ждали русскую версию? Тираж ограничен —<br>успейте <span class=o>со скидкой −30% до 16 декабря</span></div>
 """),
 # 4 — тизер главной новости
 page("green", f"""
  <div class=kicker>А теперь — самое важное</div>
  <div class=h style="font-size:112px">Главная <span class=o>новость</span></div>
  <div class=t style="margin-top:14px;font-size:38px">которую мы долго готовили</div>
  {img("teaser", 460, "center 40%")}
  <div class=t style="font-size:38px">Очень ответственный и по-настоящему исторический момент для нас</div>
  <div class=t style="font-size:36px;margin-top:22px">Угадаете, что это? <span class=o>Подсказка уже на фото</span></div>
 """, moon=True),
 # 5 — новость 3
 page("cream", f"""
  <div class=h style="font-size:96px">Новость №3<br><span class=o>У нас вышла<br>новая книга</span></div>
  {img("newbook", 560, "center 62%")}
  <div class=card>«Украшение чтения Корана» — <b>главная новость</b> нашей компании</div>
 """),
 # 6 — скидка на новую книгу
 page("green", f"""
  <div class=kicker>И на эту книгу тоже</div>
  <div class=h style="font-size:130px"><span class=o>скидка −30%</span></div>
  {img("pages", 600, "center 55%")}
  <div class=t style="font-size:38px">Книга для тех, кто хочет, чтобы чтение Корана было <span class=o>красивым</span></div>
  <div class=t style="font-size:36px;margin-top:22px">Предзаказ — пишите менеджеру</div>
 """),
]

for i,h in enumerate(slides,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
