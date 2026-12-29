import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base.split('CSS="""',1)[1].split('"""\nN=6',1)[0]
CSS=CSS.replace("family=Oswald:wght@600;700","family=Amiri:wght@700&family=Oswald:wght@600;700")
CSS+="""
.list li{font-size:32px;padding:22px 28px 22px 88px}
.chips{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;width:920px;margin-top:40px}
.chips span{background:#fff;border-radius:40px;padding:16px 30px;font-weight:800;font-size:32px;box-shadow:0 8px 22px rgba(31,43,40,.06)}
.chips span:nth-child(odd){background:#E8742F;color:#fff}
.steps{display:flex;flex-direction:column;align-items:center;gap:0;margin-top:40px;width:820px}
.steps div{width:100%;background:#65817A;border-radius:22px;padding:22px 30px;font-weight:800;font-size:34px;display:flex;justify-content:space-between;align-items:center}
.steps div small{font-weight:600;font-size:26px;color:#D3DBD9}
.steps i{display:block;width:4px;height:26px;background:#F28A4A;margin:0 auto}
.qm{font-family:Oswald;font-size:220px;line-height:.6;color:#E8742F;height:110px}
.ar{font-family:Amiri;font-weight:700;font-size:72px;color:#4F6F67;direction:rtl;line-height:1.7}
"""
N=10
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
def li(items): return "<ul class=list>"+"".join(f"<li data-n={k}>{x}</li>" for k,x in enumerate(items,1))+"</ul>"
S=[
page(1,"green","""
 <div class=kick style="color:#F28A4A">Итоги 2026 · Намерения 2027</div>
 <div class=h style="font-size:132px">Отчёт<br><span class=o>мусульманина</span></div>
 <div class=rule></div>
 <div class=t style="font-size:40px;color:#D3DBD9">Подводим итоги года<br>и ставим намерения на новый</div>
 <div class=t style="margin-top:50px;font-size:32px;color:#D3DBD9">Листайте →</div>""",True),
page(2,"cream","""
 <div class=kick>Зачем подводить итоги?</div>
 <div class=h style="font-size:88px">Отчёт перед собой&nbsp;—<br><span class=o>это поклонение<br>сердца</span></div>
 <div class=card style="margin-top:50px">Мусульманин не проживает жизнь впустую: он <b>осознанно делает шаги к Аллаху</b>.</div>"""),
page(3,"cream","""
 <div class=h style="font-size:72px">Почему это нужно<br><span class=o>мусульманину?</span></div>
 """+li(["Чтобы увидеть своё истинное состояние перед Аллахом","Чтобы оживить иман, а не просто выполнять дела","Чтобы исправить намерение, а не считать количество дел","Чтобы не прожить жизнь в беспечности"])),
page(4,"green","""
 <div class=qm>“</div>
 <div class=h style="font-size:84px;margin-top:20px">Отчитывайте себя<br><span class=o>прежде, чем вас<br>призовут к отчёту</span></div>
 <div class=t style="font-size:32px;margin-top:30px;color:#D3DBD9">Умар ибн аль-Хаттаб,<br>да будет доволен им Аллах</div>
 <div class=rule></div>
 <div class=t style="font-size:38px">Этот отчёт — не ради контроля,<br>а ради <b class=o>возвращения к Аллаху</b></div>""",True),
page(5,"cream","""
 <div class=kick>Итоги года</div>
 <div class=h style="font-size:96px">Коран</div>
 """+li(["Как я улучшу своё чтение Корана?","Как укреплю связь с Кораном?","На какие курсы запишусь?","Какие шаги сделаю, чтобы совершенствовать чтение?","Как исправлю своё намерение?"])),
page(6,"green","""
 <div class=h style="font-size:72px">Задайте себе<br><span class=o>честные вопросы</span></div>
 """+li(["Что главное я сделала для изучения Корана в этом году?","Что больше всего мешало мне учиться?","Какого результата я достигла?","Какой урок я вынесла?","Какого уровня хочу достичь в 2027 году?"]),True),
page(7,"cream","""
 <div class=kick>Годовой отчёт</div>
 <div class=h style="font-size:80px">Оглянитесь<br><span class=o>на свой год</span></div>
 """+li(["Три главных урока года","Чему я научилась","Мои ошибки","За что я благодарю Аллаха","Грехи этого года — и как я от них очищусь"])),
page(8,"cream","""
 <div class=kick>Намерения на 2027</div>
 <div class=h style="font-size:84px">Поставьте намерение<br><span class=o>в каждой сфере</span></div>
 <div class=chips><span>Поклонение</span><span>Знания</span><span>Семья</span><span>Здоровье</span><span>Благой нрав</span><span>Родственные связи</span><span>Другие сферы</span></div>
 <div class=t style="font-size:36px;margin-top:44px">Для каждой сферы — <b>своё намерение</b><br>и <b>свои дуа</b></div>"""),
page(9,"green","""
 <div class=kick style="color:#F28A4A">Мои цели на 2027</div>
 <div class=h style="font-size:80px">Большая цель —<br><span class=o>маленькими шагами</span></div>
 <div class=steps>
  <div>Главные цели <small>на год</small></div><i></i>
  <div>Ежемесячные <small>что за месяц</small></div><i></i>
  <div>Еженедельные <small>что за неделю</small></div><i></i>
  <div>Ежедневные <small>что каждый день</small></div>
 </div>
 <div class=t style="font-size:34px;margin-top:40px;color:#D3DBD9">Постоянство в малом ведёт к большему</div>""",True),
page(10,"cream","""
 <div class=ar>إِنَّ ٱللَّهَ لَا يُغَيِّرُ مَا بِقَوۡمٍ<br>حَتَّىٰ يُغَيِّرُواْ مَا بِأَنفُسِهِمۡ</div>
 <div class=h style="font-size:64px;margin-top:24px">«Воистину, Аллах не меняет<br>положения людей,<br><span class=o>пока они не изменят<br>самих себя»</span></div>
 <div class=t style="font-size:32px;margin-top:30px;color:#65817A">Сура «Ар-Раад», 13:11</div>
 <div class=rule></div>
 <div class=t style="font-size:36px">Сохраните, чтобы подвести<br><b>итоги своего года</b></div>"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
