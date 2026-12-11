# Сцены «как слово звучит в мультике»: фон с рамкой под видео и субтитром с подсветкой слова
L1='أَتَعْرِفِينَ يَا {ummi}، أَنَا <span class="gap">أحب</span> هَذَا {fustan} {jiddan}'
L1ru='Знаешь, {ummi_r}, я {jiddan_r} <span class="gapr">.</span> это {fustan_r}'
L2='إِنَّهُ الْفُسْتَانُ الَّذِي {ishtara} {eid} الْمَاضِي، أَلَيْسَ كَذَلِكَ؟'
L2ru='Это платье я {ishtara_r} на прошлый {eid_r}, верно?'
AR={'ummi':'أُمِّي','fustan':'الْفُسْتَانَ','jiddan':'جِدًّا','ishtara':'اشْتَرَيْتُهُ','eid':'الْعِيدَ'}
RU={'ummi_r':'мама','jiddan_r':'очень','fustan_r':'платье','ishtara_r':'купила','eid_r':'праздник'}
def fill(t,hl,d):
    return t.format(**{k:(f'<b>{v}</b>' if k.replace('_r','')==hl else v) for k,v in d.items()})
S={ # id: (chip arabic, chip ru, subtitles list)
 'fustan':('فُسْتَان','платье',[('дочка',fill(L1,'fustan',AR),fill(L1ru,'fustan',RU))]),
 'ummi':('أُمِّي','мама (моя)',[('дочка',fill(L1,'ummi',AR),fill(L1ru,'ummi',RU))]),
 'jiddan':('جِدًّا','очень',[('дочка',fill(L1,'jiddan',AR),fill(L1ru,'jiddan',RU))]),
 'ishtara':('اِشْتَرَيْتُهُ','я купила (его)',[('мама',fill(L2,'ishtara',AR),fill(L2ru,'ishtara',RU))]),
 'eid':('الْعِيد','праздник',[('мама',fill(L2,'eid',AR),fill(L2ru,'eid',RU))]),
 'ajal':('أَجَلْ','да',[('мама',fill(L2,'',AR),fill(L2ru,'',RU)),('дочка','<b>أَجَلْ</b>','<b>Да</b>')]),
}
pattern="""url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><g fill='none' stroke='white' stroke-width='2'><rect x='60' y='60' width='60' height='60'/><rect x='60' y='60' width='60' height='60' transform='rotate(45 90 90)'/></g></svg>")"""
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#222}}
/* безопасная зона: y 240–1680, x 45–1030, справа внизу (y>1160) не дальше x 890 */
.s{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0E3F3A;font-family:Montserrat;color:#fff}}
.s::before{{content:"";position:absolute;inset:0;opacity:.07;background-image:{pattern};background-size:180px}}
.s>*{{position:absolute}}
.pill{{top:262px;left:50%;transform:translateX(-50%);border:3px solid #A5E0D5;border-radius:60px;padding:10px 32px;font:700 30px Montserrat;color:#A5E0D5;white-space:nowrap}}
.chip{{top:346px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:22px;white-space:nowrap}}
.chip .a{{font:700 64px/1.3 Amiri;direction:rtl}}
.chip .r{{font:700 46px Oswald;text-transform:uppercase;background:#fff;color:#0B302C;padding:0 18px 4px}}
.fr{{top:460px;left:84px;width:912px;height:518px;background:#A5E0D5;border-radius:34px;box-shadow:0 20px 50px rgba(0,0,0,.35)}}
.card{{top:1000px;left:70px;right:70px;height:160px;background:#fff;border-radius:28px;padding:14px 26px;text-align:center;border-bottom:7px solid #A5E0D5;display:flex;flex-direction:column;justify-content:center}}
.who{{position:absolute;top:-17px;left:28px;background:#A5E0D5;color:#0B302C;border-radius:20px;padding:5px 16px;font:700 20px Montserrat;letter-spacing:.12em;text-transform:uppercase}}
.ar{{font:700 40px/1.6 Amiri;direction:rtl;color:#175852}}
.ru{{font:600 27px/1.25 Montserrat;color:#16302C}}
b{{background:#A5E0D5;color:#0B302C;border-radius:10px;padding:0 8px;font-weight:700}}
.ar b{{padding:0 10px}}
.gap{{display:inline-block;min-width:110px;border-bottom:5px solid #E9B949;background:#FFF3C4;border-radius:8px;color:transparent;margin:0 4px;line-height:1.1}}
.gapr{{display:inline-block;min-width:90px;border-bottom:4px solid #E9B949;background:#FFF3C4;border-radius:6px;color:transparent}}
.rep{{top:1205px;left:50%;transform:translateX(-50%);font:800 italic 40px Montserrat;color:#A5E0D5;white-space:nowrap}}
'''
out=[]
for k,(ca,cr,subs) in S.items():
    for j,(who,ar,ru) in enumerate(subs):
        out.append(f'''<section class="s" id="{k}_{j}"><div class="pill">КАК ЗВУЧИТ В МУЛЬТИКЕ</div>
<div class="chip"><span class="a">{ca}</span><span class="r">{cr}</span></div>
<div class="fr"></div>
<div class="card"><div class="who">{who}</div><div class="ar">{ar}</div><div class="ru">{ru}</div></div>
<div class="rep">Повтори вслух 🎧</div></section>''')
FONTS='<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Montserrat:ital,wght@0,500;0,600;0,700;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">'
open('/home/user/Madina/stories/slovo-v-video/sceny.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body>{"".join(out)}</body></html>')
