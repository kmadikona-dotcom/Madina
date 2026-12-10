import sys,re
sys.path.insert(0,'/home/user/Madina/carousel')
from cute_icons import I, DEFS
src=open('ma-haza-trendy.html').read()
css=src[src.index('<style>'):src.index('</style>')+8]
head=src[:src.index('<style>')].replace('Ма хаза? — выпуск «Тренды»','Слова для души — сторис')
ic=lambda k:f'<div class="card"><svg viewBox="0 0 200 200">{DEFS}{I[k]}</svg></div>'
def zone(h,hint,mock): return f'<div class="zone" style="height:{h}px"><div class="hint">{hint}</div><div class="mock">{mock}</div></div>'
def quiz(q,opts,ok):
    o=''.join(f'<div class="opt{" ok" if i==ok else ""}"><span class="l">{"ABC"[i]}</span><span style="font:600 36px Montserrat">{t}</span></div>' for i,t in enumerate(opts))
    return f'<div class="sticker"><div class="q">{q}</div>{o}</div>'
def poll(q,a,b,ar=False):
    f='font:700 52px Amiri' if ar else 'font:700 36px Montserrat'
    return f'<div class="sticker"><div class="q">{q}</div><div class="poll"><div style="{f}">{a}</div><div style="{f}">{b}</div></div></div>'
def slider(q,e): return f'<div class="sticker slider" style="padding:24px 40px"><div class="q" style="margin:0">{q}</div><div class="bar"><span>{e}</span></div></div>'
S=[]
S.append(('dark',f'''<div class="pill">СЛОВА ДЛЯ ДУШИ</div>
<div class="ar" style="font:700 150px/1.6 Amiri;color:#fff">كَلِمَاتٌ لِلْقَلْبِ</div>
<div class="title" style="font-size:110px;line-height:1.1">КАКОЕ СЛОВО<br><span class="plaque mint">НУЖНО ТЕБЕ</span><br>СЕГОДНЯ?</div>
<div class="small" style="margin-top:20px">Угадай значение — и найди своё 🤍</div>
<div class="tap">Жми на экран, чтобы начать 👆</div>'''))
rounds=[('صَبْر','Сабр','Терпение','sabr',['Свет','Терпение','Надежда'],1,poll('Тебе сейчас нужно терпение?','Да 🤲','Очень 🥹'),'Терпение — это не ждать, а сохранять сердце спокойным, пока ждёшь.'),
('نُور','Нур','Свет','nur',['Свет','Мудрость','Милость'],0,slider('Сколько света в твоём дне?','✨'),'Одно из прекрасных имён Аллаха — <span class="ar">النُّور</span> (ан-Нур), «Свет».'),
('سَكِينَة','Сакина','Умиротворение','sakina',['Благодарность','Прощение','Умиротворение'],2,poll('Тебе знакомо это чувство?','Да 🤍','Ищу его 🌙'),'Сакина — тихий покой, который Аллах ниспосылает в сердца верующих.'),
('أَمَل','Амаль','Надежда','amal',['Надежда','Скромность','Нежность'],0,slider('Сколько надежды у тебя сейчас?','🌈'),'Даже после самой долгой ночи приходит рассвет.')]
for a,t,r,k,opts,ok,stk,note in rounds:
    S.append(('',f'''<div class="rubric">مَا مَعْنَى؟</div>
<div class="title" style="font-size:90px">ЧТО ЗНАЧИТ СЛОВО?</div>
<div class="ar" style="font:700 170px/1.6 Amiri;color:#fff">{a}</div>
{zone(560,"Стикер «ВИКТОРИНА»<br>"+" · ".join(opts)+"<br>(верный: "+opts[ok]+")",quiz("Что значит «"+t+"»?",opts,ok))}'''))
    S.append(('dark',f'''<div class="pill">ПРАВИЛЬНЫЙ ОТВЕТ</div>
{ic(k)}
<div class="big-ar" style="font-size:120px;line-height:1.5">{a}</div>
<div class="translit">({t})</div>
<div class="title" style="font-size:76px"><span class="plaque">{r.upper()}</span></div>
<div class="note">{note}</div>
{zone(270 if 'poll' in stk else 230,"Стикер: см. текст в чате",stk)}'''))
S.append(('',f'''<div class="title" style="font-size:96px;line-height:1.1">А КАКОЕ<br><span class="plaque">ТВОЁ СЛОВО</span><br>НА СЕГОДНЯ?</div>
{ic('tumanina')}
{zone(300,"Стикер «ОПРОС»: سَكِينَة / بَرَكَة",poll("Выбери слово дня","سَكِينَة","بَرَكَة",True))}'''))
S.append(('dark',f'''<div class="title" style="font-size:100px;line-height:1.1">ВСЕ 22 СЛОВА<br><span class="plaque mint">В НОВОМ ПОСТЕ</span></div>
<div class="ital">с милыми картинками 🤍</div>
{zone(420,"Сюда — репост новой публикации<br>(кнопка «Поделиться» → «Добавить в историю»)",'<div class="sticker" style="text-align:center;font:700 40px Montserrat;padding:120px 40px">📮 ваш пост</div>')}
<div class="small" style="color:#fff;font-weight:600">Открыта предзапись на курс арабского</div>
{zone(150,"Стикер «ССЫЛКА» → wa.me",'<div style="text-align:center"><span class="link">🔗 ЗАПИСАТЬСЯ</span></div>')}'''))
n=len(S)
body=''.join(f'<section class="story{" dark" if c else ""}" id="s{i+1}"><div class="counter">{i+1:02d} / {n:02d}</div>{h}</section>\n' for i,(c,h) in enumerate(S))
extra='''<style>.story > .card{height:560px;margin:0 160px;border-radius:50%;width:560px;align-self:center}
.story.dark > .card{height:400px;width:400px}
.story > .ar{text-align:center;align-self:stretch}
.story.dark{gap:16px}
.story > .card svg{width:400px;height:400px}
.story.dark > .card svg{width:300px;height:300px}</style>'''
open('slova-dushi.html','w').write(head+css+extra+'</head><body>\n'+body+'</body></html>')
print(n)
