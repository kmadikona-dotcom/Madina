import pathlib
D=pathlib.Path(__file__).parent
I="file://"+str((D/"../yr26/img").resolve())+"/"
CSS="""@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Lora:ital,wght@1,500;1,600&family=Oswald:wght@500;600;700&family=Montserrat:wght@500;600;700;800&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:Montserrat,sans-serif;position:relative;background:var(--bg);color:var(--ink)}
.cream{--bg:#F7F3EC;--ink:#1F2B28;--soft:#65817A}
.green{--bg:#4F6F67;--ink:#fff;--soft:#D3DBD9}
.badge{position:absolute;top:170px;left:80px;z-index:5;display:flex;align-items:center;gap:16px;font-weight:800;font-size:30px}
.badge i{width:64px;height:64px;border-radius:50%;background:#4F6F67;border:3px solid #fff;display:flex;align-items:center;justify-content:center;font-style:normal;font-family:Oswald;color:#fff;font-size:26px}
.green .badge i{background:#F28A4A}
.pg{position:absolute;top:184px;right:80px;z-index:5;font-family:Oswald;font-size:34px;color:#E8742F}
.foot{position:absolute;bottom:170px;left:0;right:0;text-align:center;font-weight:800;font-size:24px;letter-spacing:9px;color:var(--soft);z-index:5}
.onph .foot,.onph .badge{color:#fff}
.bg{position:absolute;inset:0;z-index:0}.bg img{width:100%;height:100%;object-fit:cover}
.shade{position:absolute;inset:0;z-index:1}
.wrap{position:absolute;left:80px;right:80px;z-index:3;display:flex;flex-direction:column}
.k{font-weight:800;font-size:32px;letter-spacing:8px;text-transform:uppercase;color:#E8742F}
.green .k{color:#F28A4A}
.h{font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:1.02}
.o{color:#E8742F}.green .o{color:#F28A4A}
.big{font-family:Oswald;font-weight:700;line-height:.9;color:#E8742F}.green .big{color:#F28A4A}
.t{font-weight:600;font-size:42px;line-height:1.4}
.it{font-family:Lora;font-style:italic;font-weight:600}
.ph{border-radius:34px;overflow:hidden;box-shadow:0 20px 44px rgba(0,0,0,.22)}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.pill{display:inline-flex;align-items:center;gap:16px;border-radius:60px;padding:16px 34px;font-weight:800;font-size:36px}
"""
N=11
def page(i,theme,body,extra=""):
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class="{theme}{" onph" if "class=bg" in extra else ""}">{extra}
<div class=badge><img src="{I}logo.png" style="width:76px;height:76px;border-radius:50%;border:3px solid #fff">global_tajweed</div><div class=pg>{i:02d}/{N:02d}</div>
{body}<div class=foot>ИТОГИ 2026 · GLOBAL TAJWEED</div></body></html>"""
def ph(n,w,h,st="",pos="center"): return f'<div class=ph style="width:{w}px;height:{h}px;{st}"><img src="{I}{n}.png" style="object-position:{pos}"></div>'
BG=lambda n,pos="center": f'<div class=bg><img src="{I}{n}.png" style="object-position:{pos}"></div>'
S=[
# 1 full-bleed cover
page(1,"green",f"""
<div class=wrap style="bottom:300px">
 <div class=k>Global Tajweed · итоги года</div>
 <div class=big style="font-size:330px;color:transparent;-webkit-text-stroke:6px #F28A4A;margin-top:6px;font-size:250px">2026</div>
 <div class=h style="font-size:84px;color:#fff;margin-top:10px">Чего мы достигли<br><span class=o>вместе?</span></div>
 <div class=pill style="background:#fff;color:#1F2B28;margin-top:40px;align-self:flex-start">Смотрите дальше →</div>
</div>""",f'<div class=bg><img src="{I}001-006.png" style="position:absolute;top:-240px;left:0;width:1080px;height:1800px"></div>'+'<div class=shade style="background:linear-gradient(180deg,rgba(31,43,40,.4) 0px,rgba(31,43,40,0) 300px,rgba(31,43,40,0) 820px,#3F5A53 1060px,#3F5A53 100%)"></div>'),
# 2 five years — ring
page(2,"cream",f"""
<div class=wrap style="top:330px;bottom:300px;align-items:center;justify-content:center;text-align:center">
 <div style="width:560px;height:560px;border-radius:50%;border:16px solid #E8742F;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff">
  <div class=big style="font-size:280px">5</div><div class=h style="font-size:70px">лет</div></div>
 <div class=h style="font-size:72px;margin-top:40px">на пути <span class=o>знаний</span></div>
 <div style="display:flex;flex-direction:column;gap:18px;width:900px;margin-top:44px">
  {''.join(f'<div style="display:flex;align-items:center;gap:24px;background:#4F6F67;color:#fff;border-radius:30px;padding:24px 30px;text-align:left;font-weight:800;font-size:38px"><b style="flex:none;width:72px;height:72px;border-radius:50%;background:#F28A4A;font-family:Oswald;font-size:42px;display:flex;align-items:center;justify-content:center">{n}</b>{t}</div>' for n,t in [(1,"Издано 5 книг"),(2,"Разработано 2 углублённых курса"),(3,"Развиваемся в 3 направлениях: Коран, сира и арабский язык")])}
 </div>
</div>"""),
# 3 12000 — photo grid top, number bottom
page(3,"green",f"""
<div style="position:absolute;top:260px;left:0;right:0;display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:0 80px;z-index:2">
 {''.join(ph(n,453,430,"border-radius:28px") for n in ["004-042","004-045","004-048","004-051"])}
</div>
<div class=wrap style="bottom:290px">
 <div class=k>Наши книги нашли своих читателей</div>
 <div class=big style="font-size:230px;margin-top:14px">≈12 000</div>
 <div class=t style="color:#fff;margin-top:10px"><b>экземпляров</b> книг продано за 2026 год</div>
</div>"""),
# 4 300 — photo top, cream sheet
page(4,"cream",f"""
<div class=wrap style="bottom:290px;background:#fff;left:50px;right:50px;border-radius:44px;padding:54px 50px;box-shadow:0 -10px 40px rgba(0,0,0,.2)">
 <div class=k>Наш общий вклад в образование</div>
 <div style="display:flex;align-items:flex-end;gap:24px;margin-top:16px"><div class=big style="font-size:220px">≈300</div><div class=h style="font-size:64px;margin-bottom:18px">книг<br>подарено</div></div>
 <div class=t style="margin-top:20px">медресе, мечетям и детским домам. В этом благом деле участвовали и наши читатели.</div>
</div>""",BG("005-059","center 30%")+'<div class=shade style="background:linear-gradient(180deg,rgba(31,43,40,.7),rgba(31,43,40,0) 22%,rgba(31,43,40,0) 70%,rgba(31,43,40,.8) 100%)"></div>'),
# 5 learn together — tilted photos + stickers
page(5,"green",f"""
<div class=wrap style="top:310px;bottom:290px;align-items:center">
 <div class=h style="font-size:110px;text-align:center">Учимся<br><span class=o>вместе</span></div>
 <div style="position:relative;width:920px;height:780px;margin-top:40px">
  <div style="position:absolute;left:0;top:30px;transform:rotate(-5deg)">{ph("010-103",500,640,"border:10px solid #fff")}</div>
  <div style="position:absolute;right:0;top:120px;transform:rotate(5deg)">{ph("006-067",460,600,"border:10px solid #fff")}</div>
  <div style="position:absolute;left:250px;bottom:-30px;background:#E8742F;color:#fff;border-radius:34px;padding:22px 36px;transform:rotate(-3deg);text-align:left;box-shadow:0 14px 30px rgba(0,0,0,.25)"><div class=big style="color:#fff;font-size:110px">≈1 000</div><div style="font-weight:800;font-size:34px">учеников</div></div>
 </div>
 <div class=t style="text-align:center;margin-top:70px;color:#fff">изучают с нами таджвид и арабский язык<br><b style="color:#F28A4A">≈200 уроков</b> за год в наших открытых чатах</div>
</div>"""),
# 6 courses — two tall color blocks
page(6,"cream",f"""
<div class=wrap style="top:310px;bottom:290px;gap:30px">
 <div class=k>Наши курсы</div>
 <div class=h style="font-size:100px;margin-top:-10px">Растём<br><span class=o>и развиваемся</span></div>
 <div style="position:relative;background:#4F6F67;color:#fff;border-radius:40px;padding:50px 50px;overflow:hidden">
  <div style="position:absolute;right:-20px;top:-30px;font-family:Amiri;font-weight:700;font-size:230px;color:#65817A;direction:rtl">تجويد</div>
  <div style="position:relative"><div class=k style="color:#F28A4A">Курс таджвида</div><div class=big style="font-size:150px;color:#fff;margin-top:10px">3 года</div><div class=t style="margin-top:14px">обучаем учеников и постоянно совершенствуем методику</div></div></div>
 <div style="position:relative;background:#E8742F;color:#fff;border-radius:40px;padding:50px 50px;overflow:hidden">
  <div style="position:absolute;right:-20px;top:-30px;font-family:Amiri;font-weight:700;font-size:230px;color:#F0935A;direction:rtl">عربي</div>
  <div style="position:relative"><div class=k style="color:#fff">Курс арабского языка</div><div class=big style="font-size:150px;color:#fff;margin-top:10px">до B1</div><div class=t style="margin-top:14px">методисты совершенствуют программу, чтобы курс стал по-настоящему востребованным</div></div></div>
</div>"""),
# 7 meetings — polaroids
page(7,"green",f"""
<div class=wrap style="top:300px;bottom:290px;align-items:center">
 <div class=h style="font-size:92px;text-align:center">Встречи<br><span class=o>и технологии</span></div>
 <div style="display:flex;gap:26px;margin-top:50px">
  <div style="background:#fff;padding:18px 18px 26px;border-radius:14px;transform:rotate(-3deg);box-shadow:0 18px 40px rgba(0,0,0,.25)">{ph("meet",410,560,"border-radius:6px;box-shadow:none")}<div class=it style="color:#1F2B28;font-size:36px;margin-top:16px;text-align:center">живое общение</div></div>
  <div style="background:#fff;padding:18px 18px 26px;border-radius:14px;transform:rotate(3deg);box-shadow:0 18px 40px rgba(0,0,0,.25);margin-top:60px">{ph("011-111",410,560,"border-radius:6px;box-shadow:none")}<div class=it style="color:#1F2B28;font-size:36px;margin-top:16px;text-align:center">новые VR-ролики</div></div>
 </div>
 <div style="display:flex;gap:40px;margin-top:70px;align-items:center">
  <div style="text-align:center"><div class=big style="font-size:150px">1</div><div style="font-weight:800;font-size:32px">офлайн-встреча</div></div>
  <div style="width:3px;height:150px;background:#8CA19C"></div>
  <div style="text-align:center"><div class=big style="font-size:150px">3</div><div style="font-weight:800;font-size:32px">ярмарки</div></div>
 </div>
</div>"""),
# 8 team — big number + list
page(8,"cream",f"""
<div class=wrap style="top:330px;bottom:290px;justify-content:center">
 <div class=k>Наша команда выросла</div>
 <div class=big style="font-size:460px;margin-top:10px;line-height:.85">≈20</div>
 <div class=h style="font-size:80px">преподавателей</div>
 <div style="width:200px;height:10px;border-radius:5px;background:#E8742F;margin:50px 0"></div>
 <div class=t style="font-size:44px;line-height:1.7">а также отделы<br><b>маркетинга и продаж</b><br>и <b>логистики</b>, чтобы ваши книги<br>и знания доходили до вас</div>
</div>"""),
# 9 books — timeline
page(9,"green",f"""
<div class=wrap style="top:290px;bottom:280px;justify-content:center">
 <div class=h style="font-size:86px">Пять книг —<br><span class=o>пять историй</span></div>
 <div style="position:relative;margin-top:40px;padding-left:30px">
  <div style="position:absolute;left:62px;top:40px;bottom:40px;width:4px;background:#8CA19C"></div>
  {''.join(f'<div style="position:relative;display:flex;align-items:center;gap:28px;margin-bottom:20px"><b style="flex:none;width:68px;height:68px;border-radius:50%;background:#F28A4A;color:#fff;font-family:Oswald;font-size:34px;display:flex;align-items:center;justify-content:center;z-index:1">{k+1:02d}</b><img src="{I}{n}.png" style="flex:none;width:150px;height:150px;border-radius:24px;object-fit:cover"><div><div style="font-weight:800;font-size:36px;line-height:1.2">{t}</div><div style="font-weight:600;font-size:28px;color:#D3DBD9;margin-top:6px;line-height:1.3">{d}</div></div></div>' for k,(n,t,d) in enumerate([("014-154","Арабский язык: Мединский курс","наш первый изданный комплект"),("015-159","Иллюстрированный таджвид","10 000 экземпляров за год"),("016-173","Комплект «Джуз Амма»","учебник и рабочая тетрадь"),("017-178","Детский таджвид","интерес детей к Корану"),("018-186","Украшение чтения Корана","новинка года на двух языках")]))}
 </div>
</div>"""),
# 10 dua
page(10,"green",f"""
<div class=wrap style="top:310px;bottom:290px;align-items:center;text-align:center;justify-content:center">
 <div style="display:flex;gap:24px">
  <div style="transform:rotate(-4deg)">{ph("014-151",400,520,"border:10px solid #fff","center top")}</div>
  <div style="transform:rotate(4deg);margin-top:50px">{ph("015-162",400,520,"border:10px solid #fff")}</div>
 </div>
 <div class=h style="font-size:96px;margin-top:60px">Это наше<br><span class=o>общее достижение!</span></div>
 <div style="font-family:Amiri;font-weight:700;font-size:76px;color:#F28A4A;margin-top:30px;direction:rtl">تَقَبَّلَ اللَّهُ مِنَّا وَمِنْكُمْ</div>
 <div class=it style="font-size:42px;color:#fff;margin-top:16px;line-height:1.4">Да примет Аллах от нас и от вас!<br>Пусть Он сделает наши знания<br>полезными и дарует в них баракат. Амин</div>
</div>"""),
# 11 CTA
page(11,"cream",f"""
<div class=wrap style="top:320px;bottom:290px;align-items:center;justify-content:center;text-align:center">
 <div class=t>В честь Рамадана<br><b>Global Tajweed дарит</b></div>
 <div style="position:relative;margin-top:30px;width:620px;height:620px;border-radius:50%;background:#4F6F67;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff">
  <div class=big style="font-size:300px;color:#F28A4A">100</div><div class=h style="font-size:56px">мест</div>
</div>
 <div class=h style="font-size:60px;margin-top:40px">на онлайн-курс <span class=o>«АлифБа»</span></div>
 <div class=t style="margin-top:30px;font-size:38px">1. Подпишитесь на нашу страницу<br>2. Напишите нам в директ слово</div>
 <div style="margin-top:30px;background:#E8742F;color:#fff;font-family:Oswald;font-weight:700;font-size:84px;letter-spacing:4px;border-radius:30px;padding:16px 70px;box-shadow:0 16px 34px rgba(232,116,47,.35)">АЛИФБА</div>
</div>"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
