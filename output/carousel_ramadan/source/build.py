import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
css=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
css+="""
.items{width:920px;display:flex;flex-direction:column;gap:34px;margin-top:56px}
.it{display:flex;align-items:center;gap:34px;background:var(--li);border-radius:30px;padding:46px 44px;text-align:left}
.cream .it{--li:#fff;box-shadow:0 10px 26px rgba(31,43,40,.07)}
.green .it{--li:#65817A}
.it .n{font-family:Oswald;font-weight:700;font-size:96px;line-height:1;color:#E8742F;width:90px;text-align:center;flex:0 0 auto}
.green .it .n{color:#F28A4A}
.it .x{font-weight:700;font-size:44px;line-height:1.28}
.it .x small{display:block;font-weight:500;font-size:27px;opacity:.75;margin-top:6px}
.big9{font-family:Oswald;font-weight:700;font-size:300px;line-height:.85;color:#F28A4A}
"""
N=6
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>0{i} / 0{N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
def items(lst):
    return "<div class=items>"+"".join(f'<div class=it><span class=n>{n}</span><span class=x>{t}</span></div>' for n,t in lst)+"</div>"
S=[
page(1,"green",f"""
 <div class=big9>9</div>
 <div class=h style="font-size:108px;margin-top:10px">вещей, которые<br>стоит сделать<br><span class=o>до Рамадана</span></div>
 <div class=t style="font-size:34px;color:#D3DBD9;margin-top:44px">Листайте →</div>
""",moon=True),
page(2,"cream",f"""
 <div class=kick>Подготовка к Рамадану</div>
 <div class=h style="font-size:80px">Начните <span class=o>уже сейчас</span></div>
 {items([(1,"Восполнить пропущенные дни поста"),(2,"Выработать привычку ежедневно читать Коран"),(3,"Записать свои намерения на Рамадан")])}
"""),
page(3,"green",f"""
 <div class=kick style="color:#F28A4A">Подготовка к Рамадану</div>
 <div class=h style="font-size:80px">Подготовьте <span class=o>сердце</span></div>
 {items([(4,"Составить список дуа"),(5,"Запланировать садака"),(6,"Поработать над качеством своего намаза")])}
""",moon=True),
page(4,"cream",f"""
 <div class=kick>Подготовка к Рамадану</div>
 <div class=h style="font-size:70px">Станьте <span class=o>ближе к Аллаху</span></div>
 {items([(7,"Совершить искреннее покаяние (тауба)"),(8,"Выучить новую суру"),(9,"Сократить время, проводимое в телефоне")])}
"""),
page(5,"green",f"""
 <div class=h style="font-size:92px">Сохраните,<br><span class=o>чтобы не забыть</span></div>
 <div class=t style="font-size:36px;margin-top:40px;color:#E4E9E8">и отправьте тем, с кем хотите<br>встретить Рамадан вместе</div>
 <div class=card style="margin-top:50px;text-align:center;font-size:32px;background:#65817A">«Тот, кто указал на благое, получит награду, подобную награде совершившего его»<div style="font-size:24px;opacity:.75;margin-top:14px;letter-spacing:2px">МУСЛИМ</div></div>
""",moon=True),
page(6,"cream",f"""
 <div class=kick>Сёстры</div>
 <div class=t style="font-size:38px;line-height:1.45">если вы хотите <b>улучшить своё чтение Корана</b>, исправить ошибки и научиться читать более правильно и уверенно —</div>
 <div class=h style="font-size:66px;margin-top:40px">приглашаем вас на курс</div>
 <div class=h style="font-size:104px;color:#E8742F;margin-top:6px">«Путь к Корану»</div>
 <div class=t style="font-size:34px;margin-top:44px">Чтобы узнать подробности, пишите в комментариях</div>
 <div class=cta>«КОРАН»</div>
"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
