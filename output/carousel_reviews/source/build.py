import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
CSS=CSS.replace("@import url('https://fonts.googleapis.com/css2?family=Oswald","@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@1,500;1,600;1,700&family=Oswald")
CSS+="""
.rv{width:920px;background:#fff;border-radius:40px;padding:64px 60px 48px;text-align:left;position:relative;box-shadow:0 18px 44px rgba(31,43,40,.10);color:#1F2B28}
.rv .qm{position:absolute;top:-46px;left:48px;width:100px;height:100px;border-radius:50%;background:#E8742F;color:#fff;font-family:Lora,serif;font-style:italic;font-weight:700;font-size:120px;line-height:150px;text-align:center}
.rv p{font-weight:500;font-size:33px;line-height:1.5}
.rv p+p{margin-top:18px}
.rv em{font-family:Lora,serif;font-style:italic;font-weight:600;font-size:1.22em;color:#4F6F67;line-height:1.3;background:linear-gradient(transparent 62%,rgba(232,116,47,.22) 62%)}
.rv .who{display:flex;align-items:center;gap:20px;margin-top:36px;padding-top:28px;border-top:2px solid #EFEAE0}
.rv .av{width:76px;height:76px;border-radius:50%;background:#E9E2D6;overflow:hidden;display:flex;align-items:flex-end;justify-content:center;flex:0 0 auto}
.rv .av svg{width:66px;height:80px;margin-bottom:-6px}
.rv .who b{display:block;font-family:Oswald;font-weight:700;font-size:32px;text-transform:uppercase;letter-spacing:1px}
.rv .who span{font-weight:600;font-size:24px;color:#65817A}
.rv .st{margin-left:auto;color:#E8742F;font-size:30px;letter-spacing:4px}
.lead{font-family:Lora,serif;font-style:italic;font-weight:600}
.mini{width:920px;background:#fff;border-radius:30px;padding:34px 44px;text-align:left;color:#1F2B28;font-weight:500;font-size:31px;line-height:1.45;box-shadow:0 12px 30px rgba(31,43,40,.08);margin-top:26px}
.mini em{font-family:Lora,serif;font-style:italic;font-weight:600;font-size:1.2em;color:#4F6F67;background:linear-gradient(transparent 62%,rgba(232,116,47,.22) 62%)}
.mini .nm{display:block;margin-top:14px;font-family:Oswald;font-weight:700;font-size:24px;letter-spacing:1px;text-transform:uppercase;color:#65817A}
.green .rv,.green .mini{box-shadow:0 18px 44px rgba(0,0,0,.18)}
"""
SIL=(D/"sil.svg.txt").read_text().replace("C1","#4F6F67").replace("C2","#3E5A53").replace("C3","rgba(247,243,236,.16)")
N=15
import re
SILG=re.sub(r"</?svg[^>]*>","",SIL)
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N:02d}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
def rv(paras,who="",sub="ученица курса ИТ"):
    ps="".join(f"<p>{p}</p>" for p in paras)
    return f"""<div class=rv><div class=qm>“</div>{ps}<div class=who><div class=av>{SIL}</div><div><b>{who}</b><span>{sub}</span></div><div class=st>★★★★★</div></div></div>"""
def head(k,h): return f'<div class=kick>{k}</div><div class=h style="font-size:56px;margin-bottom:64px">{h}</div>'
S=[
page(1,"green",f"""
 <div style="position:absolute;top:0;left:0;right:0;text-align:center"><div class=kick>Отзывы наших учениц</div></div>
 <div class=lead style="position:absolute;top:56px;left:0;right:0;font-size:47px;line-height:1.3;color:#fff;text-align:center">«Вы стали причиной того, что я&nbsp;стала больше изучать Коран — именно так, как положено. Вы дали мне понять его <span style="color:#F28A4A">глубину и&nbsp;важность</span>»</div>
 <svg style="position:absolute;left:170px;top:360px" width="560" height="590" viewBox="0 -30 600 640">
  <defs>
   <linearGradient id=ag x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#FBF7F0"/><stop offset=1 stop-color="#F1DFCB"/></linearGradient>
   <radialGradient id=gl cx=".5" cy=".42" r=".5"><stop offset=0 stop-color="#FFE2C4" stop-opacity="1"/><stop offset=".55" stop-color="#F7C79F" stop-opacity=".55"/><stop offset=1 stop-color="#F7C79F" stop-opacity="0"/></radialGradient>
   <clipPath id=cp><path d="M40 640V250C40 120 170 40 300 0C430 40 560 120 560 250V640Z"/></clipPath>
  </defs>
  <path d="M14 640V246C14 104 156 18 300 -24C444 18 586 104 586 246V640" fill="none" stroke="#F28A4A" stroke-width="4" opacity=".9"/>
  <path d="M40 640V250C40 120 170 40 300 0C430 40 560 120 560 250V640Z" fill="url(#ag)"/>
  <g clip-path="url(#cp)">
   <ellipse cx="420" cy="250" rx="300" ry="280" fill="url(#gl)"/>
   <image href="girl_color.png" x="58" y="196" width="450" height="414"/>
  </g>
 </svg>
 <div style="position:absolute;top:968px;left:0;right:0;text-align:center"><span style="display:inline-block;background:#E8742F;color:#fff;font-weight:800;font-size:24px;letter-spacing:5px;padding:14px 34px;border-radius:40px">ЛИСТАЙТЕ →</span></div>
"""),
page(2,"cream",head("Отзыв ученицы",'Довела <span class=o>до конца</span>')+rv(['Альхамдулиллах, вы первая, кто взял меня и <em>довёл до конца!</em>', 'Махраджи не знала. <em>Сыфаты даже не снились мне.</em>', 'Спасибо за трепетную работу, сабр и ответы на все наши вопросы.'],who='Шахноза, 38 лет')),
page(3,"green",head("Отзыв ученицы",'Знания, которые <span class=o>остаются</span>')+rv(['Вы доносите информацию, разжёвывая её, — и <em>она ложится в память, как будто всегда там была.</em>', 'Мягко направляете и к каждой подбираете нужные слова.'],who='Зауреш, 39 лет'),moon=True),
page(4,"cream",head("Отзыв ученицы",'Уже читаем <span class=o>целые суры</span>')+rv(['Мы пришли, не умея произнести один слог красиво и правильно, а <em>сегодня мы уже можем читать целые суры.</em>', 'Вы исправили наши <em>махраджи во многих буквах</em> и научили читать каждую букву, давая ей её полное право.', '7 месяцев учёбы пролетели так быстро, и <em>уже видны результаты!</em>'],who='Эльмира, 37 лет')),
page(5,"green",head("Отзыв ученицы",'Любовь <span class=o>к Корану</span>')+rv(['Вы так ласково и бережно всё объясняли, даже когда нам было трудно.', 'В вас столько любви к Корану, и <em>эта любовь передавалась нам на каждом уроке.</em>', 'Рядом с вами хотелось учиться, стараться и <em>становиться ближе к Аллаху.</em>'],who='Зауреш, г. Павлодар'),moon=True),
page(6,"cream",head("Отзыв ученицы",'Самые <span class=o>баракатные месяцы</span>')+rv(['Радостно, что <em>сдали экзамен</em>, и грустно, что 5 месяцев пролетели так быстро.', '<em>Самые баракатные месяцы были.</em> Ин шаа Аллах, и дальше будем с чтением и изучением Корана.'],who='Зауреш Ахметова')),
page(7,"green",head("Отзыв ученицы",'С нуля — <span class=o>до чтения Корана</span>')+rv(['В начале курса я даже <em>не знала ни одной буквы Корана</em>, а теперь меня обучили его чтению!', 'Спасибо за труд, терпение, поддержку, наставления и <em>мягкие исправления.</em>'],who='Гулназ, г. Алматы'),moon=True),
page(8,"cream",head("Отзыв ученицы",'Легко <span class=o>и понятно</span>')+rv(['<em>Вы легко и понятно всё доносите до нас.</em> Нам очень повезло, что мы попали именно к вам!', 'Дай Аллах и дальше мне быть вашей ученицей.'],who='Маргарита, г. Екатеринбург')),
page(9,"green",head("Отзыв ученицы",'Экзамен <span class=o>без страха</span>')+rv(['Перед экзаменом я несколько ночей не спала, думала, что не пройду на углублённый уровень.', 'Но экзамен прошёл так спокойно, что <em>у меня больше этих страхов никогда не будет.</em>', 'Даже на экзамене вы поддерживали каждую из нас, и <em>мы позабыли о страхе.</em>'],who='Гулжахон Исмаилова'),moon=True),
page(10,"cream",head("Отзыв ученицы",'Ближе <span class=o>к Корану</span>')+rv(['Спасибо за каждый урок, за каждое объяснение, за терпение и искренность.', 'Вы не просто учили нас, а <em>помогали становиться лучше</em> и приближали нас к пониманию прекрасного мира <em>арабского языка и Корана.</em>'],who='Бахаргуль, г. Жаркент')),
page(11,"green",head("Отзыв ученицы",'Сильная <span class=o>теория</span>')+rv(['Аллах одарил вас талантом доносить информацию, и <em>благодаря этому у всех у нас теория очень хорошо!</em>', 'Вы от всей души и от всего сердца делитесь своими знаниями.'],who='Эльмира, г. Жаркент'),moon=True),
page(12,"cream",head("Отзыв ученицы",'Правила — <span class=o>легко</span>')+rv(['Спасибо за то, как терпеливо, понятно и с любовью вы объясняли нам каждое правило!', 'Сложное становилось лёгким, а <em>правила, которые раньше казались трудными, теперь укладываются в сердце</em> с любовью к Корану.'],who='Гулназ Мирзаева')),
page(13,"green",head("Отзыв ученицы",'Все <span class=o>тонкости</span>')+rv(['Благодарю за все уроки, в которых вы <em>выкладывались на 1000%.</em>', 'Спасибо, что объясняли каждую тему, <em>разжёвывая все тонкости и детали.</em>'],who='Жамиля Исаева'),moon=True),
page(14,"cream",head("Отзыв ученицы",'Путь, который <span class=o>меняет</span>')+rv(['Вы стали причиной нашей <em>трансформации в лучшие версии себя.</em>', 'Каждая набралась знаний и опыта. Каждая сделала вклад в мою душу, и <em>такой, как раньше, я уже никогда не буду</em>, ин шаа Аллах.'],who='Хеди, 39 лет')),
page(15,"green","""
 <div class=kick>Ваш первый шаг</div>
 <div class=h style="font-size:84px">Хотите тоже <span class=o>сделать свой первый шаг</span> к Корану?</div>
 <div class=rule></div>
 <div class=t style="font-size:38px">Станьте одной из наших учениц — начните с первой буквы, а дальше мы пройдём этот путь <b>вместе</b></div>
 <div class=t style="font-size:34px;margin-top:40px">Напишите в комментариях слово</div>
 <div class=cta>АЛИФБА</div>
""",moon=True),
]
SIDE=(D/"side3.svg.txt").read_text()
for k,v in {"1":"#4F6F67","2":"#476961","3":"rgba(247,243,236,.16)","4":"#FFFFFF","5":"#F3ECE0","6":"#B9824F"}.items(): SIDE=SIDE.replace(f"@{k}@",v)
S[0]=S[0].replace("SILX",SIDE)
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
