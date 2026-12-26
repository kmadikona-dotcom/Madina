import pathlib
D=pathlib.Path(__file__).parent
CSS="""
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Montserrat:wght@500;600;700;800&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:Montserrat,sans-serif;color:#1F3E37;position:relative;background:linear-gradient(180deg,#F6FAF8 0%,#EAF2EE 55%,#E3EEE9 100%)}
.frame{position:absolute;inset:40px;border:2px solid #D4E3DC;border-radius:56px}
.logo{position:absolute;top:150px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:18px}
.logo b{width:74px;height:74px;border-radius:50%;background:#2F5E54;color:#fff;font-family:'Playfair Display';font-size:34px;display:flex;align-items:center;justify-content:center}
.logo span{font-weight:700;font-size:32px;color:#2F5E54}
.wrap{position:absolute;top:290px;left:96px;right:96px;bottom:300px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:40px}
.kick{font-weight:700;font-size:30px;color:#2F5E54;letter-spacing:1px}
.kick:before,.kick:after{content:"";display:inline-block;width:46px;height:2px;background:#C9A86A;vertical-align:middle;margin:0 16px}
.H{font-family:'Playfair Display';font-weight:700;font-size:96px;line-height:1.05;color:#1F3E37}
.H em{font-style:italic;color:#3E7A6B}
.T{font-weight:500;font-size:40px;line-height:1.45;color:#2E4A43}
.T b{font-weight:700;color:#2F5E54}
.q{background:#fff;border-radius:44px;padding:56px 56px 50px;box-shadow:0 24px 60px rgba(47,94,84,.12);position:relative}
.q:before{content:"“";position:absolute;top:-58px;left:50%;transform:translateX(-50%);font-family:'Playfair Display';font-size:170px;line-height:1;color:#C9A86A}
.q p{font-family:'Playfair Display';font-style:italic;font-weight:600;font-size:60px;line-height:1.25;color:#1F3E37}
.card{width:100%;background:rgba(255,255,255,.92);border-radius:40px;padding:14px 44px;box-shadow:0 20px 50px rgba(47,94,84,.10);text-align:left}
.card div{display:flex;gap:22px;align-items:center;padding:24px 0;border-bottom:1.5px solid #E3ECE8;font-weight:700;font-size:36px;line-height:1.25}
.card div:last-child{border:0}
.card i{flex:none;font-style:normal;color:#C9A86A;font-size:34px}
.pill{background:#2F5E54;color:#fff;border-radius:34px;padding:30px 44px;font-weight:700;font-size:38px;line-height:1.3;width:100%}
.cta{display:inline-block;background:linear-gradient(135deg,#2F5E54,#3E7A6B);color:#fff;font-family:'Playfair Display';font-weight:700;font-size:96px;letter-spacing:4px;border-radius:40px;padding:22px 80px;box-shadow:0 20px 44px rgba(47,94,84,.30)}
.dec{position:absolute;pointer-events:none}
"""
# soft illustrations
def fly(x,y,s=1,r=0,c1="#F3C9C0",c2="#F8DDD6"):
    return f'''<svg class=dec style="left:{x}px;top:{y}px;width:{120*s}px;transform:rotate({r}deg)" viewBox="0 0 120 100"><g>
<ellipse cx="38" cy="36" rx="30" ry="24" fill="{c1}" transform="rotate(-25 38 36)"/><ellipse cx="82" cy="36" rx="30" ry="24" fill="{c1}" transform="rotate(25 82 36)"/>
<ellipse cx="44" cy="70" rx="18" ry="14" fill="{c2}" transform="rotate(20 44 70)"/><ellipse cx="76" cy="70" rx="18" ry="14" fill="{c2}" transform="rotate(-20 76 70)"/>
<circle cx="38" cy="36" r="7" fill="#fff" opacity=".6"/><circle cx="82" cy="36" r="7" fill="#fff" opacity=".6"/>
<rect x="57" y="26" width="6" height="56" rx="3" fill="#5E7F74"/><path d="M60 28 Q52 10 44 8 M60 28 Q68 10 76 8" stroke="#5E7F74" stroke-width="2.5" fill="none" stroke-linecap="round"/></g></svg>'''
def flower(x,y,s=1,c="#F6D3CB",core="#E9B26A"):
    pet="".join(f'<ellipse cx="50" cy="26" rx="15" ry="24" fill="{c}" transform="rotate({a} 50 50)"/>' for a in range(0,360,72))
    return f'<svg class=dec style="left:{x}px;top:{y}px;width:{100*s}px" viewBox="0 0 100 100">{pet}<circle cx="50" cy="50" r="12" fill="{core}"/></svg>'
def sprig(x,y,s=1,r=0):
    return f'''<svg class=dec style="left:{x}px;top:{y}px;width:{160*s}px;transform:rotate({r}deg)" viewBox="0 0 160 220">
<path d="M80 215 C80 150 78 90 82 10" stroke="#7FA698" stroke-width="5" fill="none" stroke-linecap="round"/>
{''.join(f'<ellipse cx="{80+side*26}" cy="{y0}" rx="26" ry="12" fill="#A9C7BB" transform="rotate({side*-30} {80+side*26} {y0})"/>' for y0 in (170,130,90,50) for side in (-1,1))}
<ellipse cx="82" cy="18" rx="12" ry="20" fill="#A9C7BB"/></svg>'''
def moon(x,y,s=1):
    return f'''<svg class=dec style="left:{x}px;top:{y}px;width:{180*s}px" viewBox="0 0 180 180">
<path d="M120 20 A75 75 0 1 0 160 130 A60 60 0 1 1 120 20 Z" fill="#E8D3A2"/>
<path d="M150 46 l5 12 12 5 -12 5 -5 12 -5 -12 -12 -5 12 -5z" fill="#C9A86A"/></svg>'''
def spark(x,y,s=1,c="#C9A86A"):
    return f'<svg class=dec style="left:{x}px;top:{y}px;width:{40*s}px" viewBox="0 0 40 40"><path d="M20 0 L24 16 L40 20 L24 24 L20 40 L16 24 L0 20 L16 16Z" fill="{c}"/></svg>'
def lantern(x,y,s=1):
    return f'''<svg class=dec style="left:{x}px;top:{y}px;width:{90*s}px" viewBox="0 0 90 200">
<line x1="45" y1="0" x2="45" y2="40" stroke="#C9A86A" stroke-width="3"/><path d="M30 40 h30 l6 14 h-42z" fill="#C9A86A"/>
<path d="M22 54 h46 q10 40 0 80 h-46 q-10 -40 0 -80z" fill="#F3E3BC" stroke="#C9A86A" stroke-width="3"/>
<path d="M45 60 v68 M30 62 q-6 32 0 64 M60 62 q6 32 0 64" stroke="#C9A86A" stroke-width="2" fill="none"/>
<path d="M26 134 h38 l-6 14 h-26z" fill="#C9A86A"/><circle cx="45" cy="160" r="6" fill="#C9A86A"/></svg>'''
def page(body,decor):
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class=frame></div>{decor}
<div class=logo><img src=logo.png style="width:84px;height:84px"><span>Global Tajweed</span></div>
<div class=wrap>{body}</div></body></html>"""
S=[]
S.append(page("""
 <div class=kick>Скоро Рамадан</div>
 <div class=q><p>В этот Рамадан хочу уделять Корану больше времени</p></div>
 <div class=H style="font-size:84px">Тоже об этом<br><em>думаете?</em></div>
""", moon(800,240,1.0)+lantern(110,40,1.1)+fly(760,1500,1.3,12)+fly(150,1380,0.8,-18,"#CFE3DA","#E2EEE8")+flower(110,1600,1.1)+flower(230,1690,0.7,"#F9E2D9")+sprig(860,1600,1.0,8)+spark(880,560)+spark(150,620,0.7)))
S.append(page("""
 <div class=kick>Важно знать</div>
 <div class=H>Подготовка к Рамадану начинается <em>до Рамадана</em></div>
 <div class=T>А до благословенного месяца осталось <b>совсем немного времени</b>.</div>
 <div class=T>Давайте начнём готовиться вместе — <b>уже сегодня</b>.</div>
""", moon(90,230,0.9)+lantern(880,40,1.0)+sprig(60,1560,1.1,-10)+flower(830,1580,1.2)+flower(950,1700,0.7,"#F9E2D9")+fly(780,1380,1.0,15)+spark(900,520)+spark(200,1450,0.8)))
S.append(page("""
 <img src=girl.png style="width:560px;margin-bottom:-10px">
 <div class=kick>Женское пространство</div>
 <div class=card>
  <div><i>✦</i>Читаем Коран вместе</div>
  <div><i>✦</i>Сдаём суры и дуа преподавателю</div>
  <div><i>✦</i>Изучаем исламский адаб</div>
  <div><i>✦</i>Лекции по кораническим наукам</div>
  <div><i>✦</i>Задаём вопросы преподавателям</div>
 </div>
""", fly(820,330,1.0,14)+fly(120,420,0.7,-16,"#CFE3DA","#E2EEE8")+flower(80,1700,0.9)+flower(900,1690,0.9,"#F9E2D9")+spark(860,680)+spark(170,760,0.7)))
S.append(page("""
 <div class=kick>Вы не одна</div>
 <div class=H style="font-size:86px">Растите в окружении <em>сестёр-единомышленниц</em></div>
 <div class=T>Знакомьтесь с теми, кто тоже хочет учиться, и становитесь ближе к Корану вместе.</div>
 <div class=pill>Всё это — в нашем бесплатном женском чате</div>
 <div class=T style="font-weight:700;font-size:38px">Хотите присоединиться?<br>Напишите нам слово</div>
 <div class=cta>«ЧАТ»</div>
""", fly(800,250,1.2,10)+flower(110,260,0.9)+flower(220,330,0.6,"#F9E2D9")+sprig(70,1580,1.0,-8)+sprig(880,1590,0.9,10)+fly(140,1420,0.8,-15,"#CFE3DA","#E2EEE8")+spark(900,1450)+spark(860,700,0.7)))
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h)
print(len(S))
