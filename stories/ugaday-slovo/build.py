import re
src=open('/home/user/Madina/stories/blitz-frazy/build.py').read()
css=re.search(r"css=f'''(.*?)'''",src,re.S).group(1).replace('{{','{').replace('}}','}')
pattern=re.search(r'pattern="""(.*?)"""',src,re.S).group(1)
css=css.replace('{pattern}',pattern)
css+='''.ic{width:310px;height:310px}.emo{font-size:170px;line-height:1}
.word{font:700 150px/1.7 Amiri;direction:rtl;text-align:center;margin:-20px 0 -30px}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:16px 16px;max-width:960px;direction:rtl}
.chips span{font:700 54px/1.6 Amiri;background:rgba(255,255,255,.1);border:2px solid rgba(165,224,213,.45);border-radius:22px;padding:0 22px}
.gap{flex:none;width:900px}'''
W=[('مَقْهًى','ма́кхан','☕'),('صَدِيقَتِي','сади́кати','👭'),('طَلَبْنَا','таля́бна','🧾'),('تَمَشَّيْنَا','тамашша́йна','🚶‍♀️'),
   ('الْمُفَضَّلُ','аль-муфа́ддаль','🤍'),('الْعَشَاءُ','аль-‘аша́’','🍽️'),('لَذِيذَةٌ جِدًّا','лязи́за джи́ддан','🍰'),('إِلَى اللِّقَاءِ','иля ль-лика́’','👋')]
n=len(W)+2;S=[]
S.append(('d','''<div class="pill">ИЗ НАШЕГО НОВОГО ВИДЕО 🎬</div>
<div class="big">УГАДАЙ<br><span class="pl">СЛОВО</span> 🤔</div>
<div class="sm"><b>8 слов</b> из нашего нового видео.<br>Посмотрим, сколько угадаешь 😉</div>
<div class="it">Жми 👉</div>'''))
for i,(a,t,e) in enumerate(W):
    fs=' style="font-size:120px"' if len(a)>10 else ''
    S.append(('',f'''<div class="pill">СЛОВО {i+1} ИЗ {len(W)}</div>
<div class="ic"><span class="emo">{e}</span></div>
<div class="word"{fs}>{a}</div><div class="tr">[{t}]</div>
<div class="sm">Что значит это слово? 👇</div><div class="gap" style="height:420px"></div>'''))
chips=''.join(f'<span>{a}</span>' for a,_,_ in W)
S.append(('d',f'''<div class="big" style="font-size:84px">ВСЕ ЭТИ СЛОВА —<br><span class="pl">В НАШЕМ НОВОМ</span><br>ВИДЕО 🎬</div>
<div class="chips">{chips}</div>
<div class="it">Смотри и найди каждое 👀</div>
<div class="sm">Хочешь учить арабский<br><b>через разговорную практику?</b><br>Переходи по ссылке 👇</div><div class="gap" style="height:150px"></div>'''))
out=''.join(f'<section class="s {c}" id="p{i+1}"><div class="n">{i+1:02d} / {n:02d}</div>{h}</section>' for i,(c,h) in enumerate(S))
FONTS='<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;1,600;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">'
open('ugaday-slovo.html','w').write(f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Угадай слово</title>{FONTS}<style>{css}</style></head><body>{out}</body></html>')
print(n)
