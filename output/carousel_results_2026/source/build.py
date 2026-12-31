import pathlib
D=pathlib.Path(__file__).parent
I="file://"+str(D/"img")+"/"
base=(D/"../carousel/build.py").read_text()
CSS=base.split('CSS="""',1)[1].split('"""\nN=6',1)[0]
CSS+="""
.ph{border-radius:30px;overflow:hidden;box-shadow:0 18px 40px rgba(31,43,40,.18)}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.big{font-family:Oswald;font-weight:700;line-height:.95;color:#E8742F}
.green .big{color:#F28A4A}
.unit{font-weight:800;font-size:32px;letter-spacing:5px;text-transform:uppercase}
.row{display:flex;gap:24px;align-items:stretch}
.ic{display:flex;align-items:center;gap:26px;text-align:left;font-weight:700;font-size:36px;line-height:1.3}
.ic b.n{flex:none;width:96px;height:96px;border-radius:50%;background:#4F6F67;color:#fff;font-family:Oswald;font-size:50px;display:flex;align-items:center;justify-content:center}
.green .ic b.n{background:#F28A4A}
.stat{flex:1;background:#fff;border-radius:30px;padding:30px 26px;text-align:left;color:#1F2B28;box-shadow:0 12px 30px rgba(31,43,40,.08)}
.green .stat{background:#F7F3EC}
.stat .big{font-size:110px}
.stat p{font-weight:600;font-size:32px;line-height:1.35;margin-top:10px}
.bk{display:flex;align-items:center;gap:26px;background:rgba(255,255,255,.08);border-radius:26px;padding:12px 24px 12px 12px;text-align:left}
.bk img{flex:none;width:100px;height:100px;border-radius:18px;object-fit:cover}
.bk em{flex:none;font-style:normal;font-family:Oswald;font-size:46px;color:#F28A4A;width:60px}
.bk b{display:block;font-weight:800;font-size:33px;color:#fff}
.bk span{display:block;font-weight:600;font-size:27px;color:#D3DBD9;margin-top:4px;line-height:1.3}
.chip{display:inline-block;background:#E8742F;color:#fff;font-family:Oswald;font-weight:700;border-radius:50px}
.ar{flex:none;width:170px;height:170px;border-radius:50%;background:#4F6F67;color:#fff;font-family:Amiri;font-weight:700;font-size:58px;display:flex;align-items:center;justify-content:center;direction:rtl}
.ring{width:440px;height:440px;border-radius:50%;border:14px solid #E8742F;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;margin:44px 0;box-shadow:0 18px 40px rgba(31,43,40,.1)}
.tl{flex:1;background:#4F6F67;color:#fff;border-radius:28px;padding:30px 18px;font-weight:800;font-size:30px;line-height:1.25;display:flex;flex-direction:column;align-items:center;gap:16px;hyphens:manual}
.tl i{width:76px;height:76px;border-radius:50%;background:#F28A4A;display:flex;align-items:center;justify-content:center}
.dep{display:flex;align-items:center;gap:22px;background:#fff;border-radius:24px;padding:22px 30px;font-weight:800;font-size:32px;text-align:left;box-shadow:0 10px 24px rgba(31,43,40,.07)}
.dep i{flex:none;width:64px;height:64px;border-radius:50%;background:#4F6F67;display:flex;align-items:center;justify-content:center}
"""
N=10
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
def ph(n,w,h,extra=""): return f'<div class=ph style="width:{w}px;height:{h}px;{extra}"><img src="{I}{n}.png"></div>'
ICO={"t":'<svg width="34" height="34" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5" fill="#fff"/><path d="M2 20c0-4 3-6 7-6s7 2 7 6z" fill="#fff"/><rect x="15" y="4" width="7" height="6" rx="1" fill="none" stroke="#fff" stroke-width="1.8"/></svg>',
"m":'<svg width="34" height="34" viewBox="0 0 24 24"><path d="M3 10v4h3l7 4V6L6 10z" fill="#fff"/><path d="M16 9c1.5 1.5 1.5 4.5 0 6" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
"l":'<svg width="36" height="36" viewBox="0 0 24 24"><rect x="1" y="6" width="13" height="10" rx="1" fill="#fff"/><path d="M14 9h4l4 4v3h-8z" fill="#fff"/><circle cx="6" cy="18" r="2.2" fill="#4F6F67" stroke="#fff" stroke-width="1.6"/><circle cx="18" cy="18" r="2.2" fill="#4F6F67" stroke="#fff" stroke-width="1.6"/></svg>'}
S=[
page(1,"green",f"""
 <div class=row style="gap:18px;align-items:flex-end">{ph("003-034",250,330,"transform:rotate(-4deg)")}{ph("001-006",300,400,"border:6px solid #F28A4A;z-index:2")}{ph("004-051",250,330,"transform:rotate(4deg)")}</div>
 <div class=kick style="color:#F28A4A;font-size:30px;margin-top:50px">Global Tajweed · итоги года</div>
 <div class=h style="font-size:92px">Чего мы достигли<br><span class=o>вместе в 2026?</span></div>
 <div class=row style="margin-top:36px;gap:16px">
  <div class=chip style="font-size:40px;padding:10px 28px">12 000 книг</div>
  <div class=chip style="font-size:40px;padding:10px 28px;background:#F7F3EC;color:#1F2B28">1 000 учеников</div>
 </div>
 <div class=t style="margin-top:30px;font-size:32px;color:#D3DBD9">Листайте, чтобы узнать →</div>""",True),
page(2,"cream",f"""
 <div class=kick>Global Tajweed</div>
 <div class=h style="font-size:72px"><span class=big style="font-size:200px;vertical-align:-30px">5 лет</span><br>на пути знаний</div>
 <div style="display:flex;flex-direction:column;gap:22px;width:860px;margin-top:44px">
  <div class=ic><b class=n>1</b>Издано 5 книг</div>
  <div class=ic><b class=n>2</b>Разработано 2 углублённых курса</div>
  <div class=ic><b class=n>3</b>Три направления: Коран, сира, арабский язык</div>
 </div>
 <div class=row style="margin-top:44px;gap:16px">{''.join(ph(n,160,160) for n in ["002-017","002-020","002-023","002-026","002-029"])}</div>"""),
page(3,"green",f"""
 <div class=kick style="color:#F28A4A">Наши книги нашли своих читателей</div>
 <div class=big style="font-size:210px">≈12 000</div>
 <div class=unit style="margin-top:6px">экземпляров</div>
 <div class=t style="color:#D3DBD9;margin-top:14px;font-size:36px">книг продано за 2026 год</div>
 <div class=row style="margin-top:46px;gap:18px">{''.join(ph(n,210,250) for n in ["004-042","004-045","004-048","004-051"])}</div>""",True),
page(4,"cream",f"""
 <div class=row style="gap:22px">{ph("005-056",420,520)}{ph("005-059",420,520)}</div>
 <div style="display:flex;align-items:center;gap:30px;margin-top:44px;width:880px;text-align:left">
  <div><div class=big style="font-size:150px">≈300</div><div class=unit>книг</div></div>
  <div><div class=h style="font-size:46px">Наш общий вклад<br><span class=o>в образование</span></div>
  <div class=t style="font-size:33px;margin-top:12px">Книги, подаренные медресе, мечетям и детским домам. В этом благом деле участвовали и наши читатели.</div></div>
 </div>"""),
page(5,"green",f"""
 <div class=h style="font-size:96px">Учимся <span class=o>вместе</span></div>
 <div class=row style="gap:22px;margin-top:40px"><div class=ph style="width:430px;height:480px"><svg width="430" height="480" viewBox="0 0 430 480"><rect width="430" height="480" rx="30" fill="#F7F3EC"/>
<circle cx="215" cy="210" r="150" fill="#E4EDE9"/>
<rect x="70" y="110" width="290" height="190" rx="16" fill="#1F2B28"/><rect x="84" y="124" width="262" height="162" rx="8" fill="#fff"/>
<text x="285" y="200" text-anchor="middle" font-family="Amiri" font-weight="700" font-size="64" fill="#4F6F67">ا</text><text x="215" y="200" text-anchor="middle" font-family="Amiri" font-weight="700" font-size="64" fill="#4F6F67">ب</text><text x="145" y="200" text-anchor="middle" font-family="Amiri" font-weight="700" font-size="64" fill="#E8742F">ت</text>
<rect x="110" y="232" width="210" height="14" rx="7" fill="#E8742F" opacity=".85"/><rect x="140" y="256" width="150" height="10" rx="5" fill="#D3CDC1"/>
<path d="M40 300h350l-26 34H66z" fill="#65817A"/><rect x="180" y="304" width="70" height="8" rx="4" fill="#4F6F67"/>
<circle cx="345" cy="120" r="38" fill="#E8742F"/><path d="M332 104v32l26-16z" fill="#fff"/>
<path d="M70 380c0-40 30-60 60-60" stroke="#4F6F67" stroke-width="12" fill="none" stroke-linecap="round"/><rect x="52" y="372" width="30" height="46" rx="12" fill="#4F6F67"/>
<rect x="120" y="390" width="190" height="22" rx="11" fill="#fff"/><rect x="120" y="424" width="130" height="22" rx="11" fill="#fff"/>
<circle cx="360" cy="410" r="30" fill="#F28A4A"/><path d="M348 410l8 8 16-18" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class=ph style="width:430px;height:480px"><svg width="430" height="480" viewBox="0 0 430 480"><rect width="430" height="480" rx="30" fill="#F7F3EC"/>
<circle cx="215" cy="240" r="170" fill="#FDEBDD"/>
<rect x="120" y="40" width="190" height="400" rx="30" fill="#1F2B28"/><rect x="132" y="62" width="166" height="356" rx="20" fill="#fff"/>
<rect x="132" y="62" width="166" height="46" rx="20" fill="#4F6F67"/><circle cx="156" cy="85" r="12" fill="#F7F3EC"/><rect x="176" y="79" width="80" height="12" rx="6" fill="#F7F3EC"/>
<rect x="146" y="124" width="120" height="44" rx="14" fill="#E4EDE9"/><rect x="156" y="138" width="90" height="8" rx="4" fill="#65817A"/><rect x="156" y="152" width="60" height="8" rx="4" fill="#65817A"/>
<rect x="166" y="182" width="118" height="70" rx="14" fill="#E8742F"/><circle cx="198" cy="217" r="18" fill="#fff"/><path d="M193 207v20l16-10z" fill="#E8742F"/><rect x="224" y="206" width="48" height="8" rx="4" fill="#fff"/><rect x="224" y="220" width="34" height="8" rx="4" fill="#fff"/>
<rect x="146" y="266" width="130" height="44" rx="14" fill="#E4EDE9"/><rect x="156" y="280" width="100" height="8" rx="4" fill="#65817A"/><rect x="156" y="294" width="70" height="8" rx="4" fill="#65817A"/>
<rect x="176" y="324" width="108" height="44" rx="14" fill="#FDEBDD"/><text x="230" y="356" text-anchor="middle" font-family="Amiri" font-weight="700" font-size="30" fill="#E8742F">بِسْمِ</text>
<circle cx="335" cy="110" r="40" fill="#4F6F67"/><path d="M318 100h34v22h-22l-12 10z" fill="#fff"/>
<circle cx="90" cy="330" r="34" fill="#F28A4A"/><text x="90" y="342" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="30" fill="#fff">200</text></svg></div></div>
 <div class=row style="width:880px;margin-top:30px">
  <div class=stat><div class=big>≈1 000</div><div class=unit>учеников</div><p>изучают с нами таджвид и арабский язык</p></div>
  <div class=stat><div class=big>≈200</div><div class=unit>уроков</div><p>проведено за год в наших открытых чатах</p></div>
 </div>""",True),
page(6,"cream",f"""
 <div class=kick>Наши курсы</div>
 <div class=h style="font-size:76px">Растём <span class=o>и развиваемся</span></div>
 <div style="display:flex;flex-direction:column;gap:22px;width:920px;margin-top:40px">
  <div class=stat style="display:flex;align-items:center;gap:30px;padding:30px 34px"><div class=ar>تَجْوِيد</div><div><div class=unit style="color:#E8742F">Курс таджвида</div><div class=big style="font-size:84px;margin-top:6px">3 года</div><p>Уже три года обучаем учеников и постоянно совершенствуем методику.</p></div></div>
  <div class=stat style="display:flex;align-items:center;gap:30px;padding:30px 34px"><div class=ar>عَرَبِيّ</div><div><div class=unit style="color:#E8742F">Курс арабского языка</div><div class=big style="font-size:84px;margin-top:6px">до B1</div><p>Методисты совершенствуют программу. Наша цель — качественный, востребованный курс.</p></div></div>
 </div>"""),
page(7,"green",f"""
 <div class=row style="gap:22px">{ph("010-103",420,500)}{ph("011-108",420,500)}</div>
 <div class=h style="font-size:66px;margin-top:40px">Встречи <span class=o>и технологии</span></div>
 <div class=row style="width:880px;margin-top:30px">
  <div class=stat style="text-align:center"><div class=big style="font-size:90px">1</div><p>офлайн-встреча с читателями</p></div>
  <div class=stat style="text-align:center"><div class=big style="font-size:90px">3</div><p>специальные ярмарки</p></div>
  <div class=stat style="text-align:center"><div class=big style="font-size:90px">VR</div><p>обновили видеоролики</p></div>
 </div>""",True),
page(8,"cream",f"""
 <div class=h style="font-size:92px">Наша команда<br><span class=o>выросла</span></div>
 <div class=ring><div class=big style="font-size:170px">≈20</div><div class=unit>преподавателей</div></div>
 <div class=row style="width:920px;gap:20px">
  <div class=tl><i>{ICO['t']}</i>Преподава&shy;тельский состав</div>
  <div class=tl><i>{ICO['m']}</i>Маркетинг и продажи</div>
  <div class=tl><i>{ICO['l']}</i>Отдел логистики</div>
 </div>"""),
page(9,"green",f"""
 <div class=h style="font-size:72px">Пять книг —<br><span class=o>пять историй</span></div>
 <div style="display:flex;flex-direction:column;gap:12px;width:900px;margin-top:28px">
  <div class=bk><img src="{I}014-154.png"><em>01</em><div><b>Арабский язык: Мединский курс</b><span>Шейх Абдуррахим · наш первый изданный комплект</span></div></div>
  <div class=bk><img src="{I}015-159.png"><em>02</em><div><b>Иллюстрированный таджвид</b><span>Шейх Айман Рушди Сувейд · 10 000 экземпляров за год, второй тираж — 4 000</span></div></div>
  <div class=bk><img src="{I}016-173.png"><em>03</em><div><b>Комплект «Джуз Амма»</b><span>Шейх Осман Таха · учебник и рабочая тетрадь</span></div></div>
  <div class=bk><img src="{I}017-178.png"><em>04</em><div><b>Детский таджвид</b><span>Комплект, который пробуждает у детей интерес к Корану</span></div></div>
  <div class=bk><img src="{I}018-186.png"><em>05</em><div><b>Красивое чтение Корана</b><span>Важная новинка года · на казахском и русском</span></div></div>
 </div>""",True),
page(10,"cream",f"""
 <div class=row style="gap:22px">{ph("014-151",420,520)}{ph("015-162",420,520)}</div>
 <div class=h style="font-size:84px;margin-top:44px">Это наше<br><span class=o>общее достижение!</span></div>
 <div class=t style="margin-top:22px;font-size:34px">Благодарим каждого читателя, ученика и преподавателя.</div>
 <div style="font-family:Lora;font-style:italic;font-weight:600;font-size:38px;color:#4F6F67;margin-top:18px;line-height:1.35">Пусть Аллах примет наш труд<br>и сделает наши знания полезными!</div>"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
