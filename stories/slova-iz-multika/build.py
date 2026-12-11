import sys
sys.path.insert(0,'/home/user/Madina/carousel')
from cute_icons import I, DEFS
W=[('فُسْتَان','фустан','платье','fustan','Девочка держит его в руках 👗'),
   ('أُمِّي','у́мми','мама (моя)','ummi','ـِي на конце = «мой, моя»'),
   ('جِدًّا','джи́ддан','очень','jiddan','Ставится после слова: جَمِيلٌ جِدًّا — очень красивый'),
   ('اِشْتَرَيْتُ','иштара́йту','я купила','ishtara','Глагол اِشْتَرَى — «покупать»'),
   ('الْعِيد','аль-‘и́йд','праздник','eid','الْعِيدُ الْمَاضِي — прошлый праздник'),
   ('أَجَلْ','а́джаль','да','ajal','То же, что نَعَمْ, но звучит книжно и красиво')]
pattern="""url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><g fill='none' stroke='white' stroke-width='2'><rect x='60' y='60' width='60' height='60'/><rect x='60' y='60' width='60' height='60' transform='rotate(45 90 90)'/></g></svg>")"""
css=f'''*{{margin:0;padding:0;box-sizing:border-box}} body{{background:#222;display:flex;flex-wrap:wrap;gap:30px;padding:30px}}
/* безопасная зона рилса/сторис: y 240–1680, x 45–1030 */
.s{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#175852;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;padding:280px 70px 300px;font-family:Montserrat}}
.s.d{{background:#0E3F3A}}
.s::before{{content:"";position:absolute;inset:0;opacity:.07;background-image:{pattern};background-size:180px}}
.s::after{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,rgba(165,224,213,.18),transparent 60%)}}
.s>*{{position:relative;z-index:1}}
.n{{position:absolute!important;top:250px;left:80px;font:500 36px Oswald;letter-spacing:.1em;color:#A5E0D5}}
.pill{{border:3px solid #A5E0D5;border-radius:60px;padding:12px 36px;font:700 32px Montserrat;color:#A5E0D5;white-space:nowrap}}
.ic{{width:480px;height:480px;border-radius:50%;background:#F4E9D4;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 30px 70px rgba(0,0,0,.3)}}
.ic svg{{width:390px;height:390px}}
.ar{{font:700 170px/1.6 Amiri;direction:rtl;text-align:center;margin:-8px 0 -16px}}
.tr{{font:600 italic 50px Montserrat;color:#A5E0D5}}
.ru{{font:700 100px/1.1 Oswald;text-transform:uppercase;text-align:center}}
.ru span{{background:#fff;color:#0B302C;padding:2px 30px 10px;display:inline-block}}
.note{{background:#A5E0D5;color:#0B302C;border-radius:28px;padding:22px 34px;font:600 34px/1.5 Montserrat;text-align:center;max-width:920px}}
.note .a{{font:700 44px Amiri}}
.big{{font:700 110px/1.15 Oswald;text-transform:uppercase;text-align:center}}
.pl{{background:#A5E0D5;color:#0B302C;padding:0 26px 8px;display:inline-block}}
.it{{font:800 italic 50px/1.25 Montserrat;color:#A5E0D5;text-align:center}}
.sm{{font:500 40px/1.4 Montserrat;color:#CFF1EA;text-align:center}}
.chips{{display:flex;flex-wrap:wrap;justify-content:center;gap:18px;max-width:940px}}
.chips span{{font:700 74px/1.5 Amiri;background:rgba(255,255,255,.1);border:2px solid rgba(165,224,213,.45);border-radius:24px;padding:0 26px}}
'''
n=len(W)+2;out=[]
out.append(f'''<section class="s d" id="p1"><div class="n">01 / {n:02d}</div>
<div class="pill">СЛОВА ИЗ МУЛЬТИКА</div>
<div class="ic" style="width:400px;height:400px"><svg viewBox="0 0 200 200" style="width:320px;height:320px">{DEFS}{I['fustan']}</svg></div>
<div class="big">{len(W)} СЛОВ<br><span class="pl">ИЗ ОДНОЙ</span><br>СЦЕНЫ</div>
<div class="sm">Запомни их — в конце покажем,<br>как они звучат в мультфильме 🎬</div></section>''')
for i,(a,t,r,k,note) in enumerate(W):
    import re
    note=re.sub(r'([؀-ۿ][؀-ۿً-ْ ]*[؀-ۿً-ْ])',r'<span class="a">\1</span>',note)
    out.append(f'''<section class="s" id="p{i+2}"><div class="n">{i+2:02d} / {n:02d}</div>
<div class="pill">СЛОВО {i+1} ИЗ {len(W)}</div>
<div class="ic"><svg viewBox="0 0 200 200">{DEFS}{I[k]}</svg></div>
<div class="ar">{a}</div><div class="tr">[{t}]</div>
<div class="ru"><span>{r}</span></div>
<div class="note">{note}</div></section>''')
chips=''.join(f'<span>{a}</span>' for a,*_ in W)
out.append(f'''<section class="s d" id="p{n}" style="gap:60px"><div class="n">{n:02d} / {n:02d}</div>
<div class="big" style="font-size:96px">ТЕПЕРЬ<br><span class="pl">ПОСМОТРИТЕ,</span><br>КАК ЭТИ СЛОВА<br>ЗВУЧАТ В ВИДЕО</div>
<div class="chips">{chips}</div>
<div class="it">Смотри следующую сторис 🎬👉</div></section>''')
FONTS='<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Montserrat:ital,wght@0,500;0,600;0,700;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">'
open('/home/user/Madina/stories/slova-iz-multika/slova-iz-multika.html','w').write(f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Слова из мультика</title>{FONTS}<style>{css}</style></head><body>{"".join(out)}</body></html>')
