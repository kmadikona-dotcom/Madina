S=[
dict(img='koran.jpg',pos='50% 45%',at='bottom',html='''<div class="hook">ПРЕДСТАВЬ: ТЫ СТОИШЬ<br>НА ТАРАВИХ У КААБЫ…</div>
<div class="hook2">И ПОНИМАЕШЬ <span class="g">КАЖДОЕ<br>СЛОВО ИМАМА</span> 🤍</div>
<div class="script">С этого чувства началась эта книга 👉</div>'''),
dict(img='avtor-stoit.jpg',pos='50% 40%',at='bottom',html='''<div class="num">1</div><div class="h">НА СОЗДАНИЕ КНИГИ<br>УШЛО <span class="g">10&nbsp;ЛЕТ</span></div>
<p>Эта книга не появилась за один день.<br>Сама идея родилась <b>во время умры.</b></p>'''),
dict(img='avtor-chitaet.jpg',pos='50% 35%',at='bottom',html='''<p><b>2011 год.</b> Жолдас Дуйсенбин совершает умру и стоит на таравих-намазе. Имам читает Коран — а он <b>понимает каждое слово.</b></p>
<p>И тогда приходит мысль:<br><span class="q">«Каждый должен иметь возможность понимать Коран именно так» 🤍</span></p>'''),
dict(img='avtor-knigi.jpg',pos='50% 45%',at='bottom',html='''<p>Так родилась идея учебника арабского языка. Начались поиски методики — и выбор пал на <b>простую и доступную методику шейха Абдуррахима Фа.</b></p>
<p>Получив разрешение шейха,<br>в <b>2020 году</b> книга вышла в свет 📖</p>'''),
dict(img=None,cut=True,at='bottom',html='''<div class="num">2</div><div class="h">В БИБЛИОТЕКЕ МЕДИНЫ ВСЕГО <span class="g">ДВЕ КНИГИ НА КАЗАХСКОМ</span> 🕌</div>
<p>Одна — перевод Корана Халифы Алтая.<br>Вторая — <b>наш комплект по изучению арабского языка.</b></p>'''),
dict(img='telefon2.jpg',pos='50% 12%',at='bottom',html='''<div class="num">3</div><div class="h">АВТОРСКИЙ <span class="g">ДИЗАЙН</span></div>
<p>Приятные для глаз цвета и продуманная каждая деталь. При оформлении учли <b>особенности восприятия</b>, чтобы учиться было <b>легко и комфортно.</b></p>'''),
dict(img='prilozhenie.jpg',pos='50% 55%',at='top',html='''<div class="num">4</div><div class="h"><span class="g">10 КНИГ + 200</span> ВИДЕОУРОКОВ</div>
<p>Высокое качество видео и звука. Уроки разработаны со <b>специалистами по арабскому языку</b> с глубокими знаниями и академической подготовкой.</p>'''),
dict(img='telefon1.jpg',pos='50% 62%',at='top',html='''<div class="num">5</div><div class="h">УДОБНЫЙ <span class="g">ФОРМАТ</span></div>
<p>Книги легко взять с собой куда угодно. Занимайтесь в любое время и <b>в своём темпе</b>&nbsp;📱</p>'''),
dict(img='veer.jpg',pos='50% 55%',at='top',html='''<div class="num">6</div><div class="h">КОМПЛЕКТ ПЕРЕВЕДЁН НА <span class="g">28&nbsp;ЯЗЫКОВ</span> МИРА&nbsp;🌍</div>'''),
dict(img='gorizont.jpg',pos='40% 50%',at='bottom',html='''<div class="num">7</div><div class="h">ОСНОВАН НА МЕТОДИКЕ <span class="g">ШЕЙХА АБДУРРАХИМА ФА</span></div>
<p>С ней арабский даётся намного легче: вы заложите <b>прочный фундамент</b>, начнёте <b>понимать арабскую речь и говорить.</b></p>'''),
dict(img=None,cut=True,final=True,src='komplekt-bez-fona.png',at='bottom',html='''<p style="font-size:34px">Вы приобретаете комплект один раз —<br>а его плоды <b>пожинаете всю жизнь</b> 😍</p>
<div class="h" style="font-size:58px">ЭТО СТУПЕНЬКА <span class="g">К ПОНИМАНИЮ КОРАНА</span> 🤍</div>
<div class="sale">−30% ДО КОНЦА ДЕКАБРЯ</div>
<div class="cta">Напишите <b>АРАБСКИЙ</b> в комментариях 👇</div>'''),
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
.q{font-style:italic;font-weight:800;color:#E9B949}
.hook{font:700 78px/1.08 Oswald;text-align:center;text-shadow:0 4px 18px rgba(0,0,0,.4)}
.hook2{font:700 78px/1.08 Oswald;text-align:center;text-shadow:0 4px 18px rgba(0,0,0,.4)}
.script{align-self:center;background:#A5E0D5;color:#0B302C;border-radius:40px;padding:12px 34px;font:800 italic 36px Montserrat;margin-top:10px}
.swipe{position:absolute;right:56px;bottom:36px;font:800 26px Montserrat;color:#A5E0D5;z-index:3;letter-spacing:.06em}
.bgb{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,#1E6A62,#175852 40%,#0B302C)}
.pat{position:absolute;inset:0;opacity:.08;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><g fill='none' stroke='white' stroke-width='2'><rect x='60' y='60' width='60' height='60'/><rect x='60' y='60' width='60' height='60' transform='rotate(45 90 90)'/></g></svg>");background-size:180px}
.cut{position:absolute;left:50%;transform:translateX(-50%) rotate(-4deg);width:1000px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))}
.glow{position:absolute;left:50%;width:900px;height:500px;transform:translateX(-50%);background:radial-gradient(ellipse,rgba(233,185,73,.35),transparent 65%);filter:blur(20px)}
.sale{align-self:flex-start;background:#E9B949;color:#0B302C;border-radius:16px;padding:10px 26px;font:700 44px Oswald;letter-spacing:.04em}
.cta{white-space:nowrap;align-self:flex-start;background:#fff;color:#0B302C;border-radius:30px;padding:22px 40px;font:800 37px Montserrat;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.cta b{background:#A5E0D5;padding:0 12px;border-radius:10px}
'''
n=len(S);out=[]
for i,s in enumerate(S,1):
    if s.get('cut'):
        top=170 if not s.get('final') else 110
        bg=f'<div class="bgb"></div><div class="pat"></div><div class="glow" style="top:{top+20}px"></div><img class="cut" style="top:{top}px;{"width:900px;transform:translateX(-50%)" if s.get("src") else ""}" src="foto/{s.get("src","knigi-bez-fona.png")}">'
    else:
        bg=f'<img class="ph" src="foto/{s["img"]}" style="object-position:{s["pos"]}"><div class="{"gb" if s["at"]=="bottom" else "gt"}"></div>'
    extra='<div class="gt" style="height:22%;opacity:.7"></div>' if s['at']=='bottom' and not s.get('cut') else ''
    sw='' if i==n else '<div class="swipe">ЛИСТАЙ →</div>'
    out.append(f'<section class="s" id="p{i}">{bg}{extra}<div class="brand">ARABIYA FUSKHA</div><div class="cnt">{i:02d} / {n:02d}</div><div class="box {s["at"]}">{s["html"]}</div>{sw}</section>')
html=f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Карусель — книга</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,600;0,700;0,800;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{''.join(out)}</body></html>'''
open('kniga.html','w').write(html);print(n)
