import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base.split('CSS="""',1)[1].split('"""\nN=6',1)[0]
CSS=CSS.replace("family=Oswald:wght@600;700","family=Amiri:wght@700&family=Oswald:wght@600;700")
CSS+="""
.big{font-family:Oswald;font-weight:700;line-height:.9;color:#F28A4A}
.cream .big{color:#E8742F}
.chip{display:inline-block;background:#E8742F;color:#fff;font-family:Oswald;font-weight:700;font-size:54px;letter-spacing:2px;padding:12px 40px;border-radius:50px}
.bub{display:flex;flex-direction:column;gap:22px;width:920px;margin-top:40px}
.bub div{max-width:800px;padding:28px 36px;border-radius:34px;font-weight:700;font-size:38px;line-height:1.3;text-align:left;background:#fff;box-shadow:0 10px 26px rgba(31,43,40,.07)}
.bub div:nth-child(1){align-self:flex-start;border-bottom-left-radius:8px}
.bub div:nth-child(2){align-self:flex-end;border-bottom-right-radius:8px}
.news{display:inline-flex;align-items:center;gap:18px;margin-top:50px;background:#4F6F67;color:#fff;border-radius:50px;padding:22px 40px;font-weight:800;font-size:40px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px;width:930px;margin-top:40px}
.tile{background:#fff;border-radius:30px;padding:24px 26px 28px;text-align:left;box-shadow:0 10px 26px rgba(31,43,40,.07)}
.tile .ex{height:120px;border-radius:22px;background:#F7F3EC;display:flex;align-items:center;justify-content:center;font-family:Amiri;font-weight:700;font-size:72px;color:#4F6F67;direction:rtl;margin-bottom:18px;gap:34px}
.tile .ex i{font-style:normal;color:#E8742F}
.tile p{font-weight:700;font-size:30px;line-height:1.3}
.chk{display:flex;flex-direction:column;gap:20px;width:900px;margin-top:40px}
.chk div{display:flex;align-items:center;gap:26px;background:#65817A;border-radius:26px;padding:26px 32px;text-align:left;font-weight:700;font-size:36px;line-height:1.3}
.chk svg{flex:none}
.note{width:900px;margin-top:30px;border:3px dashed #F28A4A;border-radius:26px;padding:26px 34px;font-weight:600;font-size:33px;line-height:1.4;color:#fff}
.stats{display:flex;gap:18px;width:930px;margin-top:34px}
.stats div{flex:1;background:#fff;border-radius:28px;padding:22px 10px;box-shadow:0 10px 26px rgba(31,43,40,.07)}
.stats b{display:block;font-family:Oswald;font-size:84px;line-height:1;color:#E8742F}
.stats span{font-weight:800;font-size:24px;letter-spacing:2px;text-transform:uppercase}
.steps{display:flex;flex-direction:column;gap:18px;width:900px;margin-top:34px}
.steps div{display:flex;align-items:center;gap:24px;background:#4F6F67;color:#fff;border-radius:26px;padding:22px 30px;text-align:left;font-weight:800;font-size:36px}
.steps em{flex:none;font-style:normal;width:66px;height:66px;border-radius:50%;background:#F28A4A;font-family:Oswald;font-size:40px;display:flex;align-items:center;justify-content:center}

.rv{position:relative;width:900px;margin-top:36px;background:#fff;border-radius:40px;padding:70px 56px 44px;text-align:left;box-shadow:0 16px 40px rgba(31,43,40,.09);color:#1F2B28}
.green .rv{background:#F7F3EC}
.rv .q{position:absolute;top:-58px;left:50px;font-family:Lora;font-size:200px;line-height:1;color:#E8742F}
.rv p{font-weight:600;font-size:34px;line-height:1.45;margin:0 0 18px}
.rv p.hl{font-family:Lora;font-style:italic;font-weight:600;font-size:44px;line-height:1.3;color:#E8742F}
.who{display:flex;align-items:center;gap:22px;margin-top:30px;padding-top:26px;border-top:2px solid #E7E1D6}
.who .av{width:84px;height:84px;border-radius:50%;background:#4F6F67;color:#fff;font-family:Oswald;font-size:44px;display:flex;align-items:center;justify-content:center}
.who b{display:block;font-weight:800;font-size:36px}
.who span{font-weight:600;font-size:24px;color:#65817A}
"""
N=7
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
GIFT='''<svg width="440" height="330" viewBox="0 0 440 330">
 <g font-family="Amiri" font-weight="700" text-anchor="middle">
  <circle cx="70" cy="80" r="52" fill="#65817A"/><text x="70" y="104" font-size="66" fill="#fff">ا</text>
  <circle cx="370" cy="70" r="48" fill="#F28A4A"/><text x="370" y="92" font-size="60" fill="#fff">ب</text>
  <circle cx="395" cy="200" r="38" fill="#65817A"/><text x="395" y="218" font-size="48" fill="#fff">ت</text>
 </g>
 <path d="M60 200l6 13 13 6-13 6-6 13-6-13-13-6 13-6z" fill="#F7F3EC"/>
 <rect x="120" y="150" width="200" height="160" rx="16" fill="#F7F3EC"/>
 <rect x="104" y="112" width="232" height="54" rx="12" fill="#E8742F"/>
 <rect x="205" y="112" width="30" height="198" fill="#E8742F"/>
 <rect x="120" y="166" width="200" height="12" fill="#1F2B28" opacity=".08"/>
 <path d="M220 112c-20-46-78-56-78-20 0 20 40 20 78 20zm0 0c20-46 78-56 78-20 0 20-40 20-78 20z" fill="none" stroke="#E8742F" stroke-width="16" stroke-linejoin="round"/>
</svg>'''
CHK='<svg width="58" height="58" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#F28A4A"/><path d="M19 33l9 9 17-19" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
S=[
page(1,"green","""
 <div class=kick style="color:#F28A4A;font-size:40px">В преддверии Рамадана</div>
 <div class=t style="font-size:40px;color:#D3DBD9">Global Tajweed дарит</div>
 <div class=big style="font-size:300px;margin-top:10px">100</div>
 <div class=h style="font-size:74px;margin-top:34px">мест на онлайн-курс<br><span class=o>«АлифБа»</span></div>
 <div class=t style="font-size:36px;margin-top:22px;color:#D3DBD9">для тех, кто хочет изучать Коран с нуля</div>
 <div class=card style="margin-top:40px;display:flex;align-items:center;gap:28px;background:#F7F3EC;color:#1F2B28">
  <div style="flex:none;width:150px;border-radius:20px;overflow:hidden;text-align:center;background:#fff"><div style="background:#E8742F;color:#fff;font-weight:800;font-size:20px;letter-spacing:3px;padding:6px 0">ДОСТУП</div><div style="font-family:Oswald;font-size:76px;line-height:1.1;color:#1F2B28">7</div><div style="font-weight:800;font-size:20px;letter-spacing:3px;padding-bottom:8px">ДНЕЙ</div></div>
  <div>Каждая участница получит <b>доступ</b> к обучению <b class=o>на 7 дней!</b></div></div>""",True),
page(2,"cream","""
 <div class=kick>Что вас ждёт?</div>
 <div class=h style="font-size:76px">За время обучения <span class=o>вы</span></div>
 <div class=grid>
  <div class=tile><div class=ex><span>ا</span><span>ب</span><i>ت</i><span>ث</span></div><p>Изучите арабские буквы и научитесь их соединять</p></div>
  <div class=tile><div class=ex><span>بَ</span><i>بِ</i><span>بُ</span></div><p>Освоите чтение с харакатами</p></div>
  <div class=tile><div class=ex><span>أَبْ</span><i>أَتْ</i></div><p>Познакомитесь с махраджами и сифатами букв</p></div>
  <div class=tile><div class=ex><i>كَتَبَ</i></div><p>Научитесь читать первые слоги и слова</p></div>
 </div>"""),
page(3,"green",f"""
 <div class=h style="font-size:84px">Для вас, <span class=o>если вы</span></div>
 <div class=chk>
  <div>{CHK}Ещё не знаете арабских букв</div>
  <div>{CHK}Хотите научиться правильно их произносить</div>
  <div>{CHK}Хотите освоить чтение Корана с самого начала</div>
 </div>
 <div class=note>Начать можно <b>с любого уровня</b> — даже если сейчас вы совершенно не знакомы с арабским алфавитом.</div>""",True),
page(4,"cream",f"""
 <div class=kick >Отзывы наших учениц</div>
 <div class=rv><div class=q>“</div><p>Спасибо за такой урок!</p><p class=hl>Я впервые произнесла первую букву и познакомилась с ней</p><p>и поняла, что они бывают разные. Произносила во время урока постоянно — у меня даже челюсть чуть болела :)</p><p>Звуки выходили разные, хотя я думала, что чётко поняла, как правильно произносить. В итоге поняла. Рахмет, устаза!</p>
  <div class=who><div class=av>Г</div><div><b>Гаухар</b><span>ученица курса «АлифБа»</span></div></div></div>""",False),
page(5,"green",f"""
 <div class=kick style="color:#F28A4A">Отзывы наших учениц</div>
 <div class=rv><div class=q>“</div><p>Устаза, джазакиЛлаху хайран вам!</p><p class=hl>Очень доступно и понятно всё объясняете.</p><p>Пусть Аллах примет все ваши дуа. Я прям рада и благодарна Аллаху, что Он дал мне такую возможность — научиться нескольким буквам. ДжазакиЛлаху хайран!</p>
  <div class=who><div class=av>К</div><div><b>Кымбат</b><span>ученица курса «АлифБа»</span></div></div></div>""",True),
page(6,"cream",f"""
 <div class=kick >Отзывы наших учениц</div>
 <div class=rv><div class=q>“</div><p>Да, у меня слёзы радости! Я так мечтала делать правильный намаз и уметь читать Коран, но самостоятельно я допускаю ошибки.</p><p>ИншаАллах, с вами я преодолею страх и приобрету знания.</p><p class=hl>Я с мурашками после прочтения и со слезами радости.</p><p>Спасибо вам большое за такую возможность!</p>
  <div class=who><div class=av>О</div><div><b>Оксана</b><span>ученица курса «АлифБа»</span></div></div></div>""",False),
page(7,"cream","""
 <div class=stats><div><b>100</b><span>мест</span></div><div><b>7</b><span>дней доступа</span></div><div><b>1</b><span>шаг к Корану</span></div></div>
 <div class=h style="font-size:66px;margin-top:44px">Чтобы получить<br><span class=o>доступ к курсу</span></div>
 <div class=steps><div><em>1</em>Подпишитесь на страницу</div><div><em>2</em>Напишите в комментариях слово</div></div>
 <div class=cta style="margin-top:26px;font-size:76px;padding:20px 60px">«АЛИФБА»</div>
 <div class=t style="font-size:36px;margin-top:30px">Встретьте этот Рамадан <b class=o>с Кораном!</b></div>"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
