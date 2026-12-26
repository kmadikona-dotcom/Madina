F='../../carousel/kniga/foto/'
S=[
dict(img='v-rukah.jpg',up=250,pos='50% 30%',html='''<div class="pill">Набор по арабскому языку</div>
<div class="h">ПОЛНОЦЕННАЯ ПРОГРАММА ОБУЧЕНИЯ</div>
<div class="h g">С НУЛЯ ДО УРОВНЯ БАКАЛАВРА 📚✨</div>'''),
dict(img='veer.jpg',up=280,pos='50% 20%',html='''<div class="h">ЧТО ВХОДИТ <span class="g">В НАБОР</span></div>
<div class="list">
<div class="it"><em>📚</em><div><b>10</b> обучающих книг</div></div>
<div class="it"><em>🎬</em><div><b>200</b> видеоуроков</div></div>
<div class="it"><em>⏱️</em><div>Каждый урок — всего <b>10–15 минут</b></div></div>
<div class="it"><em>🔓</em><div>Доступ ко всем материалам <b>без ограничений</b></div></div>
</div>'''),
dict(img='avtor-chitaet.jpg',up=170,pos='50% 0%',html='''<div class="h">ЧТО ВЫ ПОЛУЧИТЕ <span class="g">ПОСЛЕ ОБУЧЕНИЯ</span></div>
<div class="list chk">
<div class="it"><em>✔</em><div>Научитесь читать Коран <b>с пониманием на 75–80%</b></div></div>
<div class="it"><em>✔</em><div>Сможете читать арабские тексты <b>без перевода</b></div></div>
<div class="it"><em>✔</em><div>Увеличите словарный запас на <b>2500–3000 слов</b></div></div>
<div class="it"><em>✔</em><div>Освоите <b>свободное общение</b> на арабском языке</div></div>
<div class="it"><em>✔</em><div>Пройдёте путь от начального уровня <b>до уровня бакалавра</b></div></div>
</div>'''),
dict(img='avtor-stoit.jpg',pos='50% 20%',html='''<div class="h">КОМУ <span class="g">ПОДОЙДЁТ?</span></div>
<div class="list">
<div class="it"><em>🌱</em><div>Тем, кто начинает <b>с нуля</b></div></div>
<div class="it"><em>📖</em><div>Тем, кто давно хотел <b>глубже понять арабский язык и Коран</b></div></div>
</div>'''),
dict(img='telefon1.jpg',pos='50% 0%',final=True,html='''<div class="h c">НАЧНИТЕ ВАШ ПУТЬ К ПОНИМАНИЮ <span class="g">КОРАНА</span></div>
<div class="tag"><b>−30%</b><i></i>до конца декабря</div>
<div class="go">Чтобы приобрести набор,<br>переходите <b>по ссылке</b> 👇</div><div style="height:150px"></div>'''),
]
css='''*{margin:0;padding:0;box-sizing:border-box}body{background:#222}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0B302C;font-family:Montserrat;color:#fff}
.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fade{position:absolute;left:0;right:0;bottom:0;z-index:1}
.gb{position:absolute;left:0;right:0;bottom:0;height:72%;background:linear-gradient(to top,rgba(6,32,29,.98) 0%,rgba(6,32,29,.9) 50%,rgba(6,32,29,0) 100%)}
.bgb{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#1E6A62,#175852 40%,#0B302C)}
.pat{position:absolute;inset:0;opacity:.08;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><g fill='none' stroke='white' stroke-width='2'><rect x='60' y='60' width='60' height='60'/><rect x='60' y='60' width='60' height='60' transform='rotate(45 90 90)'/></g></svg>");background-size:180px}
.cut{position:absolute;left:50%;transform:translateX(-50%);width:900px;top:270px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))}
.brand{position:absolute;top:260px;left:70px;font:800 26px Montserrat;letter-spacing:.16em;color:#A5E0D5;z-index:3;text-shadow:0 2px 10px rgba(0,0,0,.6)}
.cnt{position:absolute;top:254px;right:70px;font:500 32px Oswald;color:#A5E0D5;z-index:3;text-shadow:0 2px 10px rgba(0,0,0,.6)}
.box{position:absolute;left:70px;right:70px;bottom:300px;z-index:3;display:flex;flex-direction:column;gap:28px}
.h{font:700 76px/1.08 Oswald;text-shadow:0 4px 18px rgba(0,0,0,.35)}.g{color:#E9B949}.h.c{text-align:center;font-size:72px}
.pill{align-self:flex-start;background:#A5E0D5;color:#0B302C;border-radius:40px;padding:12px 32px;font:800 34px Montserrat}
.list{display:flex;flex-direction:column;gap:18px}
.it{display:flex;align-items:center;gap:24px;background:rgba(255,255,255,.08);border:2px solid rgba(165,224,213,.35);border-radius:24px;padding:20px 28px;font:600 38px/1.3 Montserrat}
.it em{font-style:normal;font-size:46px;flex:none;width:60px;text-align:center}.it b{color:#A5E0D5;font-weight:800}
.chk .it{padding:12px 24px;font-size:32px}.chk em{color:#0B302C;background:#E9B949;border-radius:50%;width:56px;height:56px;line-height:56px;font-size:32px;font-weight:800}
.tag{align-self:center;display:flex;align-items:center;gap:24px;background:rgba(233,185,73,.14);border:3px solid #E9B949;border-radius:24px;padding:12px 38px 12px 28px;font:700 40px Montserrat;text-transform:uppercase}
.tag b{font:700 76px/1 Oswald;color:#E9B949}.tag i{width:3px;height:62px;background:#E9B949;opacity:.7}
.go{text-align:center;font:800 42px/1.35 Montserrat;text-shadow:0 2px 10px rgba(0,0,0,.5)}.go b{color:#A5E0D5}
.chk{gap:12px}
.cta{align-self:center;background:#fff;color:#0B302C;border-radius:60px;padding:28px 46px;font:800 38px Montserrat;text-align:center;box-shadow:0 18px 40px rgba(0,0,0,.35)}.cta b{color:#175852}
'''
n=len(S);out=[]
for i,s in enumerate(S,1):
    bg=('<div class="bgb"></div><div class="pat"></div><img class="cut" src="'+F+'komplekt-bez-fona.png">') if s.get('cut') else (f'<img class="ph" src="{F}{s["img"]}" style="top:-{s["up"]}px;height:auto;object-fit:fill"><div class="fade" style="height:{s["up"]+260}px;background:linear-gradient(to top,#06201D {s["up"]+20}px,rgba(6,32,29,0))"></div>' if s.get('up') else f'<img class="ph" src="{F}{s["img"]}" style="object-position:{s["pos"]}">')+'<div class="gb"></div>'
    out.append(f'<section class="s" id="p{i}">{bg}<div class="brand">ARABIYA FUSKHA</div><div class="cnt">{i:02d} / {n:02d}</div><div class="box">{s["html"]}</div></section>')
open('nabor.html','w').write(f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Oswald:wght@500;700&display=swap" rel="stylesheet"><style>{css}</style></head><body>{''.join(out)}</body></html>''');print(n)
