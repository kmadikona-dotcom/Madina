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
 <div class=kick>Долгожданная новость</div>
 <div class=h style="font-size:92px">«Иллюстрированный <span class=o>таджвид»</span> снова в наличии!</div>
 <div class=ph style="height:820px;margin-top:50px"><img src="founder_b.jpg" style="object-position:50% 40%"></div>
''',moon=True),
page("cream",'''
 <div class=kick>С 2022 года</div>
 <div class=h style="font-size:80px">Первый тираж был <span class=o>полностью распродан</span></div>
 <img src="c_illus.png" style="height:600px;margin-top:50px;filter:drop-shadow(0 24px 32px rgba(31,43,40,.25))">
 <div class=t style="font-size:52px;line-height:1.3;width:920px;margin-top:50px">Знаменитый труд шейха<br><b class=o>Аймана Рушди Сувейда</b><br>на русском языке</div>
'''),
page("green",'''
 <div class=ph style="height:860px"><img src="packs_c.jpg" style="object-position:50% 50%"></div>
 <div class=h style="font-size:72px;margin-top:50px">Новый <span class=o>ограниченный</span><br>тираж</div>
 <div class=big style="font-size:230px;margin-top:14px">2 000</div>
 <div class=h style="font-size:66px;margin-top:6px">экземпляров</div>
''',moon=True),
page("cream",'''
 <div class=kick>Официально</div>
 <div class=h style="font-size:86px;line-height:1.25">Единственные, кому<br>шейх <span class=o>дал разрешение</span></div>
 <div class=rule></div>
 <div class=t style="font-size:44px;width:920px">Global Tajweed — единственная компания, получившая от шейха Аймана Рушди Сувейда разрешение:</div>
 <div class=lst>
  <div class=li>{CK}издавать эту книгу</div>
  <div class=li>{CK}проводить по ней курсы</div>
  <div class=li>{CK}использовать уроки, записанные самим шейхом</div>
 </div>
'''.replace("{CK}",CK).replace("class=li>","class=li style=\"font-size:44px\">")),
page("green",'''
 <div class=kick>Что внутри</div>
 <div class=h style="font-size:100px"><span class=o>100%</span> правил таджвида</div>
 <div class=ph style="height:540px;margin-top:44px;background:#F9F8FB"><img src="head.png" style="object-fit:contain"></div>
 <div class=lst>
  <div class=li>{CK}махраджи наглядно на иллюстрациях</div>
  <div class=li>{CK}QR-коды с правильным чтением</div>
 </div>
'''.replace("{CK}",CK).replace("class=li>","class=li style=\"font-size:46px;padding:30px 34px\">"),moon=True),
page("cream",'''
 <div class=kick>Тираж ограничен</div>
 <div class=h style="font-size:84px">Успейте <span class=o>приобрести</span> свой экземпляр</div>
 <img src="c_illus.png" style="height:520px;margin-top:46px;filter:drop-shadow(0 24px 32px rgba(31,43,40,.25))">
 <div class=t style="font-size:50px;margin-top:44px">Всего <b class=o>2 000 экземпляров</b></div>
 <div class=t style="font-size:44px;margin-top:30px">Переходите по ссылке</div>
 <svg width="80" height="100" viewBox="0 0 80 100" style="margin-top:14px"><path d="M40 6 V84 M14 60 L40 88 L66 60" fill="none" stroke="#E8742F" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div style="height:200px"></div>
'''),
]
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
