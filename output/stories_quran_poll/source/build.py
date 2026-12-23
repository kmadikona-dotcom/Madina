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
css+="""
.cream .spk[gt]{background:#fff;box-shadow:0 12px 30px rgba(31,43,40,.08)}
.cream .spk[gt] .sn b{color:#1F2B28}.cream .spk[gt] .sn span{color:#E8742F}
"""
S=[
page("green",f"""
 {GT("Вопрос дня")}
 <div class=t style="font-size:44px">Вчера мы говорили о том, что Коран — это не просто книга, а <b>Слово Аллаха</b>, к которому мы можем обращаться за наставлением и утешением</div>
 <div class=rule></div>
 <div class=h style="font-size:90px">Но сегодня хочется задать вам <span class=o>один вопрос…</span></div>
""",moon=True),
page("cream",f"""
 {GT("Опрос")}
 <div class=h style="font-size:92px">Когда вы открываете Коран, <span class=o>о чём вы думаете</span> в первую очередь?</div>
 <div style="height:640px"></div>
"""),
page("green",f"""
 {GT("Путь к Корану")}
 <div class=h style="font-size:96px">У каждого из нас <span class=o>свой путь</span> к Корану</div>
 <div class=rule></div>
 <ul class=ex style="margin-top:10px">
  <li style="background:#5c7a73;color:#fff;box-shadow:none;font-size:38px">Кто-то только знакомится с арабскими буквами</li>
  <li style="background:#5c7a73;color:#fff;box-shadow:none;font-size:38px">кто-то уже читает</li>
  <li style="background:#5c7a73;color:#fff;box-shadow:none;font-size:38px">а кто-то стремится глубже понимать аяты</li>
 </ul>
 <div class=t style="font-size:46px;margin-top:30px">Но важно <b>не останавливаться на достигнутом</b></div>
""",moon=True),
page("cream",f"""
 {GT("Ваш ответ")}
 <div class=h style="font-size:84px">А что вам сейчас больше всего хотелось бы <span class=o>улучшить в отношениях с Кораном?</span></div>
 <div style="height:520px"></div>
"""),
]
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
