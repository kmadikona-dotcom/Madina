import pathlib,re
D=pathlib.Path(__file__).parent
src=(D/"../sale/build.py").read_text()
css=src[src.index('css=src[')]
base=(D/"../carousel/build.py").read_text()
css=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
css=css.replace("height:1350px","height:1920px")
css+="""
.top{top:110px}
.wrap{top:230px;bottom:270px;left:80px;right:80px;justify-content:flex-start;align-items:stretch;text-align:left}
.foot{bottom:90px}
.h{text-align:center}
.sub{font-weight:700;font-size:38px;color:#E8742F;text-align:center;margin-top:10px}
.green .sub{color:#F28A4A}
.meta{text-align:center;font-weight:600;font-size:32px;line-height:1.38;margin-top:16px;opacity:.88}
.meta b{color:#E8742F;font-weight:800}.green .meta b{color:#F28A4A}
.pic{display:flex;justify-content:center;margin:34px 0 30px}
.pic img{display:block;filter:drop-shadow(0 18px 26px rgba(0,0,0,.25))}
.lab{font-weight:800;font-size:24px;letter-spacing:5px;text-transform:uppercase;color:#E8742F;margin-bottom:8px}
.green .lab{color:#F28A4A}
.blk{margin-bottom:22px}
.p{font-weight:500;font-size:30px;line-height:1.42}.p b{font-weight:700}
.ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:12px 30px}
.ul li{font-weight:600;font-size:29px;line-height:1.3;padding-left:26px;position:relative}
.ul li:before{content:"";position:absolute;left:0;top:13px;width:11px;height:11px;border-radius:50%;background:#E8742F}
.note{background:#fff;border-left:7px solid #E8742F;border-radius:20px;padding:24px 32px;font-weight:600;font-size:29px;line-height:1.38}
.green .note{background:#65817A}
.price{margin-top:auto;padding-top:24px;display:flex;justify-content:center;align-items:center;gap:30px}
.old{font-family:Oswald;font-weight:600;font-size:54px;color:var(--brand);text-decoration:line-through;text-decoration-color:#E8742F;text-decoration-thickness:5px}
.new{font-family:Oswald;font-weight:700;font-size:76px;background:#E8742F;color:#fff;border-radius:26px;padding:4px 40px}
.days{display:flex;justify-content:center;align-items:center;gap:30px;margin:40px 0 10px}
.days .n{font-family:Oswald;font-weight:700;font-size:250px;line-height:.9;color:#E8742F}
.days .w{font-family:Oswald;font-weight:700;font-size:84px;line-height:1;text-transform:uppercase;text-align:left}
.grid{display:flex;flex-direction:column;gap:44px;align-items:center;margin-top:auto;margin-bottom:auto}
.grid div{display:flex;gap:44px;align-items:flex-end;justify-content:center}
.grid img{display:block;filter:drop-shadow(0 16px 22px rgba(31,43,40,.25))}
.chips{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;margin-top:36px}
.chips span{background:#fff;color:#1F2B28;border:2.5px solid #4F6F67;border-radius:40px;padding:12px 26px;font-weight:700;font-size:30px}
.link{margin-top:auto;border:4px dashed #8CA19C;border-radius:30px;height:220px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:28px;letter-spacing:4px;text-transform:uppercase;color:#8CA19C}
.arrow{display:block;margin:20px auto 18px;width:90px;animation:none}
"""
def page(theme,body,moon=False):
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body class={theme}>{'<div class=moon style="top:220px"></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=wrap>{body}</div>
<div class=foot><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
I="sh/"
def price(o,n): return f'<div class=price><span class=old>{o} ₸</span><span class=new>{n} ₸</span></div>'
def blk(l,t): return f'<div class=blk><div class=lab>{l}</div><div class=p>{t}</div></div>'
S=[
page("cream",f"""
 <div class=kick style="text-align:center">Акция −30% на все книги</div>
 <div class=h style="font-size:96px">До конца акции<br>осталось всего</div>
 <div class=days style="margin:30px 0 6px"><span class=n>2</span><span class=w>дня</span></div>
 <div class=meta style="font-size:36px;opacity:1">Скидка 30% действует<br>до 16 декабря включительно</div>
 <div class=grid style="margin-top:50px;margin-bottom:0;gap:34px">
  <div><img src={I}c_illus.png style="width:185px"><img src={I}c_cover.png style="width:205px"><img src={I}c_juz.png style="width:265px"></div>
  <div><img src={I}c_arabic.png style="width:380px"><img src={I}c_kids.png style="width:325px"></div>
 </div>
 <div class=t style="text-align:center;font-size:34px;margin-top:auto;padding-top:24px;color:#555D59">Смотрите дальше и выбирайте свою книгу →</div>
"""),
page("green",f"""
 <div class=h style="font-size:92px">Хильят ат-тилява</div>
 <div class=sub>«Украшение чтения Корана»</div>
 <div class=meta><b>Автор:</b> доктор Рехаб Мухаммад Муфид Шакаки,<br>под руководством шейха Аймана Сувейда</div>
 <div class=pic><img src={I}c_cover.png style="height:450px"></div>
 {blk("Для кого","Для преподавателей и учеников, желающих углубить знания в области таджвида и наук Корана")}
 {blk("Описание","Всесторонне раскрывает правила таджвида, тонкости чтения и науки Корана. Содержит <b>ответы более чем на 80 вопросов</b>, связанных с Кораном")}
 <div class=note>Помогает углубить теоретические знания и совершенствовать искусство прекрасного чтения Корана</div>
 {price("15 000","10 500")}
""",moon=True),
page("cream",f"""
 <div class=h style="font-size:96px">Джуз Амма</div>
 <div class=meta><b>Комплектация:</b> 1 учебник и 3 рабочие тетради</div>
 <div class=pic><img src={I}c_juz.png style="height:470px"></div>
 {blk("Для кого","Для тех, кто хочет выучить 30‑й&nbsp;джуз Корана и совершенствовать своё чтение")}
 {blk("Описание","Комплект для последовательного заучивания сур с цветовым выделением правил таджвида, аудио правильного чтения по QR-кодам и прописями для написания аятов")}
 <div class=note>Объединяет слуховую, зрительную и моторную память — аяты запоминаются легче</div>
 {price("16 000","11 200")}
"""),
page("green",f"""
 <div class=h style="font-size:96px">Детский таджвид</div>
 <div class=meta><b>Для кого:</b> для детей от 4 до 11 лет</div>
 <div class=pic><img src={I}c_kids.png style="width:540px"></div>
 <div class=blk><div class=lab>Комплектация</div><ul class=ul>
  <li>14 двусторонних карточек с 28 буквами</li><li>маркер и пластилин</li><li>карточки-роллеры с правилами таджвида</li>
  <li>рабочая тетрадь</li><li>12 коротких сур Корана</li><li>QR-коды с аудио произношения</li></ul></div>
 {blk("Описание","Игровой набор: ребёнок изучает арабские буквы, их произношение и правила таджвида, постепенно переходя к чтению и заучиванию сур")}
 <div class=note>Письмо, лепка, аудирование и игры развивают внимание, память и интерес к Корану</div>
 {price("15 000","10 500")}
""",moon=True),
page("cream",f"""
 <div class=h style="font-size:88px">Иллюстрированный<br>таджвид</div>
 <div class=meta><b>Автор:</b> шейх Айман Сувейд</div>
 <div class=pic><img src={I}c_illus.png style="height:410px"></div>
 {blk("Для кого","Для изучающих и преподавателей таджвида, а также для всех, кто стремится совершенствовать своё чтение Корана")}
 {blk("Описание","Системное изложение правил таджвида, наглядные иллюстрации махраджей букв, подробные схемы и аудиопримеры по QR-кодам")}
 <div class=note>Помогает не просто запоминать правила, а глубже понимать их и правильно применять при чтении Корана</div>
 {price("20 000","14 000")}
"""),
page("green",f"""
 <div class=h style="font-size:84px">Набор по арабскому<br>языку</div>
 <div class=meta>Для начинающих с нуля и тех, кто хочет<br>понимать Коран без перевода</div>
 <div class=pic><img src={I}c_arabic.png style="width:540px"></div>
 <div class=blk><div class=lab>Комплектация</div><ul class=ul style="grid-template-columns:1fr"><li>10 обучающих книг</li><li>200 видеоуроков по 10–15 минут</li><li>бессрочный доступ ко всем материалам</li></ul></div>
 {blk("Описание","Программа от начального до продвинутого уровня: чтение, понимание арабских текстов и разговорная речь")}
 <div class=note>Словарный запас — до <b>2500–3000 слов</b> и понимание текста Корана на <b>75–80%</b></div>
 {price("55 000","38 500")}
""",moon=True),
page("cream",f"""
 <div style="text-align:center;margin-top:60px">
  <div class=kick>Осталось 2 дня · до 16 декабря</div>
  <div class=h style="font-size:104px">Успейте<br>приобрести<br>книги <span class=o>со скидкой −30%</span></div>
  <div class=t style="font-size:38px;margin-top:40px;">Переходите по ссылке и оформляйте заказ,<br>пока действует акция</div>
  <div class=chips><span>Иллюстрированный таджвид</span><span>Хильят ат-тилява</span><span>Джуз Амма</span><span>Детский таджвид</span><span>Арабский язык</span></div>
 </div>
 <svg class=arrow viewBox="0 0 90 120" style="margin-top:auto"><path d="M45 6 V100 M14 72 L45 106 L76 72" fill=none stroke="#F28A4A" stroke-width=10 stroke-linecap=round stroke-linejoin=round /></svg>
 <div class=link style="margin-top:0">место для ссылки</div>
"""),
]
for f in D.glob("s*.html"): f.unlink()
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
