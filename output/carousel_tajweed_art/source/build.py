import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
CSS=CSS.replace("@import url('https://fonts.googleapis.com/css2?family=Oswald","@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Lora:ital,wght@1,500;1,600&family=Oswald")
CSS+="""
.ar{font-family:Amiri,serif;font-weight:700;direction:rtl;line-height:1.7;color:#4F6F67}
.green .ar{color:#fff}
.ar .o{color:#E8742F}.green .ar .o{color:#F28A4A}
.q{font-family:Lora,serif;font-style:italic;font-weight:600;font-size:40px;line-height:1.35;margin-top:8px}
.src{font-weight:800;font-size:22px;letter-spacing:4px;text-transform:uppercase;color:#E8742F;margin-top:14px}
.green .src{color:#F28A4A}
.p{font-weight:500;font-size:31px;line-height:1.45;margin-top:26px}
.p b{font-weight:800}
.hl{font-weight:800;font-size:34px;line-height:1.35;margin-top:26px;padding-top:24px;border-top:3px solid #E8742F;width:820px}
.box{width:900px;background:#fff;border-radius:36px;padding:34px 44px;box-shadow:0 14px 34px rgba(31,43,40,.08)}
.green .box{background:#5c7a73;box-shadow:none}
.gl{width:900px;display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:28px;text-align:left}
.gl>div{background:#5c7a73;border-radius:22px;padding:18px 22px}
.cream .gl>div{background:#fff;box-shadow:0 8px 22px rgba(31,43,40,.06)}
.gl .a{font-family:Amiri;font-weight:700;font-size:38px;direction:rtl;text-align:right;line-height:1.3;color:#F28A4A}
.cream .gl .a{color:#E8742F}
.gl .r{font-weight:700;font-size:25px;line-height:1.3;margin-top:4px}
.pair{width:900px;display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px}
.pair>div{background:#fff;border-radius:28px;padding:8px 10px 16px;box-shadow:0 10px 26px rgba(31,43,40,.07)}
.pair .a{font-family:Amiri;font-weight:700;font-size:80px;line-height:1.2;color:#1F2B28}
.pair .a .o{color:#E8742F}
.pair .r{margin-top:30px;font-weight:800;font-size:30px;text-transform:uppercase;letter-spacing:2px;color:#4F6F67}
.steps{width:900px;display:flex;flex-direction:column;gap:12px;margin-top:24px;text-align:left}
.steps>div{display:grid;grid-template-columns:86px 1fr;align-items:center;background:#5c7a73;border-radius:24px;padding:14px 26px 14px 14px}
.steps .n{font-family:Oswald;font-weight:700;font-size:56px;color:#F28A4A;text-align:center}
.steps b{display:block;font-weight:800;font-size:29px;line-height:1.25}
.steps span{display:block;font-weight:500;font-size:24px;line-height:1.35;margin-top:4px;color:#E4E9E8}
.cta{font-size:62px;padding:22px 46px;margin-top:22px}
"""
N=7
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N:02d}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
S=[]
S.append(page(1,"green","""
 <div class=h style="font-size:78px">Чтение Корана — <span class=o>это не просто</span> чтение текста</div>
 <div class=ar style="font-size:88px;margin-top:40px">وَرَتِّلِ الْقُرْآنَ تَرْتِيلًا</div>
 <div class=q>«И читай Коран размеренным чтением»</div>
 <div class=src>Аль-Муззаммиль, 73:4</div>
 <div class=p style="color:#E4E9E8">Коран был ниспослан не для того, чтобы мы торопливо прочитывали его, а для того, чтобы читали вдумчиво, ясно и размеренно, соблюдая все правила чтения.</div>
 <div class=hl style="border-color:#F28A4A">Важно не только то, <span class=o>сколько</span> мы читаем, но и то, <span class=o>как</span> мы читаем.</div>
""",moon=True))
S.append(page(2,"cream","""
 <div class=h style="font-size:80px">Каждая буква имеет <span class=o>своё право</span></div>
 <div class=p style="margin-top:22px">Наука таджвида учит нас правильно произносить каждую букву, соблюдая все её особенности.</div>
 <div class=gl>
  <div><div class=a>المخارج</div><div class=r>Места образования звуков (махаридж)</div></div>
  <div><div class=a>الصفات</div><div class=r>Характеристики и свойства букв</div></div>
  <div><div class=a>أحكام التجويد</div><div class=r>Правила таджвида</div></div>
  <div><div class=a>الوقف والابتداء</div><div class=r>Правила остановки и начала чтения</div></div>
 </div>
 <div class=hl>Таджвид помогает сохранить правильное произношение слов Всевышнего Аллаха.</div>
"""))
S.append(page(3,"cream","""
 <div class=h style="font-size:80px">Когда одна буква <span class=o>меняет всё</span></div>
 <div class=pair>
  <div><div class=a><span class=o>قَ</span>لْب</div><div class=r>сердце</div></div>
  <div><div class=a><span class=o>كَ</span>لْب</div><div class=r>собака</div></div>
  <div><div class=a><span class=o>عَ</span>لِيم</div><div class=r>Всезнающий</div></div>
  <div><div class=a><span class=o>أَ</span>لِيم</div><div class=r>болезненный</div></div>
 </div>
 <div class=p>Незначительное, на первый взгляд, изменение в произношении может привести к появлению совершенно другого слова.</div>
 <div class=hl>Именно поэтому правильное произношение каждой буквы имеет такое значение.</div>
"""))
S.append(page(4,"green","""
 <div class=h style="font-size:80px">Совершенство — <span class=o>даже в звучании</span></div>
 <div class=box style="margin-top:28px">
  <div class=ar style="font-size:62px;line-height:1.6">وَالضُّحَىٰ <span class=o style="font-size:.5em">●</span> وَاللَّيْلِ إِذَا سَجَىٰ<br>مَا وَدَّعَكَ رَبُّكَ وَمَا قَلَىٰ</div>
  <div class=src>Сура «Ад-Духа», 93:1–3</div>
 </div>
 <div class=p style="color:#E4E9E8">Благозвучие окончаний аятов, размеренный ритм и удивительная связь между звучанием и смыслом — всё это относится к неповторимым языковым особенностям Корана.</div>
 <div class=hl style="border-color:#F28A4A">Его красота заложена в нём самом. Чтецу не нужно создавать её искусственно.</div>
""",moon=True))
S.append(page(5,"cream","""
 <div class=h style="font-size:80px">Красивого голоса <span class=o>недостаточно</span></div>
 <div class=ar style="font-size:80px;margin-top:34px">زَيِّنُوا الْقُرْآنَ بِأَصْوَاتِكُمْ</div>
 <div class=q>«Украшайте Коран своими голосами»</div>
 <div class=src>Сунан Абу Дауд, 1468</div>
 <div class=p>Красивое чтение Корана своим голосом поощряется. Однако стремление сделать голос красивее никогда не должно идти в ущерб правильному произношению букв, установленной продолжительности протяжений и правилам чтения.</div>
 <div class=hl>Пусть ваш голос подчёркивает величие Корана, а не затмевает его.</div>
"""))
S.append(page(6,"green","""
 <div class=h style="font-size:76px">Как правильно <span class=o>изучать таджвид?</span></div>
 <div class=steps>
  <div><div class=n>01</div><div><b>Исправляйте произношение букв</b><span>Освойте правильные места образования звуков каждой буквы.</span></div></div>
  <div><div class=n>02</div><div><b>Работайте над правильностью чтения</b><span>Сначала добейтесь точности, а уже затем стремитесь к беглости чтения.</span></div></div>
  <div><div class=n>03</div><div><b>Изучайте правила</b><span>Последовательно изучайте правила таджвида и учитесь применять каждое из них на практике.</span></div></div>
  <div><div class=n>04</div><div><b>Читайте преподавателю</b><span>Получайте исправления и обратную связь через непосредственное чтение преподавателю (<span style="display:inline;font-family:Amiri;font-size:30px">التلقي</span>).</span></div></div>
  <div><div class=n>05</div><div><b>Развивайте беглость чтения</b><span>Постепенно вырабатывайте регулярность, естественный ритм и уверенность в чтении.</span></div></div>
 </div>
""",moon=True))
S.append(page(7,"cream","""
 <div class=h style="font-size:54px;line-height:1.1">Сколько времени вы уделяете чтению Корана?<br><span class=o>А сколько времени — изучению того, как правильно его читать?</span></div>
 <div class=p style="font-size:29px;margin-top:20px">Освойте навык, который останется с вами на всю жизнь и будет сопровождать вас в каждом намазе, каждом чтении Корана и каждом Рамадане, по воле Аллаха.</div>
 <div class=box style="margin-top:24px;padding:28px 40px">
  <div class=t style="font-size:32px;font-weight:800">Хотите узнать, какие ошибки допускаете в чтении Корана, и научиться их исправлять?</div>
  <div class=p style="font-size:28px;margin-top:12px">Приходите на пробный урок: наша устаза послушает ваше чтение, определит ошибки и поможет вам их исправить.</div>
 </div>
 <div class=p style="font-size:29px;font-weight:700;margin-top:22px">Чтобы записаться на пробный урок, напишите в комментариях слово</div>
 <div class=cta style="font-size:54px;padding:16px 40px;margin-top:16px">«ПРОБНЫЙ»</div>
"""))
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h)
print(len(S))
