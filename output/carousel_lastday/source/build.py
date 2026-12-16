import pathlib,sys
D=pathlib.Path(__file__).parent
sys.path.insert(0,str(D/"../kz")); from parts import MOT
base=(D/"../carousel/build.py").read_text()
css=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
css+="""
.wrap{top:160px;bottom:150px;justify-content:flex-start}
.tag{display:inline-flex;align-items:center;gap:12px;background:#E8742F;color:#fff;font-weight:800;font-size:24px;letter-spacing:4px;text-transform:uppercase;border-radius:40px;padding:10px 26px}
.meta{font-weight:600;font-size:32px;max-width:880px;margin-left:auto;margin-right:auto;line-height:1.38;margin-top:16px;opacity:.88}
.pic{flex:1;display:flex;align-items:center;justify-content:center;min-height:0;margin:24px 0}
.pic img{display:block;max-height:100%;max-width:760px;filter:drop-shadow(0 18px 26px rgba(0,0,0,.25))}
.price{display:flex;justify-content:center;align-items:center;gap:28px}
.old{font-family:Oswald;font-weight:600;font-size:50px;color:var(--brand);text-decoration:line-through;text-decoration-color:#E8742F;text-decoration-thickness:4px}
.new{font-family:Oswald;font-weight:700;font-size:72px;background:#E8742F;color:#fff;border-radius:24px;padding:4px 36px}
.grid{display:flex;flex-direction:column;gap:30px;align-items:center;margin-top:auto;margin-bottom:auto}
.grid div{display:flex;gap:40px;align-items:flex-end;justify-content:center}
.grid img{display:block;filter:drop-shadow(0 16px 22px rgba(31,43,40,.25))}
.chips{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;margin-top:36px}
.chips span{background:#fff;color:#1F2B28;border:2.5px solid #4F6F67;border-radius:40px;padding:12px 26px;font-weight:700;font-size:28px}
.orn{display:flex;justify-content:center;gap:14px;margin:6px 0 14px}
"""
N=7
orn=f'<div class=orn>'+''.join(f'<svg viewBox="0 0 120 120" width=46 height=46 style="transform:rotate(180deg)">{MOT.replace("#FEC50C","#E8742F")}</svg>' for _ in range(3))+'</div>'
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>0{i} / 0{N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
I="sh/"
def book(i,theme,title,meta,img,o,n,size="font-size:84px"):
    return page(i,theme,f"""
 <div><span class=tag>Последний день · −30%</span></div>
 <div class=h style="{size};margin-top:26px">{title}</div>
 <div class=meta>{meta}</div>
 <div class=pic><img src={I}{img}></div>
 <div class=price><span class=old>{o} ₸</span><span class=new>{n} ₸</span></div>
""",moon=theme=="green")
S=[
page(1,"cream",f"""
 {orn}
 <div class=kick style="margin-bottom:14px">16 декабря · День Независимости</div>
 <div class=h style="font-size:104px">Последний день<br>скидки <span class=o>30%</span></div>
 <div class=meta>В честь Дня Независимости — скидка на все книги<br>действует только сегодня</div>
 <div class=grid>
  <div><img src={I}c_illus.png style="width:180px"><img src={I}c_cover.png style="width:198px"><img src={I}c_juz.png style="width:262px"></div>
  <div><img src={I}c_arabic.png style="width:370px"><img src={I}c_kids.png style="width:320px"></div>
 </div>
"""),
book(2,"green","Хильят ат-тилява","«Украшение чтения Корана» — для учеников и преподавателей, желающих углубить знания таджвида","c_cover.png","15 000","10 500"),
book(3,"cream","Джуз Амма","Учебник и 3 рабочие тетради для заучивания 30-го джуза Корана","c_juz.png","16 000","11 200"),
book(4,"green","Детский таджвид","Игровой набор для детей от 4 до 11 лет: буквы, произношение и первые суры","c_kids.png","15 000","10 500"),
book(5,"cream","Иллюстрированный<br>таджвид","Все правила таджвида с иллюстрациями махраджей и аудиопримерами по QR-кодам","c_illus.png","20 000","14 000",size="font-size:76px"),
book(6,"green","Набор по арабскому<br>языку","10 книг и 200 видеоуроков — чтобы понимать Коран без перевода","c_arabic.png","55 000","38 500",size="font-size:76px"),
page(7,"cream",f"""
 <div style="margin:auto 0">
  {orn}
  <div class=kick>Скидка −30% действует только сегодня</div>
  <div class=h style="font-size:86px">Успейте приобрести<br>книгу <span class=o>со скидкой</span></div>
  <div class=t style="font-size:34px;margin-top:30px">Напишите её название в комментариях —<br>мы свяжемся с вами и всё расскажем</div>
  <div class=chips><span>Хильят ат-тилява</span><span>Джуз Амма</span><span>Детский таджвид</span><span>Иллюстрированный таджвид</span><span>Арабский язык</span></div>
 </div>
"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
