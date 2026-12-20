import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
css=base[base.index('CSS="""')+7:base.index('"""\nN=6')].replace("height:1350px","height:1920px")
css+="""
@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@700&display=block');
.top{top:110px}
.wrap{top:230px;bottom:270px;left:90px;right:90px}
.foot{bottom:90px}
.t{font-size:42px;line-height:1.45}
.t b{color:#E8742F}.green .t b{color:#F28A4A}
.ans{width:900px;border-radius:30px;overflow:hidden;box-shadow:0 20px 40px rgba(31,43,40,.18);margin:44px 0}
.ah{background:#4F6F67;color:#fff;font-weight:700;font-size:34px;padding:30px 40px;text-align:center}
.ab{background:#fff;color:#1F2B28;font-weight:600;font-size:48px;line-height:1.35;padding:56px 50px 60px;text-align:center}
.ex{list-style:none;width:900px;text-align:left;display:flex;flex-direction:column;gap:22px;margin:34px 0}
.ex li{background:#fff;border-radius:24px;padding:26px 30px 26px 84px;position:relative;font-weight:600;font-size:34px;line-height:1.35;box-shadow:0 8px 22px rgba(31,43,40,.06)}
.ex li:before{content:"";position:absolute;left:32px;top:36px;width:22px;height:22px;border-radius:50%;background:#E8742F}
.ayah{width:900px;background:#4F6F67;color:#fff;border-radius:32px;padding:50px 52px;margin-top:40px;font-weight:600;font-size:48px;line-height:1.5;text-align:center;position:relative}
.ayah .q{font-family:Amiri,serif;font-size:150px;line-height:.5;color:#F28A4A;display:block;height:60px}
.src{font-weight:800;font-size:26px;letter-spacing:4px;color:#D3DBD9;margin-top:30px;text-transform:uppercase}
.ask{width:900px;height:330px;border:4px dashed #ACADA7;border-radius:32px;margin-top:50px}
.small{font-size:34px;opacity:.8}
"""
def page(theme,body,moon=False):
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body class={theme}>{'<div class=moon style="top:230px"></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=wrap>{body}</div>
<div class=foot><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
S=[
page("cream","""
 <div class=kick>Ваши ответы</div>
 <div class=t>Недавно мы задавали вам вопрос:</div>
 <div class=h style="font-size:76px;margin-top:22px">Как жить <span class=o>сбалансированно</span>, уделяя время как мирским делам, так и духовному развитию?</div>
 <div class=t style="margin-top:44px">И одна из наших подписчиц поделилась таким ответом:</div>
 <div class=ans><div class=ah>оставляйте ваши ответы 👇</div><div class=ab>Если на первом месте Аллах. Тогда всё возможно</div></div>
"""),
page("green","""
 <div class=h style="font-size:104px">И знаете,<br><span class=o>это действительно так!</span></div>
 <div class=rule></div>
 <div class=t style="font-size:46px">Когда мы ставим <b>Аллаха на первое место</b>, многое в нашей жизни постепенно встаёт на свои места</div>
""",moon=True),
page("cream","""
 <div class=t>Задумайтесь: ведь это проявляется даже</div>
 <div class=h style="font-size:72px;margin-top:10px">в самых обычных <span class=o>повседневных делах</span></div>
 <div class=t style="font-size:36px;margin-top:26px;align-self:flex-start;margin-left:40px">Например:</div>
 <ul class=ex style="margin-top:16px">
  <li>мы подстраиваем свои планы под время намаза, а не намаз под свои планы</li>
  <li>сначала уделяем время чтению Корана, а потом переходим к другим делам</li>
  <li>совершаем намаз вовремя, даже если к нам пришли гости или у нас много дел</li>
 </ul>
 <div class=t style="font-size:36px">Казалось бы, такие простые решения, но именно <b>из них складывается наша жизнь</b></div>
"""),
page("green","""
 <div class=t style="font-size:44px">А иногда это требует от нас гораздо большего:</div>
 <div class=h style="font-size:78px;margin-top:24px">отказаться от чего-то, что <span class=o>противоречит нашим религиозным принципам</span>, даже если это непросто</div>
 <div class=rule></div>
 <div class=t style="font-size:40px;color:#E4E9E8">И здесь важно помнить:</div>
 <div class=card style="margin-top:24px;text-align:center;font-size:40px;line-height:1.45">когда мы выбираем <b style="color:#F7C9A8">довольство Аллаха</b>, мы не остаёмся без Его помощи</div>
""",moon=True),
page("cream","""
 <div class=kick>Всевышний Аллах говорит</div>
 <div class=ayah><span class=q>“</span>А тому, кто боится Аллаха, Он создаёт выход из положения и наделяет его уделом оттуда, откуда он даже не предполагает. Тому, кто уповает на Аллаха, достаточно Его
  <div class=src>Сура «Ат-Таляк», 65:2–3</div></div>
"""),
page("green","""
 <div class=t style="font-size:38px">Именно поэтому, возможно, ответ на вопрос о том, как найти баланс между этой жизнью и Последней, гораздо ближе, чем нам кажется</div>
 <div class=h style="font-size:66px;margin-top:36px">Не пытаться вместить поклонение в оставшееся свободное время, а <span class=o>выстраивать свою жизнь так, чтобы в ней всегда было место для Аллаха</span></div>
 <div class=rule></div>
 <div class=t style="font-size:36px">Ведь когда наши приоритеты расставлены правильно, мы учимся уделять внимание и мирским обязанностям, и тому, что принесёт нам пользу в Последней жизни</div>
""",moon=True),
page("cream","""
 <div class=kick>Вопрос к вам</div>
 <div class=h style="font-size:72px;line-height:1.15">Бывали ли в вашей жизни ситуации, когда вы выбирали <span class=o>довольство Аллаха</span> вместо мирских благ или собственных желаний?</div>
 <div class=t style="font-size:42px;margin-top:34px">И как этот выбор повлиял<br>на вашу жизнь?</div>
 <div style="height:380px"></div>
"""),
]
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
