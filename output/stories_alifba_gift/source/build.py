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

body{width:1080px;height:1920px}
.top{top:150px}.num{display:none}
.wrap{top:300px;bottom:330px;left:80px;right:80px}
.foot{bottom:150px}
.moon{top:260px}
.kick{font-size:34px;letter-spacing:9px}
.t{font-size:44px}
.bub div{font-size:44px}
.tile p{font-size:34px}
.chk div{font-size:42px}
.note{font-size:38px}
.rv3{display:flex;flex-direction:column;gap:30px;width:920px;margin-top:40px}
.rv3>div{position:relative;background:#fff;border-radius:34px;padding:40px 44px 32px;text-align:left;box-shadow:0 14px 34px rgba(31,43,40,.08)}
.rv3 .q{position:absolute;top:-30px;left:38px;font-family:Lora;font-size:130px;line-height:1;color:#E8742F}
.rv3 p{font-family:Lora;font-style:italic;font-weight:600;font-size:40px;line-height:1.32;margin:0;color:#1F2B28}
.rv3 p b{color:#E8742F;font-weight:700}
.rv3 .nm{display:flex;align-items:center;gap:16px;margin-top:20px;font-weight:800;font-size:30px}
.rv3 .nm i{width:60px;height:60px;border-radius:50%;background:#4F6F67;color:#fff;font-style:normal;font-family:Oswald;font-size:32px;display:flex;align-items:center;justify-content:center}
.stats span{color:#1F2B28}
.rv3 .nm span{font-weight:600;font-size:24px;color:#65817A}

.qmark{font-family:Oswald;font-weight:700;font-size:150px;line-height:1;color:#F28A4A;margin-bottom:20px}
.cream .qmark{color:#E8742F}
.gap{height:560px}
.pl{display:flex;align-items:center;justify-content:center;width:200px;height:200px;border-radius:50%;background:#E8742F;margin-bottom:46px}
"""
N=8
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
 <div class=qmark>?</div>
 <div class=h style="font-size:104px">Знаете ли вы<br><span class=o>арабские буквы?</span></div>
 <div style="font-family:Amiri;font-weight:700;font-size:110px;color:#F7F3EC;direction:rtl;margin-top:40px;letter-spacing:30px">ا ب ت ث</div>
 <div class=gap></div>""",True),
page(2,"cream",f"""
 <div style="transform:scale(1.1);margin:0 0 50px">{GIFT.replace('height="160" rx="16" fill="#F7F3EC"','height="160" rx="16" fill="#4F6F67"').replace('<path d="M60 200l6 13 13 6-13 6-6 13-6-13-13-6 13-6z" fill="#F7F3EC"/>','<path d="M60 200l6 13 13 6-13 6-6 13-6-13-13-6 13-6z" fill="#E8742F"/>')}</div>
 <div class=bub style="gap:30px;margin-top:0">
  <div>Для тех, кто <b class=o>ещё не знает</b> арабских букв</div>
  <div>И для тех, кто когда-то изучал их, но по некоторым причинам <b class=o>забросил</b></div>
 </div>
 <div class=h style="font-size:92px;margin-top:70px">У нас для вас<br><span class=o>особенная новость!</span></div>"""),
page(3,"green",f"""
 <div class=kick style="color:#F28A4A;font-size:40px">Подарок к Рамадану</div>
 <div class=t style="color:#D3DBD9;margin-top:0">В честь наступления Рамадана<br><b style="color:#fff">Global Tajweed</b> дарит</div>
 <div class=big style="font-size:300px;margin-top:10px">100</div>
 <div class=h style="font-size:72px;margin-top:20px">подарочных доступов<br>к онлайн-курсу <span class=o>«АлифБа»</span></div>
 <div class=t style="margin-top:26px;color:#D3DBD9">для изучения Корана с нуля</div>
 <div class=card style="margin-top:50px;display:flex;align-items:center;gap:30px;background:#F7F3EC;color:#1F2B28;font-size:40px">
  <div style="flex:none;width:170px;border-radius:22px;overflow:hidden;text-align:center;background:#fff"><div style="background:#E8742F;color:#fff;font-weight:800;font-size:22px;letter-spacing:3px;padding:8px 0">ДОСТУП</div><div style="font-family:Oswald;font-size:90px;line-height:1.1;color:#1F2B28">7</div><div style="font-weight:800;font-size:22px;letter-spacing:3px;padding-bottom:10px">ДНЕЙ</div></div>
  <div>Каждая участница получит <b class=o style="white-space:nowrap">7 дней доступа</b> к обучению</div></div>""",True),
page(4,"cream","""
 <div class=kick>Что вас ждёт?</div>
 <div class=h style="font-size:90px">За время обучения<br><span class=o>вы</span></div>
 <div class=grid style="margin-top:50px;gap:26px">
  <div class=tile><div class=ex><span>ا</span><span>ب</span><i>ت</i><span>ث</span></div><p>Изучите арабские буквы и научитесь их соединять</p></div>
  <div class=tile><div class=ex><span>بَ</span><i>بِ</i><span>بُ</span></div><p>Освоите чтение с харакатами</p></div>
  <div class=tile><div class=ex><span>أَبْ</span><i>أَتْ</i></div><p>Познакомитесь с махраджами и сифатами букв</p></div>
  <div class=tile><div class=ex><i>كَتَبَ</i></div><p>Научитесь читать первые слоги и слова</p></div>
 </div>"""),
page(5,"green",f"""
 <div class=h style="font-size:82px">Курс подойдёт вам,<br><span class=o>если вы</span></div>
 <div class=chk style="margin-top:56px;gap:26px">
  <div>{CHK}Ещё не знаете арабских букв</div>
  <div>{CHK}Хотите научиться правильно их произносить</div>
  <div>{CHK}Хотите освоить чтение Корана с самого начала</div>
 </div>
 <div class=note style="margin-top:44px">Неважно, знакомы ли вы уже с арабским алфавитом или начинаете с нуля. <b>Главное — ваше желание учиться!</b></div>""",True),
page(6,"cream","""
 <div class=h style="font-size:74px">Первые шаги к Корану<br><span class=o>могут быть проще,<br>чем кажется</span></div>
 <div class=t style="font-size:36px;margin-top:22px;color:#65817A">Чем делятся наши ученицы после обучения:</div>
 <div class=rv3 style="margin-top:44px">
  <div><div class=q>“</div><p>Я <b>впервые произнесла первую букву</b> и познакомилась с ней. Рахмет, устаза!</p><div class=nm><i>Г</i><div>Гаухар<br><span>ученица курса «АлифБа»</span></div></div></div>
  <div><div class=q>“</div><p><b>Очень доступно и понятно</b> всё объясняете. Благодарна Аллаху за такую возможность!</p><div class=nm><i>К</i><div>Кымбат<br><span>ученица курса «АлифБа»</span></div></div></div>
  <div><div class=q>“</div><p>Я <b>с мурашками</b> после прочтения <b>и со слезами радости.</b> Спасибо за такую возможность!</p><div class=nm><i>О</i><div>Оксана<br><span>ученица курса «АлифБа»</span></div></div></div>
 </div>"""),
page(7,"green","""
 <div class=stats style="margin-top:0"><div><b>100</b><span>подарочных мест</span></div><div><b>7</b><span>дней доступа</span></div><div><b>1</b><span>шаг к Корану</span></div></div>
 <div class=h style="font-size:84px;margin-top:60px">Чтобы получить<br><span class=o>доступ к курсу</span></div>
 <div class=steps style="margin-top:44px;gap:22px"><div style="background:#65817A;font-size:40px"><em>1</em>Подпишитесь на нашу страницу</div><div style="background:#65817A;font-size:40px"><em>2</em>Переходите по ссылке и оставляйте заявку</div></div>
 <div style="height:230px"></div>
 <div class=t style="color:#D3DBD9">Начните свой путь к Корану<br><b style="color:#F28A4A">уже сегодня!</b></div>""",True),
page(8,"cream","""
 <div class=pl><svg width="110" height="110" viewBox="0 0 64 64"><path d="M6 30L58 8 46 56 32 38z" fill="#fff"/><path d="M32 38L58 8 24 34z" fill="#F7D9C6"/><path d="M24 34l8 4-6 12z" fill="#fff"/></svg></div>
 <div class=h style="font-size:84px">Знаете того, кто давно хочет<br><span class=o>научиться читать Коран?</span></div>
 <div class=t style="margin-top:40px">Поделитесь этой возможностью<br>с близкими</div>
 <div class=card style="margin-top:56px;text-align:center;font-size:40px">Возможно, именно <b style="color:#F28A4A">ваш репост</b> станет для кого-то первым шагом навстречу Корану!</div>"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
