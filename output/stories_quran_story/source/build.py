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
S=[
page("green","""
 <div class=kick>Коран меняет жизни</div>
 <div class=h style="font-size:96px;line-height:1.08">Как я избавилась <span class=o>от беспокойства</span> и начала жить продуктивной жизнью</div>
 <div class=rule></div>
 <div class=t style="font-size:42px">Сегодня делимся историей нашей читательницы — о том, как Коран <b>изменил её жизнь</b></div>
 <div class=sig style="margin-top:50px">Зайтуна, 20 лет</div>
""",moon=True),
page("cream","""
 <div class=step>История Зайтуны · 1</div>
 <div class=h style="font-size:96px">Когда тревога <span class=o>мешает жить</span></div>
 <div class=qt><span class=qm>“</span>Очень трудно быть продуктивным, когда ты постоянно находишься в состоянии тревожности. Сколько бы сил ты ни прилагал к делу, как усердно бы ни учился, заканчивается тем, что ты начинаешь <b style="color:#E8742F">паниковать в самый ответственный момент</b></div>
"""),
page("green","""
 <div class=step>История Зайтуны · 2</div>
 <div class=t style="font-size:50px;line-height:1.45">Большую часть своей жизни так я вела себя в стрессовых ситуациях.</div>
 <div class=rule></div>
 <div class=h style="font-size:78px">Даже самый лёгкий экзамен <span class=o>пугал меня так</span>, что я не могла сосредоточиться и нормально ответить</div>
""",moon=True),
page("cream","""
 <div class=step>История Зайтуны · 3</div>
 <div class=t style="font-size:46px">И каким-то образом это всё изменилось, когда</div>
 <div class=h style="font-size:82px;margin-top:24px">Коран перестал быть просто книгой, которую я читаю, и стал <span class=o>книгой, которая разговаривает со мной</span></div>
 <div class=rule></div>
 <div class=t style="font-size:48px">Коран стал моим <b>пристанищем и другом</b></div>
"""),
page("green","""
 <div class=step>История Зайтуны · 4</div>
 <div class=t style="font-size:46px">Когда беспокойство одолевает меня, я произношу</div>
 <div class=h style="font-size:84px;margin-top:16px">дуа пророка <span class=o>Мусы</span></div>
 <div class=qt>
  <div class=ar>رَبِّ اشْرَحْ لِي صَدْرِي<br>وَيَسِّرْ لِي أَمْرِي<br>وَاحْلُلْ عُقْدَةً مِّن لِّسَانِي<br>يَفْقَهُوا قَوْلِي</div>
  «Господи! Раскрой для меня мою грудь! Облегчи мою миссию! Развяжи узел на моём языке, чтобы они могли понять мою речь»
  <div class=src>Сура «Та Ха», 20:25–28</div></div>
""",moon=True),
page("cream","""
 <div class=step>История Зайтуны · 5</div>
 <div class=h style="font-size:96px">Эффект этих аятов <span class=o>невероятен</span></div>
 <div class=rule></div>
 <div class=t style="font-size:46px">То, что казалось для меня невозможным, вдруг оказывается <b>реальным и лёгким</b></div>
 <div class=qt style="margin-top:56px"><span class=qm>“</span>Не недооценивайте силу слов Аллаха. Если вы не верите в себя, поверьте, что <b style="color:#E8742F">Коран может изменить вас</b> и укрепить как продуктивного мусульманина
  <div class=sig style="margin-top:26px;font-size:26px">Зайтуна, 20 лет</div></div>
"""),
page("green","""
 <div class=kick>А теперь — главное</div>
 <div class=h style="font-size:84px">Не нужно искать решение своих проблем <span class=o>разными путями</span></div>
 <div class=rule></div>
 <div class=t style="font-size:46px">Аллах уже ниспослал нам Свою Книгу — и <b>все ответы уже в ней</b></div>
 <div class=t style="font-size:42px;margin-top:34px;color:#E4E9E8">Даже просто читая Коран, мы обретаем то спокойствие, которое ищем</div>
 <div class=qt>
  <div class=ar>أَلَا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ</div>
  «Воистину, сердца успокаиваются при поминании Аллаха»
  <div class=src>Сура «Ар-Раад», 13:28</div></div>
""",moon=True),
page("cream","""
 <div class=kick>Ваша очередь</div>
 <div class=h style="font-size:92px">Пусть Коран станет <span class=o>и вашим другом</span></div>
 <div class=rule></div>
 <div class=t style="font-size:44px">Начните свой путь к Корану уже сегодня — научитесь читать правильно и уверенно</div>
 <div class=t style="font-size:38px;margin-top:50px">Напишите в Direct слово</div>
 <div class=cta style="margin-top:26px">КОРАН</div>
 <div style="height:200px"></div>
"""),
]
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
