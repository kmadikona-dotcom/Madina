import re
src=open('/home/user/Madina/stories/blitz-frazy/build.py').read()
css=re.search(r"css=f'''(.*?)'''",src,re.S).group(1).replace('{{','{').replace('}}','}')
css=css.replace('{pattern}',re.search(r'pattern="""(.*?)"""',src,re.S).group(1))
css+='''.card{margin-top:40px;position:relative;background:#fff;color:#123B36;border-radius:40px;padding:80px 56px 50px;width:940px;box-shadow:0 30px 70px rgba(0,0,0,.3)}
.card .q{position:absolute;top:-70px;left:50px;font:700 220px/1 Georgia,serif;color:#A5E0D5}
.card p{font:500 40px/1.5 Montserrat}.card p.small{font-size:36px}
.card b{background:#A5E0D5;color:#0B302C;font-weight:700;padding:0 8px;border-radius:8px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.who{display:flex;align-items:center;gap:22px;margin-top:34px;padding-top:28px;border-top:2px solid #E3EFEC}
.av{width:84px;height:84px;border-radius:50%;background:#175852;color:#A5E0D5;font:700 44px/84px Oswald;text-align:center;flex:none}
.nm{font:800 38px Montserrat;color:#175852}.rl{font:500 30px Montserrat;color:#5A7A75}
.trn{font:600 italic 36px/1.45 Montserrat;color:#A5E0D5;text-align:center;max-width:920px}
.stars{font-size:44px;letter-spacing:6px}'''
R=[('kz','Жанар','курс оқушысы','Араб тілі сабақтары керемет өтіп жатыр! Жеңіл, өте жеңіл методикамен тіл үйренсе де болады екен деп қалдым 😄 <b>15 жыл үйренген ағылшын тілінің алдында араб тілін үш-төрт айда сөйлеп кеткенімізге</b> әлі де сене алар емеспін!','Не могу поверить: английский учила 15 лет, а на арабском заговорила за 3–4 месяца!'),
('kz','Гульдана','курс оқушысы','Сабақ өткізу методикасы, әр оқушымен жұмыс істеуі, түсіндіруі, үй тапсырмасын тексерудегі кері байланыс өте ұнады. <b>Сабақты арабша жүргізу әдісінен басында қорыққам, бірақ қазір көп сөз таныс болып, жаттап та қалдым</b> 😊','Сначала боялась, что урок ведут на арабском, а теперь многие слова знакомы и запомнились'),
('kz','Гульзат','курс оқушысы','Сабақ өте пайдалы, <b>түсіндіруі жеңіл әрі түсінікті.</b> Маған әсіресе ұстаздың сабақты қарапайым жеткізгені ұнады. Бұл курсты міндетті түрде басқаларға да ұсынар едім. Рақмет сіздерге! 🤍','Объясняют легко и понятно — обязательно посоветую курс другим'),
('ru','','ученица курса','С самого начала казалось сложно, но Альхамдулиллях, всё даётся легче. Даже если не знаешь дословный перевод новых слов, уже понимаешь, о чём говорит это слово. <b>Зная пару слов, уже можно составлять разные предложения к разным лицам</b>',''),
('ru','','ученица курса','Уроки проходят спокойно, не торопливо, всё успеваем. Устаза найдёт подход к каждой из нас, и группы небольшие — это очень удобно! <b>Сколько курсов начинала, но оставляла — а здесь такого нет:</b> всё доходчиво и терпеливо объясняют, проверяют чтение и д/з, ведут за руку, как говорится 😍',''),
('ru','Ирада','ученица курса','Уроки проходят на одном дыхании, материал объясняют очень доступно и понятно. <b>Я не просто учу язык — я чувствую, как приближаюсь к пониманию Слова Аллаха</b> 🤍',''),
('ru','Мадина','ученица курса','Всё чётко, ясно, без воды! Даже не хочется останавливаться! <b>Радует, что когда читаешь Коран, уже есть знакомые слова</b> 😭🤍',''),
('ru','Мадина','ученица курса','Я очень довольна уроками, всё доходчиво объясняют. <b>Игры мне очень нравятся — быстрее запоминаешь пройденные слова</b> ☺️','')]
R=[R[i] for i in (0,3,1,4,2,5,6,7)]
n=len(R)+2;S=[]
S.append(('d','''<div class="pill">ПІКІРЛЕР · ОТЗЫВЫ</div>
<div class="stars">⭐⭐⭐⭐⭐</div>
<div class="big">ЧТО ГОВОРЯТ<br><span class="pl">НАШИ УЧЕНИЦЫ</span> 🤍</div>
<div class="sm">Реальные отзывы с наших уроков<br>арабского языка</div><div class="it">Листай 👉</div>'''))
for lang,nm,rl,t,tr in R:
    pill='ОҚУШЫМЫЗДЫҢ ПІКІРІ 🤍' if lang=='kz' else 'ОТЗЫВ НАШЕЙ УЧЕНИЦЫ 🤍'
    name=nm or ('Наша ученица' if lang=='ru' else 'Оқушымыз')
    av=nm[:1] if nm else '🤍'
    pc=' class="small"' if len(t)>260 else ''
    trn=f'<div class="trn">«{tr}»</div>' if tr else ''
    S.append(('',f'''<div class="pill">{pill}</div>
<div class="card"><div class="q">“</div><p{pc}>{t}</p>
<div class="who"><div class="av">{av}</div><div><div class="nm">{name}</div><div class="rl">{rl if nm else ('курс арабского языка' if lang=='ru' else rl)}</div></div></div></div>{trn}'''))
S.append(('d','''<div class="pill">У НАС ОТЛИЧНАЯ НОВОСТЬ 🎉</div>
<div class="big" style="font-size:88px">ХОТИТЕ ТАКЖЕ<br><span class="pl">ПРАКТИКОВАТЬ</span><br>АРАБСКИЙ? 🗣️</div>
<div class="sm" style="font-size:44px">через <b>живую разговорную практику</b></div>
<div class="sm">🗓️ В январе стартует новый поток</div>
<div class="it">Переходите по ссылке 👇</div><div class="gap" style="width:900px;height:190px"></div>'''))
out=''.join(f'<section class="s {c}" id="p{i+1}"><div class="n">{i+1:02d} / {n:02d}</div>{h}</section>' for i,(c,h) in enumerate(S))
FONTS='<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;1,600;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">'
open('otzyvy.html','w').write(f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Отзывы</title>{FONTS}<style>{css}</style></head><body>{out}</body></html>')
print(n)
