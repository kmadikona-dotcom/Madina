import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
CSS+="""
.ph{width:920px;border-radius:36px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.18)}
.ph img{display:block;width:100%;height:100%;object-fit:cover}
.big{font-family:Oswald;font-weight:700;color:#E8742F;line-height:.9}
.lst{width:900px;text-align:left;margin-top:30px}
.li{display:flex;gap:22px;align-items:flex-start;background:#fff;border-radius:26px;padding:24px 30px;margin-top:16px;font-weight:700;font-size:34px;line-height:1.35;color:#1F2B28;box-shadow:0 10px 26px rgba(31,43,40,.07)}
.green .li{background:#5c7a73;color:#fff;box-shadow:none}
.dot{flex:none;width:44px;height:44px;border-radius:50%;background:#E8742F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:800;margin-top:2px}
.qt{border-left:6px solid #E8742F;padding:6px 0 6px 28px;text-align:left;width:900px;font-weight:800;font-size:40px;line-height:1.3;margin-top:34px}
.chipq{display:inline-flex;align-items:center;gap:14px;background:#4F6F67;color:#fff;border-radius:999px;padding:16px 30px;font-weight:800;font-size:30px}
"""
N=10
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N:02d}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
CK='<span class=dot>✓</span>'
S=[
page(1,"green",'''
 <div class=ph style="height:640px"><img src="founder.jpg" style="object-position:50% 38%"></div>
 <div class=kick style="margin-top:44px">Второй тираж</div>
 <div class=h style="font-size:84px"><span class=o>«Иллюстрированный таджвид»</span> снова в наличии</div>
 <div class=t style="font-size:36px;color:#E4E9E8;margin-top:22px">но на этот раз — всего <b style="color:#F28A4A">2 000 экземпляров</b></div>
''',moon=True),
page(2,"cream",'''
 <img src="c_illus.png" style="height:520px;filter:drop-shadow(0 22px 30px rgba(31,43,40,.25))">
 <div class=kick style="margin-top:40px">С 2022 года</div>
 <div class=t style="font-size:40px;width:900px">В 2022 году мы перевели на русский язык и издали знаменитый труд <b>шейха Аймана Сувейда</b>, посвятившего изучению науки таджвида <b class=o>40 лет жизни</b>, — книгу <b class=o>«Иллюстрированный таджвид»</b></div>
'''),
page(3,"green",'''
 <div class=kick>Официально</div>
 <div class=h style="font-size:76px">Единственные, кому шейх <span class=o>дал разрешение</span></div>
 <div class=rule></div>
 <div class=t style="font-size:38px;width:900px;color:#E4E9E8">Global Tajweed — единственная компания, получившая от шейха Аймана Сувейда официальное разрешение:</div>
 <div class=lst>
  <div class=li>{CK}издавать эту книгу</div>
  <div class=li>{CK}проводить по ней курсы</div>
  <div class=li>{CK}использовать уроки, записанные самим шейхом</div>
 </div>
'''.replace("{CK}",CK),moon=True),
page(4,"cream",'''
 <div class=kick>Первый тираж</div>
 <div class=h style="font-size:80px">Был <span class=o>полностью распродан</span></div>
 <div class=rule></div>
 <div class=t style="font-size:38px;width:900px">Это значит, что каждая из этих книг сейчас помогает человеку:</div>
 <div class=lst>
  <div class=li>{CK}глубоко изучать таджвид</div>
  <div class=li>{CK}исправлять махраджи и читать Коран без ошибок</div>
 </div>
 <div class=h style="font-size:64px;margin-top:46px">И вот…</div>
'''.replace("{CK}",CK)),
page(5,"green",'''
 <div class=ph style="height:500px"><img src="pack_illus.jpg" style="object-position:50% 45%"></div>
 <div class=t style="font-size:38px;color:#E4E9E8;margin-top:40px">По воле Аллаха мы выпустили второй тираж,<br>но на этот раз —</div>
 <div class=big style="font-size:190px;margin-top:6px">2 000</div>
 <div class=h style="font-size:56px;margin-top:6px">экземпляров</div>
''',moon=True),
page(6,"cream",'''
 <div class=kick>Об авторе</div>
 <div class=h style="font-size:78px">Чем особенна <span class=o>эта книга?</span></div>
 <div class=rule></div>
 <div class=t style="font-size:38px;width:900px">Её автор — <b class=o>Айман Рушди Сувейд</b>: чтец, учёный, специалист по десяти кыраатам.</div>
 <div class=qt>Цепочка передачи (иснад) в его иджазе считается <span class=o>самой короткой</span> среди ныне живущих чтецов и учёных мира</div>
'''),
page(7,"green",'''
 <div class=kick>Иснад</div>
 <div class=big style="font-size:330px">28</div>
 <div class=h style="font-size:58px;margin-top:8px">человек в цепочке</div>
 <div class=rule></div>
 <div class=t style="font-size:38px;width:900px;color:#E4E9E8">Между доктором Айманом Рушди Сувейдом и Пророком ﷺ в цепочке передачи всего 28 человек.<br><br>Такой цепочки нет ни у одного из ныне живущих чтецов-учёных.</div>
''',moon=True),
page(8,"cream",'''
 <div class=kick>Что внутри</div>
 <div class=h style="font-size:76px"><span class=o>100%</span> правил таджвида</div>
 <div class=ph style="height:420px;width:860px;margin-top:34px;background:#F9F8FB"><img src="head.png" style="object-fit:contain"></div>
 <div class=t style="font-size:36px;width:900px;margin-top:30px">Махраджи наглядно показаны на <b class=o>иллюстрациях</b></div>
 <div class=chipq style="margin-top:24px">По QR-кодам — правильное чтение для исправления ошибок</div>
'''),
page(9,"green",'''
 <div class=kick>Для кого</div>
 <div class=h style="font-size:72px">Кому стоит <span class=o>приобрести</span> книгу?</div>
 <div class=lst style="margin-top:40px">
  <div class=li><span class=dot>1</span>устазам, которые преподают в мечетях и онлайн</div>
  <div class=li><span class=dot>2</span>ученикам, идущим путём Корана</div>
  <div class=li><span class=dot>3</span>студентам медресе и университетов</div>
  <div class=li><span class=dot>4</span>каждому, кто хочет изучить таджвид</div>
 </div>
''',moon=True),
page(10,"cream",'''
 <img src="c_illus.png" style="height:420px;filter:drop-shadow(0 22px 30px rgba(31,43,40,.25))">
 <div class=t style="font-size:40px;width:900px;margin-top:34px">Если вы мечтаете читать Коран так, как читал его <b>Пророк ﷺ</b>, —</div>
 <div class=h style="font-size:72px;margin-top:12px">эта книга <span class=o>для вас</span></div>
 <div class=t style="font-size:32px;margin-top:30px">Чтобы заказать, напишите в комментариях</div>
 <div class=cta style="font-size:50px;padding:24px 40px">ИЛЛЮСТРИРОВАННЫЙ ТАДЖВИД</div>
'''),
]
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
