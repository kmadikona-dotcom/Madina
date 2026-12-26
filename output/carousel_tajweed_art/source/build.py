import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
CSS=CSS.replace("@import url('https://fonts.googleapis.com/css2?family=Oswald","@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Lora:ital,wght@0,500;0,600;1,500;1,600&family=Oswald")
CSS+="""
.wrap{top:160px;left:84px;right:84px;bottom:150px;align-items:stretch;text-align:left;justify-content:space-between}
.H{font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:66px;line-height:1.2;letter-spacing:.5px}
.H .o{color:#E8742F}.green .H .o{color:#F28A4A}
.sub{font-weight:600;font-size:28px;line-height:1.4;margin-top:14px;opacity:.8}
.AR{font-family:Amiri;font-weight:700;direction:rtl;text-align:center;line-height:1.5;color:#4F6F67}
.green .AR{color:#fff}
.Q{font-family:Lora;font-style:italic;font-weight:600;font-size:38px;line-height:1.3;text-align:center}
.S{font-weight:800;font-size:21px;letter-spacing:4px;text-transform:uppercase;color:#E8742F;text-align:center;margin-top:12px}
.green .S{color:#F28A4A}
.two{display:grid;grid-template-columns:1fr 1fr;gap:40px;padding-top:26px;border-top:2px solid #E8742F}
.green .two{border-color:#F28A4A}
.two p{font-weight:500;font-size:27px;line-height:1.45}
.two p.b{font-weight:800;font-size:29px}
.it{font-family:Lora;font-style:italic;font-weight:500;font-size:31px;line-height:1.35}
.terms{display:grid;grid-template-columns:1fr 1fr;column-gap:40px}
.terms>div{border-top:2px solid #E8742F;padding:18px 0 26px}
.terms .a{font-family:Amiri;font-weight:700;font-size:46px;color:#E8742F;line-height:1.2}
.terms .tl{display:flex;flex-direction:column;align-items:flex-start}
.terms .tr{font-family:Lora;font-style:italic;font-weight:600;font-size:26px;color:#4F6F67;margin-top:2px}
.terms .r{font-weight:700;font-size:27px;line-height:1.3;margin-top:6px}
.pair{display:grid;grid-template-columns:1fr 1fr;row-gap:10px;text-align:center}
.pair .a{font-family:Amiri;font-weight:700;font-size:100px;line-height:1.1;color:#1F2B28}
.pair .a .o{color:#E8742F}
.pair .r{margin-top:26px;font-family:Lora;font-style:italic;font-weight:600;font-size:34px;color:#4F6F67}
.hr{height:2px;background:#ACADA7;grid-column:1/3;margin:4px 60px 34px}
.ay{display:grid;grid-template-columns:90px 1fr;align-items:center;margin-top:-10px}
.ay .m{border-left:3px solid #F28A4A;height:100%;position:relative}
.ay .m i{position:absolute;left:-3px;top:50%;width:30px;height:3px;background:#F28A4A}
.ay .m b{position:absolute;left:40px;top:50%;transform:translateY(-62%);font-family:Lora;font-style:italic;font-weight:600;font-size:40px;color:#F28A4A}
.ay .a{font-family:Amiri;font-weight:700;font-size:84px;direction:rtl;text-align:center;line-height:1.55;color:#fff}
.ay .a .o{color:#F28A4A}
.steps{display:flex;flex-direction:column}
.steps>div{display:grid;grid-template-columns:120px 1fr;align-items:center;padding:20px 0;border-bottom:2px solid #65817A}
.steps>div:last-child{border:0}
.steps .n{font-family:Oswald;font-weight:700;font-size:72px;color:#F28A4A;line-height:1}
.steps b{display:block;font-weight:800;font-size:32px;line-height:1.2}
.steps span{display:block;font-weight:500;font-size:24px;line-height:1.35;margin-top:6px;color:#D3DBD9}
.blk{margin:0 -84px;padding:40px 84px}
.blk.g{background:#4F6F67;color:#fff}
.sheet{position:relative;margin-top:44px;border-radius:0 30px 30px 30px;padding:30px 30px 30px 34px;display:grid;grid-template-columns:1.15fr 1fr;gap:26px;align-items:center}
.green .sheet{background:#F7F3EC;color:#1F2B28}
.cream .sheet{background:#3C5A53;color:#fff}
.sheet:before{content:attr(data-tab);position:absolute;left:0;top:-42px;height:44px;padding:0 26px;border-radius:18px 18px 0 0;background:inherit;font-weight:800;font-size:19px;letter-spacing:4px;line-height:46px;text-transform:uppercase;color:#E8742F}
.cream .sheet:before{color:#F28A4A}
.sheet p{font-weight:500;font-size:25px;line-height:1.45}
.sheet .k{background:#E8742F;color:#fff;border-radius:24px;padding:26px 26px 24px;position:relative;box-shadow:0 12px 26px rgba(232,116,47,.28)}
.sheet .k:before{content:"ГЛАВНОЕ";display:block;font-weight:800;font-size:17px;letter-spacing:4px;opacity:.85;margin-bottom:10px}
.sheet .k p{font-weight:800;font-size:27px;line-height:1.35}
.sheet .k p.it{font-family:Lora;font-style:italic;font-weight:600;font-size:29px}
.sheet.one{grid-template-columns:1fr}
.cta2{display:inline-block;background:#E8742F;color:#fff;font-family:Oswald;font-weight:700;font-size:50px;letter-spacing:2px;border-radius:20px;padding:10px 34px;margin-top:16px}
"""
N=8
def page(i,theme,body,moon=False,extra=""):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}{extra}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N:02d}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
S=[]
S.append(page(1,"green","""
  <div>
  <div class=AR style="font-size:132px;line-height:1.35">ورتل القرآن<br>ترتيلا</div>
  <div class=Q style="margin-top:14px;font-size:46px">«И читай Коран размеренным чтением»</div>
  <div class=S>Аль-Муззаммиль, 73:4</div>
 </div>
 <div class=sheet data-tab="Коротко"><p>Коран был ниспослан не для того, чтобы мы торопливо прочитывали его, а для того, чтобы читали вдумчиво, ясно и размеренно, соблюдая все правила чтения.</p><div class=k><p>Важно не только то, сколько мы читаем, но и то, как мы читаем.</p></div></div>
""",moon=True,extra=".wrap{justify-content:center;gap:70px}"))
S.append(page(2,"cream","""
 <div><div class=H>Каждая буква<br>имеет <span class=o>свой хакк</span> <span style="font-size:.7em">(право)</span></div>
 <div class=sub>Наука таджвида учит нас правильно произносить каждую букву, соблюдая все её особенности.</div></div>
 <div class=terms>
  <div><div class=tl><span class=a>المَخْرَج</span><span class=tr>аль-махрадж</span></div><div class=r>Места образования букв</div></div>
  <div><div class=tl><span class=a>الصِّفَات</span><span class=tr>ас-сыфат</span></div><div class=r>Характеристики и свойства букв</div></div>
  <div><div class=tl><span class=a>أَحْكَامُ التَّجْوِيد</span><span class=tr>ахкам ат-таджвид</span></div><div class=r>Правила таджвида</div></div>
  <div><div class=tl><span class=a>الوَقْفُ وَالاِبْتِدَاء</span><span class=tr>аль-вакф валь-ибтида</span></div><div class=r>Правила остановки и начала чтения</div></div>
 </div>
 <div class="sheet one" data-tab="Главное" style="margin-top:20px"><p style="font-family:Lora;font-style:italic;font-weight:600;font-size:34px">Таджвид помогает сохранить правильное произношение слов Всевышнего Аллаха.</p></div>
"""))
S.append(page(3,"cream","""
 <div class=H style="margin-bottom:44px">Когда одна буква<br><span class=o>меняет всё</span></div>
 <div class=pair>
  <div><div class=a><span class=o>قَ</span>لْب</div><div class=r>сердце</div></div>
  <div><div class=a><span class=o>كَ</span>لْب</div><div class=r>собака</div></div>
  <div class=hr></div>
  <div><div class=a><span class=o>عَ</span>لِيم</div><div class=r>Всезнающий</div></div>
  <div><div class=a><span class=o>أَ</span>لِيم</div><div class=r>болезненный</div></div>
 </div>
 <div class=sheet data-tab="Коротко"><p>Незначительное, на первый взгляд, изменение в произношении может привести к появлению совершенно другого слова.</p><div class=k><p>Именно поэтому правильное произношение каждой буквы имеет огромное значение.</p></div></div>
"""))
S.append(page(4,"green","""
 <div class=H>Совершенство —<br><span class=o>даже в звучании</span></div>
 <div class=ay style="display:block;margin-top:24px">
  <div class=a><span class=o>وَالضُّحَىٰ</span><br>وَاللَّيْلِ إِذَا <span class=o>سَجَىٰ</span><br>مَا وَدَّعَكَ رَبُّكَ وَمَا <span class=o>قَلَىٰ</span></div>
 </div>
 <div>
  <div class=S style="text-align:left;margin:0 0 58px">Сура «Ад-Духа», 93:1–3</div>
  <div class=sheet data-tab="Коротко"><p>Благозвучие окончаний аятов, размеренный ритм и удивительная связь между звучанием и смыслом — всё это относится к неповторимым языковым особенностям Корана.</p><div class=k><p class=it>Его красота заложена в нём самом. Чтецу не нужно создавать её искусственно.</p></div></div>
 </div>
""",moon=True))
S.append(page(5,"cream","""
 <div class=H>Красивого голоса<br><span class=o>недостаточно</span></div>
 <div>
  <div class=AR style="font-size:92px;text-align:right;line-height:1.35">زَيِّنُوا الْقُرْآنَ<br>بِأَصْوَاتِكُمْ</div>
  <div class=Q style="text-align:left;margin-top:4px">«Украшайте Коран своими голосами»</div>
  <div class=S style="text-align:left">Сунан Абу Дауд, 1468</div>
 </div>
 <div class=sheet data-tab="Коротко"><p>Красивое чтение Корана своим голосом поощряется. Однако стремление сделать голос красивее никогда не должно идти в ущерб правильному произношению букв, установленной продолжительности протяжений и правилам чтения.</p><div class=k><p class=it>Пусть ваш голос подчёркивает величие Корана, а не затмевает его.</p></div></div>
"""))
S.append(page(6,"green","""
 <div class=H>Как правильно<br><span class=o>изучать таджвид?</span></div>
 <div class=steps>
  <div><div class=n>01</div><div><b>Исправляйте произношение букв</b><span>Освойте правильные места образования звуков каждой буквы.</span></div></div>
  <div><div class=n>02</div><div><b>Работайте над правильностью чтения</b><span>Сначала добейтесь точности, а уже затем стремитесь к беглости чтения.</span></div></div>
  <div><div class=n>03</div><div><b>Изучайте правила</b><span>Последовательно изучайте правила таджвида и учитесь применять каждое из них на практике.</span></div></div>
  <div><div class=n>04</div><div><b>Читайте преподавателю</b><span>Получайте исправления и обратную связь через непосредственное чтение преподавателю (<span style="display:inline;font-family:Amiri;font-size:28px;color:#fff">التلقي</span>).</span></div></div>
  <div><div class=n>05</div><div><b>Развивайте беглость чтения</b><span>Постепенно вырабатывайте регулярность, естественный ритм и уверенность в чтении.</span></div></div>
 </div>
""",moon=True))
C=".wrap{justify-content:center;gap:44px}"
S.append(page(7,"green","""
 <div class=H style="font-size:64px">Сколько времени вы уделяете <span class=o>чтению Корана?</span></div>
 <div class=it style="font-size:48px;line-height:1.25;color:#F7F3EC">А сколько времени — изучению того, как правильно его читать?</div>
 <div class="sheet one" data-tab="Навык на всю жизнь" style="margin-top:56px"><p style="font-size:30px">Освойте навык, который останется с вами на всю жизнь и будет сопровождать вас в каждом намазе, каждом чтении Корана и каждом Рамадане, по воле Аллаха.</p></div>
""",moon=True,extra=C))
S.append(page(8,"cream","""
 <div class=H style="font-size:64px;text-align:center">Хотите узнать свои ошибки<br>в чтении Корана<br><span class=o>и как их исправить?</span></div>
 <div style="text-align:center">
  <div class=lbl>Пробный урок</div>
  <div class=tri>
   <div><i>1</i><p>Устаза послушает ваше чтение</p></div>
   <div><i>2</i><p>Найдёт ошибки</p></div>
   <div><i>3</i><p>Подскажет, как их исправить</p></div>
  </div>
 </div>
 <div style="text-align:center">
  <p style="font-weight:700;font-size:32px">Напишите в комментариях</p>
  <div class=cta2 style="font-size:72px;padding:14px 56px;margin-top:18px">«ПРОБНЫЙ»</div>
 </div>
""",extra=C+""".lbl{display:inline-block;font-weight:800;font-size:22px;letter-spacing:6px;text-transform:uppercase;color:#E8742F;border:2.5px solid #E8742F;border-radius:40px;padding:8px 26px;margin-bottom:26px}
.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.tri>div{background:#fff;border-radius:28px;padding:34px 18px 28px;box-shadow:0 14px 30px rgba(31,43,40,.08);display:flex;flex-direction:column;align-items:center}
.tri i{font-style:normal;width:64px;height:64px;border-radius:50%;background:#E8742F;color:#fff;font-family:Oswald;font-weight:700;font-size:36px;display:flex;align-items:center;justify-content:center;margin-bottom:18px}
.tri p{font-weight:700;font-size:27px;line-height:1.3;color:#1F2B28}"""))
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h)
print(len(S))
