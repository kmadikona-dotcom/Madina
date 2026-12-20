import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
css=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
css=css.replace("family=Noto+Color+Emoji&display=block","family=Noto+Color+Emoji&family=Amiri:wght@400;700&display=block")
css+="""
.saw{font-family:Amiri,serif;font-weight:700;font-size:1.7em;line-height:0;vertical-align:-.12em}
.wrap{top:170px;bottom:160px}
.t{font-size:36px;line-height:1.45}
.t b{color:#E8742F;font-weight:800}.green .t b{color:#F28A4A}
/* motion */
.rv{opacity:0;transform:translateY(46px);filter:blur(10px);animation:rv .9s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:var(--d,0s)}
@keyframes rv{to{opacity:1;transform:none;filter:blur(0)}}
.ln{display:block;overflow:hidden;padding:0 .05em .12em;margin-bottom:-.12em}
.ln>span{display:inline-block;transform:translateY(110%);animation:up .8s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:var(--d,0s)}
@keyframes up{to{transform:none}}
.pop{opacity:0;transform:scale(.6);animation:pop .7s cubic-bezier(.3,1.6,.5,1) forwards;animation-delay:var(--d,0s)}
@keyframes pop{to{opacity:1;transform:none}}
.bar{display:block;width:120px;height:6px;border-radius:3px;background:#E8742F;margin:30px auto;transform:scaleX(0);animation:bar .8s ease forwards;animation-delay:var(--d,0s)}
@keyframes bar{to{transform:scaleX(1)}}
.draw path,.draw circle,.draw line{stroke-dasharray:var(--l,800);stroke-dashoffset:var(--l,800);animation:dr 1.6s ease forwards;animation-delay:var(--d,.3s)}
@keyframes dr{to{stroke-dashoffset:0}}
.float{animation:fl 4s ease-in-out infinite}
@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
.orb{position:absolute;border-radius:50%;filter:blur(60px);opacity:.55;animation:orb 9s ease-in-out infinite alternate}
@keyframes orb{to{transform:translate(80px,-60px) scale(1.15)}}
.spk{position:absolute;width:14px;height:14px;animation:tw 2.4s ease-in-out infinite;opacity:0}
.spk:before,.spk:after{content:"";position:absolute;left:6px;top:0;width:2px;height:14px;background:currentColor;border-radius:1px}
.spk:after{transform:rotate(90deg)}
@keyframes tw{0%,100%{opacity:0;transform:scale(.4) rotate(0)}50%{opacity:1;transform:scale(1.2) rotate(45deg)}}
.cnt{font-family:Oswald;font-weight:700;color:#E8742F;font-size:30px;letter-spacing:6px;text-transform:uppercase}
.green .cnt{color:#F28A4A}
.ic{width:230px;height:230px;margin:6px auto 10px}
.ic svg{width:100%;height:100%;overflow:visible}
.shine{position:relative;overflow:hidden}
.shine:after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.45),transparent);animation:sh 3.2s ease-in-out infinite;animation-delay:2.2s}
@keyframes sh{0%{left:-60%}40%,100%{left:130%}}
.card{width:900px}
.cta{animation:pulse 1.6s ease-in-out infinite;animation-delay:3s}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}
"""
N=11
def deco(theme):
    c1,c2=("#65817A","#E8742F") if theme=="green" else ("#E6DCCB","#F3C9A6")
    sk="#F28A4A" if theme=="green" else "#E8742F"
    return (f'<div class=orb style="width:420px;height:420px;background:{c1};left:-160px;top:820px"></div>'
            f'<div class=orb style="width:300px;height:300px;background:{c2};right:-120px;top:120px;opacity:.35;animation-duration:7s"></div>'
            +"".join(f'<i class=spk style="color:{sk};left:{x}px;top:{y}px;animation-delay:{d}s"></i>' for x,y,d in [(120,300,.5),(930,520,1.3),(170,1080,2.0),(890,1150,.9),(540,250,1.7)]))
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body class={theme}>{deco(theme)}{'<div class="moon float"></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
S='<span class=saw>ﷺ</span>'
def lines(txt,size,d0=.2,step=.12,cls="h"):
    out=[]
    for k,l in enumerate(txt.split("|")):
        out.append(f'<span class=ln style="--d:{d0+k*step:.2f}s"><span>{l}</span></span>')
    return f'<div class={cls} style="font-size:{size}px">{"".join(out)}</div>'
G='#F28A4A'; O='#E8742F'
def ic(svg,col,d=.5): return f'<div class="ic draw float" style="--d:{d}s">{svg.replace("COL",col)}</div>'
ICON={
"bism":'<svg viewBox="0 0 230 230"><circle cx=115 cy=115 r=105 fill=none stroke=COL stroke-width=5 style="--l:700"/><text x=115 y=135 text-anchor=middle font-family=Amiri font-size=58 fill=COL class=pop style="--d:1.4s">بِسْمِ اللّٰه</text></svg>',
"smile":'<svg viewBox="0 0 230 230" fill=none stroke=COL stroke-width=7 stroke-linecap=round><circle cx=115 cy=115 r=100 style="--l:700"/><path d="M78 92 v8 M152 92 v8" style="--l:20;--d:1.4s"/><path d="M66 132 Q115 186 164 132" style="--l:180;--d:1.6s"/></svg>',
"salam":'<svg viewBox="0 0 230 230" fill=none stroke=COL stroke-width=6 stroke-linejoin=round><path d="M30 40 H200 Q214 40 214 54 V140 Q214 154 200 154 H100 L58 192 V154 H30 Q16 154 16 140 V54 Q16 40 30 40Z" style="--l:800"/><text x=115 y=112 text-anchor=middle font-family=Amiri font-size=40 fill=COL stroke=none class=pop style="--d:1.5s">السلام عليكم</text></svg>',
"eat":'<svg viewBox="0 0 230 230" fill=none stroke=COL stroke-width=6 stroke-linecap=round><circle cx=115 cy=120 r=78 style="--l:520"/><circle cx=115 cy=120 r=52 style="--l:340;--d:.9s"/><path d="M20 40 V100 M8 40 V70 Q8 84 20 84 Q32 84 32 70 V40 M20 100 V200" style="--l:300;--d:1.2s"/><path d="M212 40 Q190 60 196 110 H212 M212 40 V200" style="--l:300;--d:1.4s"/></svg>',
"azkar":'<svg viewBox="0 0 230 230" fill=none stroke=COL stroke-width=6 stroke-linecap=round><circle cx=78 cy=92 r=36 style="--l:240"/><path d="M78 30 V42 M78 142 V154 M16 92 H28 M128 92 H140 M34 48 l9 9 M113 127 l9 9 M34 136 l9 -9 M113 57 l9 -9" style="--l:200;--d:1s"/><path d="M190 118 A52 52 0 1 1 150 200 A42 42 0 1 0 190 118Z" style="--l:400;--d:1.3s"/></svg>',
"misw":'<svg viewBox="0 0 230 230" fill=none stroke=COL stroke-width=8 stroke-linecap=round><path d="M40 190 L170 60" style="--l:200"/><path d="M170 60 l18 -22 M170 60 l26 -8 M170 60 l22 -16 M170 60 l10 -26 M170 60 l28 0" stroke-width=4 style="--l:40;--d:1.4s"/><path d="M60 170 l12 12 M90 140 l12 12" stroke-width=4 style="--l:30;--d:1.6s"/></svg>',
"sleep":'<svg viewBox="0 0 230 230" fill=none stroke=COL stroke-width=6 stroke-linecap=round stroke-linejoin=round><path d="M150 40 A80 80 0 1 0 196 168 A64 64 0 1 1 150 40Z" style="--l:600"/><path d="M168 54 h26 l-26 30 h26" style="--l:120;--d:1.4s"/><path d="M196 18 h16 l-16 18 h16" stroke-width=4 style="--l:80;--d:1.7s"/></svg>',
}
def sunna(i,theme,n,title,icon,body,card=None,moon=False):
    col=G if theme=="green" else O
    c=f'<div class="card rv" style="--d:1.6s;margin-top:30px;font-size:32px;text-align:center">{card}</div>' if card else ''
    return page(i,theme,f"""
 <div class="cnt pop" style="--d:.1s">Сунна {n} из 7</div>
 {ic(ICON[icon],col,.4)}
 {lines(title,76,.35)}
 <i class=bar style="--d:.9s"></i>
 <div class="t rv" style="--d:1.1s">{body}</div>
 {c}
""",moon)
SL=[
page(1,"green",f"""
 {lines("Не жди|<span class=o>Нового года</span>,|чтобы начать|новую жизнь",112,.2,.16)}
 <i class=bar style="--d:1.0s"></i>
 <div class="t rv" style="--d:1.2s;font-size:40px;color:#E4E9E8">Начни с внедрения этих</div>
 <div class="pop" style="--d:1.6s;margin-top:14px;display:flex;align-items:center;gap:22px;justify-content:center"><span style="font-family:Oswald;font-weight:700;font-size:190px;line-height:.9;color:#F28A4A">7</span><span class=h style="font-size:66px;text-align:left;line-height:1">сунн<br>в свою<br>повседневность</span></div>
 <div class="t rv" style="--d:2.4s;font-size:30px;color:#D3DBD9;margin-top:30px">Листайте →</div>
""",moon=True),
page(2,"cream",f"""
 <div class="cnt pop" style="--d:.1s">Основа</div>
 {lines("Что такое|<span class=o>сунна?</span>",104,.3)}
 <i class=bar style="--d:.8s"></i>
 <div class="t rv" style="--d:1.0s"><b>Сунна</b> — это путь, слова, поступки и одобрения нашего Пророка Мухаммада {S}</div>
 <div class="t rv" style="--d:1.4s;margin-top:24px">Следовать сунне — значит стремиться жить так, как учил и как жил Посланник Аллаха {S}</div>
 <div class="card rv shine" style="--d:1.9s;margin-top:36px;font-size:32px;text-align:center">Даже небольшие действия, совершаемые с правильным намерением, могут стать частью нашего поклонения</div>
"""),
sunna(3,"green",1,"Начинай|с «Бисмиллях»","bism","Приучай себя произносить «Бисмиллях» перед повседневными делами: едой, питьём и другими благими начинаниями","Пусть поминание Аллаха сопровождает тебя в течение дня",True),
sunna(4,"cream",2,"Улыбайся","smile","Улыбка своему брату или сестре — <b>это садака</b>","Не недооценивай маленькие проявления доброты. Иногда даже улыбка может сделать чей-то день лучше"),
sunna(5,"green",3,"Начинай|с саляма","salam","Приветствуй других словами:<br><b>«Ас-саляму алейкум ва рахматуллах»</b>","Распространяй приветствие мира среди мусульман и не жди, пока кто-то поздоровается первым",True),
sunna(6,"cream",4,"Ешь|правой рукой","eat",f"Пророк {S} учил есть правой рукой и начинать приём пищи с упоминания имени Аллаха","Даже такие привычные действия могут стать следованием сунне"),
sunna(7,"green",5,"Утренние|и вечерние азкары","azkar","Начинай и завершай день <b>поминанием Аллаха</b>","Выдели несколько минут утром и вечером для азкаров. Сделай их постоянной частью своего распорядка",True),
sunna(8,"cream",6,"Пользуйся|мисваком","misw",f"Мисвак — естественное средство для очищения зубов, использование которого относится к сунне Пророка {S}",f"Позаботься о чистоте полости рта, следуя примеру Посланника Аллаха {S}"),
sunna(9,"green",7,"Ложись спать|на правый бок","sleep",f"Среди наставлений Пророка {S} относительно сна — совершить омовение, лечь на правый бок и прочитать дуа перед сном","Пусть даже завершение твоего дня будет наполнено поминанием Аллаха",True),
page(10,"cream",f"""
 {lines("Начни|<span class=o>с малого</span>",110,.2)}
 <i class=bar style="--d:.7s"></i>
 <div class="t rv" style="--d:.9s">Не пытайся внедрить всё за один день. Выбери <b>одну сунну</b>, начни с неё и постепенно добавляй остальные</div>
 <div class="t rv" style="--d:1.3s;margin-top:22px">Ведь постоянство в благих делах — то, к чему стоит стремиться</div>
 <div class="card rv shine" style="--d:1.8s;margin-top:36px;font-size:32px;text-align:center">Пусть Аллах сделает нас из тех, кто любит сунну Его Посланника {S} и следует ей. <b style="color:#F7C9A8">Амин</b></div>
"""),
page(11,"green",f"""
 <div class="cnt pop" style="--d:.1s">Дорогая сестра</div>
 <div class="t rv" style="--d:.4s;font-size:34px;margin-top:20px;color:#E4E9E8">Если ты ищешь место, где <b>Коран занимает особое место</b>, где с заботой работают над правильностью чтения, исправляют ошибки, изучают адаб и проводят время в поддерживающей женской среде, —</div>
 {lines("мы будем рады|видеть тебя в нашем|<span class=o>женском коммьюнити</span>",62,1.0)}
 <div class="t rv" style="--d:1.6s;font-size:34px;margin-top:34px">Чтобы присоединиться, напиши слово</div>
 <div class="pop" style="--d:2.0s"><div class="cta shine" style="margin-top:24px">«КОММЬЮНИТИ»</div></div>
""",moon=True),
]
for f in D.glob("c*.html"): f.unlink()
for i,h in enumerate(SL,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
