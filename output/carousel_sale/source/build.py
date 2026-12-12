import pathlib
D=pathlib.Path(__file__).parent
src=(D/"../carousel/build.py").read_text()
css=src[src.index('CSS="""')+7:src.index('"""\nN=6')]
css+="""
.wrap{top:150px;bottom:150px;left:72px;right:72px;justify-content:flex-start;text-align:left;align-items:stretch}
.h{text-align:center}
.sub{font-weight:700;font-size:32px;color:#E8742F;text-align:center;margin-top:8px}
.green .sub{color:#F28A4A}
.meta{text-align:center;font-weight:600;font-size:28px;line-height:1.35;margin-top:14px;opacity:.85}
.meta b{color:#E8742F;font-weight:800}.green .meta b{color:#F28A4A}
.row{display:flex;gap:46px;align-items:center;margin-top:36px}
.pic{flex:0 0 auto;display:flex;justify-content:center;align-items:center}
.pic img{display:block;filter:drop-shadow(0 16px 22px rgba(0,0,0,.25))}
.col{flex:1;display:flex;flex-direction:column;gap:28px}
.lab{font-weight:800;font-size:21px;letter-spacing:4px;text-transform:uppercase;color:#E8742F;margin-bottom:6px}
.green .lab{color:#F28A4A}
.p{font-weight:500;font-size:28px;line-height:1.42}
.p b{font-weight:700}
.ul{list-style:none;display:flex;flex-direction:column;gap:8px}
.ul li{font-weight:600;font-size:27px;line-height:1.3;padding-left:24px;position:relative}
.ul li:before{content:"";position:absolute;left:0;top:11px;width:10px;height:10px;border-radius:50%;background:#E8742F}
.note{margin-top:36px;background:#fff;border-left:6px solid #E8742F;border-radius:18px;padding:24px 30px;font-weight:600;font-size:28px;line-height:1.4}
.green .note{background:#65817A}
.price{margin-top:auto;display:flex;justify-content:center;align-items:center;gap:26px;padding-top:24px}
.old{font-family:Oswald;font-weight:600;font-size:44px;color:var(--brand);text-decoration:line-through;text-decoration-color:#E8742F;text-decoration-thickness:4px}
.new{font-family:Oswald;font-weight:700;font-size:60px;background:#E8742F;color:#fff;border-radius:22px;padding:4px 32px}
.grid{margin-top:auto;margin-bottom:auto;display:flex;flex-direction:column;gap:40px;align-items:center}
.grid div{display:flex;gap:44px;align-items:flex-end;justify-content:center}
.grid img{display:block;filter:drop-shadow(0 16px 22px rgba(31,43,40,.25))}
.chips{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;margin-top:36px}
.chips span{background:#fff;border:2.5px solid #4F6F67;border-radius:40px;padding:12px 26px;font-weight:700;font-size:28px}
"""
N=7
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>0{i} / 0{N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
I="sh/"
def price(o,n): return f'<div class=price><span class=old>{o} ₸</span><span class=new>{n} ₸</span></div>'
S=[
page(1,"cream",f"""
 <div class=kick style="text-align:center;margin-bottom:14px">16 декабря · День Независимости</div>
 <div class=h style="font-size:100px">Скидка <span class=o>30%</span><br>на все книги</div>
 <div class=meta style="font-size:28px">Акция действует до 16 декабря включительно</div>
 <div class=grid>
  <div><img src={I}c_illus.png style="width:205px"><img src={I}c_cover.png style="width:225px"><img src={I}c_juz.png style="width:300px"></div>
  <div><img src={I}c_arabic.png style="width:420px"><img src={I}c_kids.png style="width:360px"></div>
 </div>
"""),
page(2,"green",f"""
 <div class=h style="font-size:74px">Иллюстрированный таджвид</div>
 <div class=meta><b>Автор:</b> шейх Айман Сувейд</div>
 <div class=row>
  <div class=pic><img src={I}c_illus.png style="width:360px"></div>
  <div class=col>
   <div><div class=lab>Для кого</div><div class=p>Для изучающих и преподавателей таджвида, а также для всех, кто стремится совершенствовать своё чтение Корана</div></div>
   <div><div class=lab>Описание</div><div class=p>Системное изложение правил таджвида, наглядные иллюстрации махраджей букв, подробные схемы и аудиопримеры по QR-кодам</div></div>
  </div>
 </div>
 <div class=note>Помогает не просто запоминать правила, а глубже понимать их и правильно применять при чтении Корана</div>
 {price("20 000","14 000")}
""",moon=True),
page(3,"cream",f"""
 <div class=h style="font-size:80px">Хильят ат-тилява</div>
 <div class=sub>«Украшение чтения Корана»</div>
 <div class=meta><b>Автор:</b> доктор Рехаб Мухаммад Муфид Шакаки,<br>под руководством шейха Аймана Сувейда</div>
 <div class=row style="margin-top:28px">
  <div class=pic><img src={I}c_cover.png style="width:360px"></div>
  <div class=col>
   <div><div class=lab>Для кого</div><div class=p>Для преподавателей и учеников, желающих углубить знания в области таджвида и наук Корана</div></div>
   <div><div class=lab>Описание</div><div class=p>Ценный труд, который всесторонне раскрывает правила таджвида, тонкости чтения и науки Корана. Содержит <b>ответы более чем на 80 вопросов</b>, связанных с Кораном</div></div>
  </div>
 </div>
 <div class=note>Помогает углубить теоретические знания и совершенствовать искусство правильного и прекрасного чтения Корана</div>
 {price("15 000","10 500")}
"""),
page(4,"green",f"""
 <div class=h style="font-size:80px">Джуз Амма</div>
 <div class=meta><b>Комплектация:</b> 1 учебник и 3 рабочие тетради</div>
 <div class=row>
  <div class=pic style="background:#F7F3EC;border-radius:30px;padding:30px 24px;box-shadow:0 14px 30px rgba(0,0,0,.18)"><img src={I}c_juz.png style="width:380px;filter:drop-shadow(0 10px 14px rgba(31,43,40,.25))"></div>
  <div class=col>
   <div><div class=lab>Для кого</div><div class=p>Для тех, кто хочет выучить 30‑й&nbsp;джуз Корана и совершенствовать своё чтение</div></div>
   <div><div class=lab>Описание</div><div class=p>Комплект для последовательного заучивания сур с цветовым выделением правил таджвида, аудио правильного чтения по QR-кодам и прописями для написания аятов</div></div>
  </div>
 </div>
 <div class=note>Объединяет слуховую, зрительную и моторную память — аяты запоминаются легче, а изученное закрепляется</div>
 {price("16 000","11 200")}
""",moon=True),
page(5,"cream",f"""
 <div class=h style="font-size:80px">Детский таджвид</div>
 <div class=meta><b>Для кого:</b> для детей от 4 до 11 лет</div>
 <div class=row style="margin-top:26px;align-items:flex-start">
  <div class=pic style="flex-direction:column;gap:22px"><img src={I}c_kids.png style="width:400px">
   <div class=p style="width:400px;font-size:25px">Игровой набор: ребёнок изучает арабские буквы, их произношение, правила таджвида и постепенно переходит к чтению и заучиванию сур</div></div>
  <div class=col>
   <div><div class=lab>Комплектация</div><ul class=ul>
    <li>14 двусторонних карточек с 28 арабскими буквами</li><li>маркер и пластилин</li><li>карточки-роллеры с правилами таджвида</li>
    <li>рабочая тетрадь</li><li>12 коротких сур Корана</li><li>QR-коды с аудио правильного произношения</li></ul></div>
  </div>
 </div>
 <div class=note style="margin-top:26px">Письмо, лепка, аудирование и игровые задания развивают внимание, память и интерес к изучению Корана</div>
 {price("15 000","10 500")}
"""),
page(6,"green",f"""
 <div class=h style="font-size:70px">Набор по арабскому языку</div>
 <div class=meta>Для начинающих с нуля и тех, кто хочет углубить знания<br>и понимать Коран без перевода</div>
 <div class=row style="margin-top:28px">
  <div class=pic><img src={I}c_arabic.png style="width:450px"></div>
  <div class=col>
   <div><div class=lab>Комплектация</div><ul class=ul><li>10 обучающих книг</li><li>200 видеоуроков по 10–15 минут</li><li>бессрочный доступ ко всем материалам</li></ul></div>
  </div>
 </div>
 <div class=p style="margin-top:28px;text-align:center">Комплексная программа от начального до продвинутого уровня: чтение, понимание арабских текстов и разговорная речь</div>
 <div class=note style="margin-top:22px">Словарный запас — до <b>2500–3000 слов</b> и понимание текста Корана на <b>75–80%</b></div>
 {price("55 000","38 500")}
""",moon=True),
page(7,"cream",f"""
 <div style="margin:auto 0;text-align:center">
  <div class=kick>До 16 декабря · −30%</div>
  <div class=h style="font-size:84px">Хотите приобрести<br>книгу <span class=o>со скидкой?</span></div>
  <div class=t style="font-size:34px;margin-top:30px">Напишите её название в комментариях —<br>мы свяжемся с вами и всё расскажем</div>
  <div class=chips><span>Иллюстрированный таджвид</span><span>Хильят ат-тилява</span><span>Джуз Амма</span><span>Детский таджвид</span><span>Арабский язык</span></div>
  <div class=cta style="display:inline-block;font-size:52px;margin-top:40px">Пишите в комментариях ↓</div>
 </div>
"""),
]
for f in D.glob("c*.html"): f.unlink()
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
