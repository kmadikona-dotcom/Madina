import sys
sys.path.insert(0,'/home/user/Madina/carousel')
from cute_icons import face, sp, sh, hl
O='stroke="#2F4B47" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
CUP=f'''{sh(100,172,62)}
<ellipse cx="100" cy="160" rx="70" ry="14" fill="#F4C9C2" {O}/>
<path d="M50 88h100l-10 62q-2 10-12 10H72q-10 0-12-10z" fill="#FFFFFF" {O}/>
<path d="M150 100q26 0 22 22q-4 18-28 16" fill="none" {O}/>
<ellipse cx="100" cy="88" rx="50" ry="10" fill="#8B5A3C" {O}/>
{face(100,122,1.0)}
<path d="M80 66q-8-12 0-22t0-22M100 62q-8-12 0-22t0-22M120 66q-8-12 0-22t0-22" fill="none" stroke="#A5E0D5" stroke-width="5" stroke-linecap="round"/>
{hl(66,108,5,12,-10)}{sp(160,60,9)}{sp(38,70,7,'#A5E0D5')}'''
pattern="""url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><g fill='none' stroke='white' stroke-width='2'><rect x='60' y='60' width='60' height='60'/><rect x='60' y='60' width='60' height='60' transform='rotate(45 90 90)'/></g></svg>")"""
css=f'''*{{margin:0;padding:0;box-sizing:border-box}} body{{background:#222;display:flex;flex-wrap:wrap;gap:30px;padding:30px}}
.s{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#175852;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;padding:300px 70px 290px;font-family:Montserrat}}
.s.d{{background:#0E3F3A}}
.s::before{{content:"";position:absolute;inset:0;opacity:.07;background-image:{pattern};background-size:180px}}
.s::after{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,rgba(165,224,213,.18),transparent 60%)}}
.s>*{{position:relative;z-index:1}}
.n{{position:absolute!important;top:250px;left:80px;font:500 36px Oswald;letter-spacing:.1em;color:#A5E0D5}}
.pill{{border:3px solid #A5E0D5;border-radius:60px;padding:12px 36px;font:700 32px Montserrat;color:#A5E0D5;white-space:nowrap}}
.ic{{width:330px;height:330px;border-radius:50%;background:#F4E9D4;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 30px 70px rgba(0,0,0,.3)}}
.ic svg{{width:270px;height:270px}}
.ph{{font:700 84px/1.7 Amiri;direction:rtl;text-align:center}}
.ph b,.row .a b,.bub .a b{{color:#A5E0D5;font-weight:700}}
.hero{{font:700 200px/1.75 Amiri;direction:rtl;margin:0 0 -50px}}
.tr{{font:600 italic 40px/1.3 Montserrat;color:#A5E0D5;text-align:center}}
.ru{{font:700 76px/1.15 Oswald;text-transform:uppercase;text-align:center}}
.ru span{{background:#fff;color:#0B302C;padding:2px 28px 8px;display:inline-block}}
.big{{font:700 104px/1.15 Oswald;text-transform:uppercase;text-align:center}}
.pl{{background:#A5E0D5;color:#0B302C;padding:0 24px 8px;display:inline-block}}
.it{{font:800 italic 46px/1.3 Montserrat;color:#A5E0D5;text-align:center}}
.sm{{font:500 40px/1.45 Montserrat;color:#E4F6F2;text-align:center;max-width:930px}}
.sm b{{color:#fff;font-weight:800}}
.cubes{{display:flex;flex-direction:row-reverse;gap:18px;justify-content:center}}
.cube{{background:#F4E9D4;color:#0B302C;border-radius:24px;padding:10px 22px 18px;text-align:center;box-shadow:0 10px 0 #A5E0D5}}
.cube .a{{font:700 56px/1.6 Amiri;direction:rtl}} .cube .r{{font:700 28px Montserrat;color:#175852}}
.rows{{display:flex;flex-direction:column;gap:20px;width:940px}}
.row{{background:rgba(255,255,255,.08);border:2px solid rgba(165,224,213,.4);border-radius:28px;padding:14px 34px;display:flex;align-items:center;justify-content:space-between;gap:20px}}
.row .a{{font:700 60px/1.6 Amiri;direction:rtl;white-space:nowrap}}
.row .r{{font:600 36px/1.3 Montserrat;color:#E4F6F2}}
.gap{{flex:none;width:900px}}
.steps{{display:flex;flex-direction:column;align-items:center;gap:6px}}
.steps div{{font:700 80px/1.1 Oswald;text-transform:uppercase}} .steps i{{font:700 56px Montserrat;color:#A5E0D5;font-style:normal}}
.bub{{max-width:900px;border-radius:36px;padding:20px 36px 26px}}
.bub .a{{font:700 60px/1.6 Amiri;direction:rtl}} .bub .r{{font:600 34px/1.35 Montserrat}}
.b1{{align-self:flex-start;background:#fff;color:#0B302C;border-bottom-left-radius:6px}} .b1 .a b{{color:#175852}}
.b2{{align-self:flex-end;background:#A5E0D5;color:#0B302C;border-bottom-right-radius:6px;text-align:right}} .b2 .a b{{color:#0E3F3A;text-decoration:underline}}
.tip{{background:#F4E9D4;color:#0B302C;border-radius:24px;padding:14px 30px;font:600 34px/1.5 Montserrat;text-align:center}}
.tip .a{{font:700 44px Amiri}}
'''
def row(a,r): return f'<div class="row"><div class="r">{r}</div><div class="a">{a}</div></div>'
def gap(h): return f'<div class="gap" style="height:{h}px"></div>'
S=[]
S.append(('d','',f'''<div class="pill">РАЗГОВОРНЫЙ АРАБСКИЙ</div>
<div class="big">10 СЛОВ<br>= <span class="pl">? ФРАЗ</span></div>
<div class="sm">Сколько фраз можно сказать,<br>зная всего <b>10 арабских слов</b>? 🤔</div>
<div class="it">Спорим, больше,<br>чем ты думаешь 😉</div>{gap(260)}<div class="sm">Жми 👉</div>'''))
S.append(('','',f'''<div class="pill">ФРАЗА-ОСНОВА</div>
<div class="ic"><svg viewBox="0 0 200 200">{CUP}</svg></div>
<div class="ph">أَشْرَبُ الْقَهْوَةَ فِي الصَّبَاحِ</div>
<div class="tr">[а́шрабу ль-ка́хвата фи с-саба́х]</div>
<div class="ru"><span>Я пью кофе утром</span></div>
<div class="cubes"><div class="cube"><div class="a">أَشْرَبُ</div><div class="r">я пью</div></div><div class="cube"><div class="a">الْقَهْوَةَ</div><div class="r">кофе</div></div><div class="cube"><div class="a">فِي الصَّبَاحِ</div><div class="r">утром</div></div></div>'''))
S.append(('','',f'''<div class="pill">МЕНЯЕМ ОДИН КУБИК 🔄</div>
<div class="big" style="font-size:90px">НАПИТОК</div>
<div class="rows">{row('أَشْرَبُ <b>الشَّايَ</b>','я пью чай 🍵')}{row('أَشْرَبُ <b>الْحَلِيبَ</b>','я пью молоко 🥛')}{row('أَشْرَبُ <b>الْمَاءَ</b>','я пью воду 💧')}{row('أَشْرَبُ <b>الْعَصِيرَ</b>','я пью сок 🧃')}</div>
<div class="tip">ша́й · хали́б · ма́’ · ‘аси́р</div>'''))
S.append(('','',f'''<div class="pill">ПРОВЕРКА ✅</div>
<div class="big" style="font-size:92px">КАК СКАЗАТЬ<br><span class="pl">«Я ПЬЮ ВОДУ</span><br>УТРОМ»? 💧🌅</div>{gap(520)}'''))
S.append(('','',f'''<div class="pill">МЕНЯЕМ ЕЩЁ КУБИК 🔄</div>
<div class="big" style="font-size:90px">ВРЕМЯ ⏰</div>
<div class="rows">{row('<b>فِي الصَّبَاحِ</b>','утром 🌅')}{row('<b>فِي الْمَسَاءِ</b>','вечером 🌇')}{row('<b>فِي اللَّيْلِ</b>','ночью 🌙')}{row('<b>كُلَّ يَوْمٍ</b>','каждый день 📅')}</div>
<div class="tip">фи ль-маса́’ · фи ль-ля́йль · ку́лля йаум</div>'''))
S.append(('d','',f'''<div class="big">5 × 4 =<br><span class="pl">20 ФРАЗ 🤯</span></div>
<div class="sm">5 напитков × 4 времени.<br>А слов ты выучил(а) всего <b>10</b></div>
<div class="rows">{row('أَشْرَبُ الْعَصِيرَ كُلَّ يَوْمٍ','Я пью сок<br>каждый день')}{row('أَشْرَبُ الْحَلِيبَ فِي اللَّيْلِ','Я пью молоко<br>ночью')}</div>{gap(250)}'''))
S.append(('','',f'''<div class="pill">НОВЫЙ КУБИК 🤝</div>
<div class="hero">مَعَ</div><div class="tr">[ма́‘а]</div><div class="ru"><span>С</span></div>
<div class="ph" style="font-size:76px">أَشْرَبُ الشَّايَ <b>مَعَ</b> الْحَلِيبِ</div>
<div class="tr">[а́шрабу ш-ша́йа ма́‘а ль-хали́б]</div>
<div class="sm">Я пью чай с молоком 🍵🥛</div>
<div class="it">Самая казахская фраза<br>на арабском 😄</div>'''))
S.append(('','',f'''<div class="pill">مَعَ РАБОТАЕТ И С ЛЮДЬМИ 👨‍👩‍👧</div>
<div class="ph" style="font-size:76px">أَشْرَبُ الشَّايَ <b>مَعَ أُمِّي</b><br>فِي الْمَسَاءِ</div>
<div class="tr">[а́шрабу ш-ша́йа ма́‘а у́мми фи ль-маса́’]</div>
<div class="ru"><span>Я пью чай с мамой</span><br><span>вечером 🤍</span></div>{gap(300)}'''))
S.append(('','',f'''<div class="pill">ХОЧЕШЬ СКАЗАТЬ «НЕ»? ❌</div>
<div class="hero">لَا</div><div class="tr">[ля]</div><div class="ru"><span>НЕ</span></div>
<div class="ph" style="font-size:76px"><b>لَا</b> أَشْرَبُ الْقَهْوَةَ فِي اللَّيْلِ</div>
<div class="tr">[ля а́шрабу ль-ка́хвата фи ль-ля́йль]</div>
<div class="sm">Я не пью кофе ночью 🌙</div>
<div class="it">Просто поставь لَا<br>перед глаголом</div>'''))
S.append(('','',f'''<div class="pill">СОБЕРИ САМ 🧩</div>
<div class="big" style="font-size:92px">«Я <span class="pl">НЕ</span> ПЬЮ СОК<br>ВЕЧЕРОМ»</div>
<div class="sm">Выбери правильный вариант 👇</div>{gap(520)}'''))
S.append(('d','',f'''<div class="pill">НАСТОЯЩИЙ ДИАЛОГ 💬</div>
<div class="bub b1"><div class="a">هَلْ تَشْرَبُ الْقَهْوَةَ؟</div><div class="r">Ты пьёшь кофе?</div></div>
<div class="bub b2"><div class="a">لَا، أَشْرَبُ الشَّايَ مَعَ الْحَلِيبِ<br>كُلَّ يَوْمٍ</div><div class="r">Нет, я пью чай с молоком<br>каждый день 🍵</div></div>
<div class="tip">Девушке говорят: <span class="a">هَلْ تَشْرَبِينَ؟</span> [ташраби́на]</div>
<div class="sm">هَلْ [халь] — превращает фразу в вопрос</div>'''))
S.append(('d','',f'''<div class="big" style="font-size:96px">СМОТРИ,<br><span class="pl">ЧТО ПОЛУЧИЛОСЬ</span> 👀</div>
<div class="steps"><div>12 слов</div><i>↓</i><div>50+ фраз</div><i>↓</i><div><span class="pl">живой диалог</span></div></div>
<div class="sm">И ты <b>НЕ</b> зубрил(а) списки.<br>Ты сразу <b>говорил(а)</b> 🗣️</div>'''))
S.append(('','',f'''<div class="big">ТВОЯ<br><span class="pl">ОЧЕРЕДЬ</span> ✍️</div>
<div class="sm">Напиши по-арабски:<br><b>что ты пьёшь, когда и с кем?</b></div>
<div class="tip"><span class="a">أَشْرَبُ … مَعَ … فِي …</span></div>
<div class="sm">Пиши в стикере 👇</div>{gap(440)}'''))
S.append(('d','',f'''<div class="pill">ТАК УСТРОЕН НАШ КУРС ✨</div>
<div class="steps"><div>СЛОВО</div><i>↓</i><div>ФРАЗА</div><i>↓</i><div><span class="pl">РАЗГОВОР</span></div></div>
<div class="sm">Учим слова и <b>сразу говорим их вслух</b> —<br>с преподавателем и в живой практике.<br>Без бесконечной зубрёжки.</div>
<div class="it">Хочешь заговорить<br>на арабском? 👇</div>{gap(170)}'''))
n=len(S)
out=''.join(f'<section class="s {c}" id="p{i+1}"><div class="n">{i+1:02d} / {n:02d}</div>{h}</section>' for i,(c,_,h) in enumerate(S))
FONTS='<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;1,600;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">'
open('blitz-frazy.html','w').write(f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Слово → фраза → разговор</title>{FONTS}<style>{css}</style></head><body>{out}</body></html>')
print(n)
