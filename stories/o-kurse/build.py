import re
src=open('/home/user/Madina/stories/blitz-frazy/build.py').read()
css=re.search(r"css=f'''(.*?)'''",src,re.S).group(1).replace('{{','{').replace('}}','}')
css=css.replace('{pattern}',re.search(r'pattern="""(.*?)"""',src,re.S).group(1))
css+='''.gap{flex:none;width:900px}.emo{font-size:130px;line-height:1}
.lst{display:flex;flex-direction:column;gap:18px;width:900px}
.li{background:rgba(255,255,255,.08);border:2px solid rgba(165,224,213,.4);border-radius:26px;padding:20px 32px;font:600 42px/1.3 Montserrat;display:flex;gap:22px;align-items:center}
.li i{font-style:normal;font-size:52px}
.flow{display:flex;flex-direction:column;align-items:center;gap:4px}.flow div{font:700 64px/1.1 Oswald;text-transform:uppercase}.flow i{font:700 46px Montserrat;color:#A5E0D5;font-style:normal}'''
def li(e,t): return f'<div class="li"><i>{e}</i><span>{t}</span></div>'
S=[]
S.append(('d','''<div class="emo">📚</div>
<div class="big" style="font-size:88px">ВЫ ЗАМЕЧАЛИ?</div>
<div class="sm" style="font-size:46px">Почти на всех курсах арабский<br>начинают <b>с грамматики</b></div>
<div class="sm">Правила, таблицы, исключения…<br>и всё сразу становится сложно 😵‍💫</div><div class="gap" style="height:280px"></div>'''))
S.append(('','''<div class="pill">МЫ РЕШИЛИ ПОМЕНЯТЬ ПОДХОД ✨</div>
<div class="big" style="font-size:84px">ОПОРА —<br>НЕ НА ГРАММАТИКУ,<br>А НА <span class="pl">РАЗГОВОРНУЮ</span><br><span class="pl">РЕЧЬ</span> 🗣️</div>
<div class="flow"><div>Сначала говорим</div><i>↓</i><div>Грамматика приходит</div><div>постепенно — через речь</div></div>'''))
S.append(('','''<div class="emo">👶</div>
<div class="big" style="font-size:80px">ВСПОМНИТЕ, КАК ВЫ<br><span class="pl">ЗАГОВОРИЛИ</span><br>НА РОДНОМ ЯЗЫКЕ</div>
<div class="sm" style="font-size:44px">Вы не учили правила.<br>Вы просто начали говорить —<br><b>сначала с ошибками, но говорили!</b></div>
<div class="it">Так же работает и арабский 🤍</div>'''))
S.append(('',f'''<div class="pill">С ЧЕГО МЫ НАЧИНАЕМ ГОВОРИТЬ? 💬</div>
<div class="lst">{li('👋','Знакомство и рассказ о себе')}{li('👨‍👩‍👧','Семья и близкие')}{li('🏡','Дом и мой день')}{li('🕌','Город, мечеть, магазин')}{li('✈️','Поездки и впечатления')}</div>
<div class="it">Темы, которые пригодятся в жизни</div>'''))
S.append(('',f'''<div class="big" style="font-size:96px">И ВЫ<br><span class="pl">НЕ ОДНИ</span> 🤍</div>
<div class="sm" style="font-size:44px">Рядом ваш преподаватель, который:</div>
<div class="lst">{li('🧭','направляет и помогает строить фразы')}{li('✍️','бережно исправляет ошибки')}{li('🌙','погружает в атмосферу живой арабской речи')}</div>'''))
S.append(('d','''<div class="pill">У НАС ОТЛИЧНАЯ НОВОСТЬ 🎉</div>
<div class="big" style="font-size:88px">В ЯНВАРЕ<br><span class="pl">СТАРТУЕТ</span><br>НОВЫЙ ПОТОК 🗓️</div>
<div class="sm" style="font-size:44px">Если вы давно мечтаете<br><b>наконец-то заговорить на арабском</b>,<br>сейчас самое время 🗣️</div>
<div class="it">Открыта предзапись — жмите 👇</div><div class="gap" style="height:190px"></div>'''))
n=len(S)
out=''.join(f'<section class="s {c}" id="p{i+1}"><div class="n">{i+1:02d} / {n:02d}</div>{h}</section>' for i,(c,h) in enumerate(S))
FONTS='<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;1,600;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">'
open('o-kurse.html','w').write(f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>О курсе</title>{FONTS}<style>{css}</style></head><body>{out}</body></html>')
print(n)
