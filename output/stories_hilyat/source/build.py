import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
css=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
css=css.replace("height:1350px","height:1920px")
css+="""
.top{top:110px}
.kick{font-size:40px;letter-spacing:9px;margin-bottom:30px}
.wrap{top:240px;bottom:280px;left:80px;right:80px}
.foot{bottom:90px}
.ph{width:920px;border-radius:40px;overflow:hidden;box-shadow:0 20px 44px rgba(0,0,0,.2)}
.ph img{display:block;width:100%;height:100%;object-fit:cover}
.big{font-family:Oswald;font-weight:700;color:#E8742F;line-height:.9}
.lst{width:920px;text-align:left;margin-top:34px}
.li{display:flex;gap:22px;align-items:flex-start;background:#fff;border-radius:28px;padding:26px 32px;margin-top:18px;font-weight:700;font-size:38px;line-height:1.35;color:#1F2B28}
.green .li{background:#5c7a73;color:#fff}
.dot{flex:none;width:48px;height:48px;border-radius:50%;background:#E8742F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;margin-top:2px}
"""
def page(theme,body,moon=False):
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body class={theme}>{'<div class=moon style="top:260px"></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=wrap>{body}</div>
<div class=foot><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
CK='<span class=dot>✓</span>'
S=[
page("green",'''
 <div class=kick>Альхамдулиллях</div>
 <div class=h style="font-size:86px">Первый тираж <span class=o>полностью раскуплен!</span></div>
 <img src="c_cover.png" style="height:760px;margin-top:56px;filter:drop-shadow(0 28px 36px rgba(0,0,0,.35))">
 <div class=t style="font-size:42px;line-height:1.35;margin-top:50px;color:#E4E9E8">Спасибо каждому, кто выбрал<br>«Хильят ат-тилява»</div>
''',moon=True),
page("cream",'''
 <div class=kick>Уже пользуетесь этой книгой?</div>
 <div class=h style="font-size:84px">Поделитесь <span class=o>своим отзывом</span></div>
 <div class=t style="font-size:42px;line-height:1.45;width:900px;margin-top:34px">Оставьте здесь свой отзыв о книге: как она помогает вам <b class=o>углублять знания таджвида</b> и <b class=o>украшать чтение Корана</b>.</div>
 <div class=t style="font-size:36px;line-height:1.4;width:900px;margin-top:26px;color:#4F6F67">(Будем очень рады вашей отметке <b>@global_tajweed</b>)</div>
 <svg width="90" height="110" viewBox="0 0 90 110" style="margin-top:40px"><path d="M45 6 V92 M14 64 L45 98 L76 64" stroke="#E8742F" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div style="height:420px"></div>
'''),
page("green",'''
 <div class=kick>О книге</div>
 <div class=h style="font-size:96px">«Хильят <span class=o>ат-тилява»</span></div>
 <div class=t style="font-size:42px;margin-top:14px;color:#E4E9E8">«Украшение чтения Корана»</div>
 <img src="c_spread.png" style="width:900px;margin-top:46px;filter:drop-shadow(0 22px 30px rgba(31,43,40,.22))">
 <div class=t style="font-size:40px;line-height:1.4;width:920px;margin-top:46px">Автор: <b>доктор Рехаб<br>Мухаммад Муфид Шакаки</b><br>Под руководством<br><b class=o>шейха Аймана Сувейда</b></div>
''',moon=True),
page("cream",'''
 <div class=kick>Что внутри</div>
 <div class=h style="font-size:84px">Для глубокого <span class=o>понимания таджвида</span></div>
 <div class=lst>
  <div class=li>{CK}Подробное объяснение правил таджвида</div>
  <div class=li>{CK}Разбор тонкостей правильного чтения Корана</div>
  <div class=li>{CK}Углублённое изучение наук Корана</div>
  <div class=li>{CK}Ответы на более чем 80 вопросов о Коране</div>
 </div>
 <div class=t style="font-size:38px;line-height:1.4;margin-top:44px;color:#4F6F67">Для преподавателей таджвида<br>и для учеников</div>
'''.replace("{CK}",CK)),
page("green",'''
 <div class=kick>Новый тираж</div>
 <div class=big style="font-size:250px">10</div>
 <div class=h style="font-size:110px;margin-top:-6px">января</div>
 <div class=t style="font-size:40px;margin-top:10px;color:#E4E9E8">ин шаа Аллах</div>
 <div class=h style="font-size:64px;margin-top:60px">Хотите получить книгу <span class=o>одними из первых?</span></div>
 <div class=t style="font-size:42px;line-height:1.4;margin-top:24px">Оформите предзаказ —<br><b>напишите нашему менеджеру</b></div>
 <svg width="90" height="110" viewBox="0 0 90 110" style="margin-top:34px"><path d="M45 6 V92 M14 64 L45 98 L76 64" stroke="#E8742F" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div style="height:200px"></div>
''',moon=True),
]
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h)
print(len(S))
