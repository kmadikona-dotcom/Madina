import pathlib
D=pathlib.Path(__file__).parent
bal=(D/"../bal/build.py").read_text()
exec(bal[:bal.index("S=[")].replace('D=pathlib.Path(__file__).parent','D=pathlib.Path("../bal").resolve()'))
D=pathlib.Path(__file__).parent
css+="""
.qt{width:900px;background:#fff;border-radius:32px;padding:46px 50px;box-shadow:0 14px 34px rgba(31,43,40,.08);font-weight:600;font-size:42px;line-height:1.5;color:#1F2B28;text-align:center;position:relative;margin-top:36px}
.green .qt{background:#5c7a73;color:#fff;box-shadow:none}
.qm{font-family:Amiri,serif;font-size:140px;line-height:.4;color:#E8742F;display:block;height:46px}
.green .qm{color:#F28A4A}
.ar{font-family:Amiri,serif;font-weight:700;font-size:56px;line-height:1.75;direction:rtl;color:#fff;margin-bottom:22px}
.sig{margin-top:34px;font-weight:800;font-size:30px;letter-spacing:5px;text-transform:uppercase;color:#E8742F}
.green .sig{color:#F28A4A}
.step{font-weight:800;font-size:26px;letter-spacing:6px;color:#8CA19C;text-transform:uppercase;margin-bottom:26px}
.cream .step{color:#ACADA7}
"""
SIL=(D/"sil.svg.txt").read_text()
SIL_C=SIL.replace("C1","#4F6F67").replace("C2","#3E5A53").replace("C3","rgba(247,243,236,.16)")
def SPK(n):
    return f"""<div class=spk><div class=av>{SIL_C}</div><div class=sn><b>Зайтуна, 20 лет</b><span>рассказывает свою историю</span></div><div class=pg>{n}/5</div></div>"""
def GT(k):
    return f"""<div class=spk gt><div class=av><img src=logo.png></div><div class=sn><b>Global Tajweed</b><span>{k}</span></div></div>"""
css+="""
.spk{display:flex;align-items:center;gap:34px;width:900px;padding:26px 40px 26px 26px;border-radius:40px;background:#fff;box-shadow:0 12px 30px rgba(31,43,40,.08);margin-bottom:50px;text-align:left}
.spk .av{width:190px;height:190px;border-radius:50%;background:#E9E2D6;overflow:hidden;flex:0 0 auto;display:flex;align-items:flex-end;justify-content:center}
.spk .av svg{width:170px;height:204px;display:block;margin-bottom:-14px}
.spk .sn{display:flex;flex-direction:column;gap:10px;flex:1}
.spk .sn b{font-family:Oswald;font-weight:700;font-size:54px;text-transform:uppercase;color:#1F2B28;line-height:1}
.spk .sn span{font-weight:600;font-size:30px;color:#65817A}
.spk .pg{font-family:Oswald;font-weight:700;font-size:48px;color:#E8742F}
.spk[gt]{background:rgba(255,255,255,.1);box-shadow:none}
.spk[gt] .av{background:none}.spk[gt] .av img{width:190px;height:190px}
.spk[gt] .sn b{color:#fff}.spk[gt] .sn span{color:#F28A4A;font-weight:800;letter-spacing:4px;text-transform:uppercase;font-size:26px}
.cream .ar{color:#4F6F67}
.cream .src{color:#8CA19C}
.green .t b{color:#F28A4A}
"""
_pg=page
def page(theme,body,moon=False): return _pg(theme,body,moon and theme=="green")
S=[
page("green",f"""
 {GT("Коран меняет жизни")}
 <div class=h style="font-size:96px;line-height:1.08">Как я избавилась <span class=o>от беспокойства</span> и начала жить продуктивной жизнью</div>
 <div class=rule></div>
 <div class=t style="font-size:42px">Сегодня делимся историей нашей читательницы — о том, как Коран <b>изменил её жизнь</b></div>
 <div class=sig style="margin-top:50px">Зайтуна, 20 лет</div>
""",moon=True),
page("cream",f"""
 {SPK(1)}
 <div class=h style="font-size:96px">Когда тревога <span class=o>мешает жить</span></div>
 <div class=qt><span class=qm>“</span>Очень трудно быть продуктивным, когда ты постоянно находишься в состоянии тревожности. Сколько бы сил ты ни прилагал к делу, как усердно бы ни учился, заканчивается тем, что ты начинаешь <b style="color:#E8742F">паниковать в самый ответственный момент</b></div>
"""),
page("cream",f"""
 {SPK(2)}
 <div class=t style="font-size:50px;line-height:1.45">Большую часть своей жизни так я вела себя в стрессовых ситуациях.</div>
 <div class=rule></div>
 <div class=h style="font-size:78px">Даже самый лёгкий экзамен <span class=o>пугал меня так</span>, что я не могла сосредоточиться и нормально ответить</div>
""",moon=True),
page("cream",f"""
 {SPK(3)}
 <div class=t style="font-size:46px">И каким-то образом это всё изменилось, когда</div>
 <div class=h style="font-size:82px;margin-top:24px">Коран перестал быть просто книгой, которую я читаю, и стал <span class=o>книгой, которая разговаривает со мной</span></div>
 <div class=rule></div>
 <div class=t style="font-size:48px">Коран стал моим <b>пристанищем и другом</b></div>
"""),
page("cream",f"""
 {SPK(4)}
 <div class=t style="font-size:46px">Когда беспокойство одолевает меня, я произношу</div>
 <div class=h style="font-size:76px;margin-top:10px">дуа пророка <span class=o>Мусы</span></div>
 <div class=qt>
  <div class=ar style="font-size:48px;line-height:1.65;margin-bottom:14px">رَبِّ اشْرَحْ لِي صَدْرِي<br>وَيَسِّرْ لِي أَمْرِي<br>وَاحْلُلْ عُقْدَةً مِّن لِّسَانِي<br>يَفْقَهُوا قَوْلِي</div>
  <span style="font-size:37px;line-height:1.45">«Господи! Раскрой для меня мою грудь! Облегчи мою миссию! Развяжи узел на моём языке, чтобы они могли понять мою речь»</span>
  <div class=src>Сура «Та Ха», 20:25–28</div></div>
""",moon=True),
page("cream",f"""
 {SPK(5)}
 <div class=h style="font-size:96px">Эффект этих аятов <span class=o>невероятен</span></div>
 <div class=rule></div>
 <div class=t style="font-size:46px">То, что казалось для меня невозможным, вдруг оказывается <b>реальным и лёгким</b></div>
 <div class=qt style="margin-top:56px"><span class=qm>“</span>Не недооценивайте силу слов Аллаха. Если вы не верите в себя, поверьте, что <b style="color:#E8742F">Коран может изменить вас</b> и укрепить как продуктивного мусульманина
  <div class=sig style="margin-top:26px;font-size:26px">Зайтуна, 20 лет</div></div>
"""),
page("green",f"""
 {GT("А теперь — главное")}
 <div class=t style="font-size:46px">Когда нам тяжело, мы часто ищем решение где-то <b>снаружи</b></div>
 <div class=t style="font-size:38px;margin-top:26px;color:#D3DBD9">Идём к психологам, делимся с друзьями и близкими, ищем советы в интернете…</div>
 <div class=rule></div>
 <div class=h style="font-size:84px">И забываем главное: <span class=o>в первую очередь нужно обращаться к Аллаху</span></div>
""",moon=True),
page("green",f"""
 {GT("Прямой разговор")}
 <div class=t style="font-size:42px">Ведь Коран — это слова Аллаха, обращённые к каждому из нас. Открывая Его Книгу, мы слышим, что Он говорит нам, а в дуа сами обращаемся к Нему.</div>
 <div class=h style="font-size:80px;margin-top:34px">Это и есть <span class=o>прямой разговор с Аллахом</span></div>
 <div class=t style="font-size:40px;margin-top:22px">И именно в нём сердце находит покой</div>
 <div class=qt style="margin-top:40px">
  <div class=ar style="font-size:52px;line-height:1.5;margin-bottom:10px">أَلَا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ</div>
  «Воистину, сердца успокаиваются при поминании Аллаха»
  <div class=src>Сура «Ар-Раад», 13:28</div></div>
""",moon=True),
page("green",f"""
 {GT("Начните с нуля")}
 <div class=t style="font-size:42px">Хотите, чтобы Коран стал частью вашей жизни, но не знаете, с чего начать?</div>
 <div class=rule></div>
 <div class=t style="font-size:38px;color:#E4E9E8">Чтобы облегчить вам изучение Корана, мы создали <b>обучение в формате бота</b>: вы можете начать <b>с нуля</b>, в удобное время и в своём темпе</div>
 <div class=h style="font-size:92px;margin-top:44px">Первый урок —<br><span class=o>бесплатно!</span></div>
 <div class=t style="font-size:40px;margin-top:36px">Переходите по ссылке</div>
 <svg width="64" height="86" viewBox="0 0 64 86" style="margin-top:16px;flex:0 0 auto"><path d="M32 4v70M10 52l22 24 22-24" stroke="#F28A4A" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div style="height:230px"></div>
""",moon=True),
]
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
