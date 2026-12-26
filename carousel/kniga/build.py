S=[
dict(img='koran.jpg',pos='50% 45%',at='bottom',html='''<div class="hook">ПРЕДСТАВЬ: ТЫ СТОИШЬ<br>НА ТАРАВИХ У КААБЫ…</div>
<div class="hook2">И ПОНИМАЕШЬ <span class="g">КАЖДОЕ<br>СЛОВО ИМАМА</span> 🤍</div>
<div class="script">С этого чувства началась эта книга 👉</div>'''),
dict(img='krasnaya-kniga.jpg',pos='50% 30%',at='top',html='''<div class="num">1</div><div class="h">НА РАЗРАБОТКУ КНИГИ<br>УШЛО <span class="g">10&nbsp;ЛЕТ</span></div>
<p>Эта книга не появилась спонтанно за один день. Сама идея её разработки возникла ещё <b>во время Умры.</b></p>'''),
dict(img='kaaba.jpg',pos='50% 78%',at='bottom',html='''<p>В <b>2011 году</b> Жолдас Дуйсенбин совершил Умру и присутствовал на таравих-намазе. Во время молитвы он <b>понимал, что читает имам.</b> Тогда появилась мысль:</p>
<p><span class="q">«Ведь каждый должен иметь возможность понимать Коран именно так».</span></p>'''),
dict(img='avtor-knigi.jpg',pos='50% 45%',at='bottom',html='''<p>Сразу возникла идея разработать учебник арабского языка. Начались поиски подходящей методики. В итоге понравилась <b>простая и доступная методика шейха Абдуррахима Фа.</b> Получив разрешение шейха, в <b>2020 году</b> книга вышла в свет.</p>'''),
dict(img='biblioteka-medina.jpg',pos='50% 0%',at='top',html='''<div class="num">2</div><div class="h" style="font-size:54px">В БИБЛИОТЕКЕ МЕДИНЫ ЕСТЬ ВСЕГО <span class="g">ДВЕ КНИГИ НА КАЗАХСКОМ ЯЗЫКЕ</span></div>
<p class="sm">Одна из них — перевод Корана Халифы Алтая, а вторая — <b>наш комплект по изучению арабского языка.</b></p>'''),
dict(img='telefon2.jpg',pos='50% 12%',at='bottom',html='''<div class="num">3</div><div class="h">АВТОРСКИЙ <span class="g">ДИЗАЙН</span></div>
<p class="sm">Дизайн книг разработан специально для этого проекта. Подобраны приятные для глаз цвета, продумана каждая деталь. При оформлении учитывались <b>психологические и визуальные особенности восприятия</b>, чтобы процесс обучения был <b>максимально комфортным и лёгким.</b></p>'''),
dict(img='prilozhenie.jpg',pos='50% 55%',at='top',html='''<div class="num">4</div><div class="h">КОМПЛЕКТ СОСТОИТ ИЗ <span class="g">10 КНИГ И 200 ВИДЕОУРОКОВ</span></div>
<p class="sm">Видео и аудиоматериалы отличаются высоким качеством. Уроки разработаны совместно со <b>специалистами по арабскому языку</b>, имеющими глубокие знания и академическую подготовку.</p>'''),
dict(img='telefon1.jpg',pos='50% 62%',at='top',html='''<div class="num">5</div><div class="h">УДОБНЫЙ <span class="g">ФОРМАТ КНИГ</span></div>
<p class="sm">Книги удобно брать с собой куда угодно. Вы можете открывать их в любое удобное время, заниматься и практиковаться <b>в комфортном для себя темпе.</b></p>'''),
dict(img='veer.jpg',pos='50% 55%',at='top',html='''<div class="num">6</div><div class="h">КОМПЛЕКТ ПЕРЕВЕДЁН НА <span class="g">28&nbsp;ЯЗЫКОВ</span> МИРА</div>'''),
dict(img='gorizont.jpg',pos='40% 50%',at='bottom',html='''<div class="num">7</div><div class="h">ОСНОВАН НА МЕТОДИКЕ <span class="g">ШЕЙХА АБДУРРАХИМА ФА</span></div>
<p class="sm">Благодаря этой методике изучать арабский язык становится намного легче. Вы сможете <b>заложить прочный фундамент</b>, освоить базовый уровень языка, <b>понимать арабскую речь и начать говорить.</b></p>'''),
dict(img=None,cut=True,final=True,src='komplekt-bez-fona.png',at='bottom',html='''<div class="fin">
<div class="h big">НАЧНИТЕ ВАШ ПУТЬ<br>К ПОНИМАНИЮ <span class="g">КОРАНА</span><br>С ЭТОГО КОМПЛЕКТА</div>
<div class="tag"><b>−30%</b><i></i>до конца декабря</div>
<div class="cta2">Для заказа напишите <b>«АРАБСКИЙ»</b> 👇🏻</div>
</div>'''),
]
css='''*{margin:0;padding:0;box-sizing:border-box}body{background:#222}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;background:#0B302C;font-family:Montserrat;color:#fff}
.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.gb{position:absolute;left:0;right:0;bottom:0;height:68%;background:linear-gradient(to top,rgba(6,32,29,.97) 0%,rgba(6,32,29,.88) 45%,rgba(6,32,29,0) 100%)}
.gt{position:absolute;left:0;right:0;top:0;height:62%;background:linear-gradient(to bottom,rgba(6,32,29,.95) 0%,rgba(6,32,29,.82) 50%,rgba(6,32,29,0) 100%)}
.brand{position:absolute;top:44px;left:56px;font:800 24px Montserrat;letter-spacing:.16em;color:#A5E0D5;z-index:3}
.cnt{position:absolute;top:40px;right:56px;font:500 30px Oswald;letter-spacing:.1em;color:#A5E0D5;z-index:3}
.box{position:absolute;left:64px;right:64px;z-index:3;display:flex;flex-direction:column;gap:22px}
.box.bottom{bottom:84px}.box.top{top:112px}
.num{width:84px;height:84px;border-radius:50%;background:#E9B949;color:#0B302C;font:700 52px/84px Oswald;text-align:center;box-shadow:0 8px 20px rgba(0,0,0,.3)}
.h{font:700 66px/1.08 Oswald;text-transform:uppercase;text-shadow:0 4px 18px rgba(0,0,0,.35)}
.g{color:#E9B949}
p{font:600 38px/1.42 Montserrat;color:#F1F7F5;text-shadow:0 2px 10px rgba(0,0,0,.4)}
p b{color:#A5E0D5;font-weight:800}
p.sm{font-size:34px;line-height:1.4}
.q{font-style:italic;font-weight:800;color:#E9B949}
.hook{font:700 78px/1.08 Oswald;text-align:center;text-shadow:0 4px 18px rgba(0,0,0,.4)}
.hook2{font:700 78px/1.08 Oswald;text-align:center;text-shadow:0 4px 18px rgba(0,0,0,.4)}
.script{align-self:center;background:#A5E0D5;color:#0B302C;border-radius:40px;padding:12px 34px;font:800 italic 36px Montserrat;margin-top:10px}
.swipe{position:absolute;right:56px;bottom:36px;font:800 26px Montserrat;color:#A5E0D5;z-index:3;letter-spacing:.06em}
.bgb{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,#1E6A62,#175852 40%,#0B302C)}
.pat{position:absolute;inset:0;opacity:.08;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><g fill='none' stroke='white' stroke-width='2'><rect x='60' y='60' width='60' height='60'/><rect x='60' y='60' width='60' height='60' transform='rotate(45 90 90)'/></g></svg>");background-size:180px}
.cut{position:absolute;left:50%;transform:translateX(-50%) rotate(-4deg);width:1000px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))}
.glow{position:absolute;left:50%;width:900px;height:500px;transform:translateX(-50%);background:radial-gradient(ellipse,rgba(233,185,73,.35),transparent 65%);filter:blur(20px)}
.sale{background:#E9B949;color:#0B302C;border-radius:16px;padding:12px 26px;font:700 40px/1.15 Oswald;letter-spacing:.02em}
.fin{display:flex;flex-direction:column;align-items:center;text-align:center;gap:26px}
.badge{position:absolute;right:-20px;top:-830px;width:240px;height:240px;border-radius:50%;background:#E9B949;color:#0B302C;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(10deg);box-shadow:0 18px 40px rgba(0,0,0,.4);border:6px solid #F6D98A}
.badge b{font:700 78px/0.9 Oswald}.badge span{font:800 26px/1.15 Montserrat;text-transform:uppercase;margin-top:8px}
.line{display:flex;align-items:center;gap:22px;font:700 40px Montserrat;color:#F1F7F5;width:100%;justify-content:center}
.line b{color:#E9B949;font:700 52px Oswald;margin:0 4px}.line span{flex:1;height:2px;background:rgba(165,224,213,.5)}
.tag{display:flex;align-items:center;gap:22px;background:rgba(233,185,73,.14);border:3px solid #E9B949;border-radius:22px;padding:10px 34px 10px 24px;font:700 36px Montserrat;color:#fff;text-transform:uppercase;letter-spacing:.03em}
.tag b{font:700 64px/1 Oswald;color:#E9B949;letter-spacing:0}.tag i{width:3px;height:54px;background:#E9B949;opacity:.7}
.kicker{font:800 italic 40px Montserrat;color:#A5E0D5}
.big{font-size:66px;line-height:1}
.cta2{background:#fff;color:#0B302C;border-radius:60px;padding:26px 50px;font:800 38px Montserrat;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.cta2 b{color:#175852}
.cta{align-self:stretch;background:#fff;color:#0B302C;border-radius:30px;padding:22px 40px;font:800 32px/1.35 Montserrat;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.cta b{background:#A5E0D5;padding:0 12px;border-radius:10px}
'''
n=len(S);out=[]
for i,s in enumerate(S,1):
    if s.get('cut'):
        top=170 if not s.get('final') else 100
        bg=f'<div class="bgb"></div><div class="pat"></div><div class="glow" style="top:{top+20}px"></div><img class="cut" style="top:{top}px;{"width:880px;transform:translateX(-50%)" if s.get("src") else ""}" src="foto/{s.get("src","knigi-bez-fona.png")}">'
    else:
        bg=f'<img class="ph" src="foto/{s["img"]}" style="object-position:{s["pos"]}"><div class="{"gb" if s["at"]=="bottom" else "gt"}"></div>'
    extra='<div class="gt" style="height:22%;opacity:.7"></div>' if s['at']=='bottom' and not s.get('cut') else ''
    sw='' if i==n else '<div class="swipe">ЛИСТАЙ →</div>'
    out.append(f'<section class="s" id="p{i}">{bg}{extra}<div class="brand">ARABIYA FUSKHA</div><div class="cnt">{i:02d} / {n:02d}</div><div class="box {s["at"]}">{s["html"]}</div>{sw}</section>')
html=f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Карусель — книга</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,600;0,700;0,800;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{''.join(out)}</body></html>'''
open('kniga.html','w').write(html);print(n)
