# Генератор карусели «Слова для души» в стиле @global.arabic
G,M,Y,B,P='#175852','#A5E0D5','#E9B949','#F4E9D4','#E8B4B8'
S=f'stroke="{G}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
def wheat():
    g=''.join(f'<ellipse cx="{100+d*13}" cy="{y}" rx="9" ry="17" transform="rotate({d*30} {100+d*13} {y})" fill="{Y}"/>' for y in range(62,150,22) for d in(-1,1))
    return f'<path d="M100 185V40" {S}/>{g}<ellipse cx="100" cy="42" rx="9" ry="17" fill="{Y}"/>'
I={
'sakina':f'<path d="M128 30a48 48 0 1 0 32 82a40 40 0 1 1 -32 -82z" fill="{Y}"/><g fill="none" {S}><path d="M25 150q15-10 30 0t30 0t30 0t30 0t30 0"/><path d="M55 175q15-10 30 0t30 0t30 0"/></g>',
'tumanina':f'<path d="M100 170C40 130 20 95 45 65C65 42 92 52 100 72C108 52 135 42 155 65C180 95 160 130 100 170Z" fill="{M}" {S}/><path d="M62 108q12-10 25 0t25 0t25 0" fill="none" {S}/>',
'baraka':wheat(),
'yaqin':f'<path d="M15 172L78 62L110 115L132 86L185 172Z" fill="{M}" {S}/><path d="M78 62L62 90L78 84L90 96Z" fill="#fff" {S}/><path d="M15 172h170" {S}/>',
'tawakkul':f'<path d="M50 110L18 90L27 117L18 142L52 124Z" fill="{M}" {S}/><ellipse cx="96" cy="117" rx="52" ry="27" fill="{M}" {S}/><circle cx="146" cy="98" r="19" fill="{M}" {S}/><path d="M163 93L184 100L163 106Z" fill="{Y}" {S}/><circle cx="149" cy="94" r="4" fill="{G}"/><path d="M78 110Q92 40 142 44Q124 90 112 118Z" fill="#fff" {S}/>',
'sabr':f'<g fill="none" {S}><path d="M55 30h90M55 170h90"/><path d="M68 30C68 80 94 90 94 100C94 110 68 120 68 170M132 30C132 80 106 90 106 100C106 110 132 120 132 170"/></g><path d="M80 58L120 58L100 90Z" fill="{Y}"/><path d="M76 165Q100 128 124 165Z" fill="{Y}"/>',
'ikhlas':f'<path d="M60 65L140 65L172 100L100 178L28 100Z" fill="{M}" {S}/><path d="M28 100h144M60 65L80 100L100 178L120 100L140 65M80 100L100 65L120 100" fill="none" {S}/>',
'rahma':f'<path d="M52 112a28 28 0 0 1 12 -54a40 40 0 0 1 74 6a27 27 0 0 1 8 48Z" fill="{M}" {S}/><g fill="{Y}" {S}><path d="M68 134q-9 13 0 20q9-7 0-20z"/><path d="M100 146q-9 13 0 20q9-7 0-20z"/><path d="M132 134q-9 13 0 20q9-7 0-20z"/></g>',
'rida':f'<circle cx="100" cy="100" r="38" fill="{Y}" {S}/>'+''.join(f'<path d="M100 42V22" {S} transform="rotate({a} 100 100)"/>' for a in range(0,360,45))+f'<path d="M84 108q16 14 32 0" fill="none" {S}/><circle cx="87" cy="92" r="4" fill="{G}"/><circle cx="113" cy="92" r="4" fill="{G}"/>',
'amal':f'<path d="M52 140a48 48 0 0 1 96 0Z" fill="{Y}" {S}/>'+''.join(f'<path d="M100 80V60" {S} transform="rotate({a} 100 140)"/>' for a in(-60,-30,0,30,60))+f'<path d="M18 140h164M50 162h100M75 182h50" {S}/>',
'nur':f'<circle cx="100" cy="24" r="9" fill="none" {S}/><path d="M72 56L100 36L128 56Z" fill="{G}" {S}/><path d="M68 56h64l-9 92h-46z" fill="{M}" {S}/><path d="M100 78q-18 28 0 46q18-18 0-46z" fill="{Y}"/><path d="M74 148h52v14h-52z" fill="{G}" {S}/><path d="M60 175h80" {S}/>',
'hikma':f'<path d="M100 72C75 57 45 57 20 64V162C45 155 75 155 100 170Z" fill="{M}" {S}/><path d="M100 72C125 57 155 57 180 64V162C155 155 125 155 100 170Z" fill="{M}" {S}/><g {S}><path d="M40 95h40M40 115h40M120 95h40M120 115h40"/></g><path d="M100 18l7 15 16 3-12 11 3 16-14-8-14 8 3-16-12-11 16-3z" fill="{Y}" {S}/>',
'mawadda':f'<path d="M80 160C35 128 20 98 40 74C56 56 76 64 80 80C84 64 104 56 120 74C140 98 125 128 80 160Z" fill="{M}" {S}/><path d="M128 138C95 115 85 93 99 76C111 63 125 68 128 80C131 68 145 63 157 76C171 93 161 115 128 138Z" fill="{Y}" {S}/>',
'hanan':f'<path d="M100 120C62 96 52 74 66 58C78 45 94 51 100 63C106 51 122 45 134 58C148 74 138 96 100 120Z" fill="{Y}" {S}/><path d="M25 110Q30 160 100 165Q170 160 175 110" fill="{M}" {S}/><path d="M25 110q18 10 30 0M145 110q18 10 30 0" fill="none" {S}/>',
'shukr':f'<g transform="translate(-8 0)"><path d="M100 172V92Q100 58 80 58Q62 58 62 82V140Q62 166 100 172Z" fill="{M}" {S}/><path d="M62 112Q44 100 40 118Q44 138 62 142" fill="{M}" {S}/><path d="M74 80v40M86 76v44" {S}/></g><g transform="translate(208 0) scale(-1 1)"><path d="M100 172V92Q100 58 80 58Q62 58 62 82V140Q62 166 100 172Z" fill="{M}" {S}/><path d="M62 112Q44 100 40 118Q44 138 62 142" fill="{M}" {S}/><path d="M74 80v40M86 76v44" {S}/></g><g {S} opacity=".6"><path d="M100 18v18M68 26l8 14M132 26l-8 14"/></g>',
'ihsan':f'<g {S}><rect x="50" y="50" width="100" height="100" fill="{Y}"/><rect x="50" y="50" width="100" height="100" fill="{Y}" transform="rotate(45 100 100)"/></g><circle cx="100" cy="100" r="26" fill="#fff" {S}/><circle cx="100" cy="100" r="8" fill="{G}"/>',
'afw':f'<path d="M30 170Q100 130 170 40" fill="none" {S}/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="9" transform="rotate({r} {x} {y})" fill="{M}" {S}/>' for x,y,r in((62,140,-60),(88,148,20),(100,112,-60),(124,116,15),(132,78,-65),(155,74,10)))+f'<circle cx="75" cy="165" r="8" fill="{G}"/><circle cx="115" cy="140" r="8" fill="{G}"/>',
'huda':f'<circle cx="100" cy="100" r="72" fill="#fff" {S}/><path d="M100 38L116 100L100 162L84 100Z" fill="{M}" {S}/><path d="M100 38L116 100H84Z" fill="{Y}" {S}/><circle cx="100" cy="100" r="7" fill="{G}"/><g {S}><path d="M100 18v10M100 172v10M18 100h10M172 100h10"/></g>',
'uns':f'<path d="M35 100L100 42L165 100" fill="none" {S}/><path d="M50 90V172H150V90" fill="#fff" {S}/><path d="M100 150C72 132 64 116 75 104C84 95 96 99 100 108C104 99 116 95 125 104C136 116 128 132 100 150Z" fill="{Y}" {S}/><path d="M25 172h150" {S}/>',
'fitra':f'<path d="M35 172h130" {S}/><path d="M60 172Q100 150 140 172" fill="{B}" {S}/><path d="M100 160V95" {S}/><path d="M100 125Q58 120 52 82Q96 80 100 125Z" fill="{M}" {S}/><path d="M100 108Q142 102 150 62Q104 62 100 108Z" fill="{M}" {S}/>',
'basira':f'<path d="M15 100Q100 25 185 100Q100 175 15 100Z" fill="#fff" {S}/><circle cx="100" cy="100" r="32" fill="{M}" {S}/><circle cx="100" cy="100" r="13" fill="{G}"/><circle cx="110" cy="90" r="5" fill="#fff"/>',
'haya':f'<path d="M100 185V110" {S}/><path d="M100 160Q65 150 60 120Q92 125 100 160Z" fill="{M}" {S}/><path d="M100 112Q66 102 70 58Q86 72 100 48Q114 72 130 58Q134 102 100 112Z" fill="{P}" {S}/>',
}
W=[('سَكِينَة','Сакина','Умиротворение','sakina'),('طُمَأْنِينَة','Тума’нина','Душевное спокойствие','tumanina'),('بَرَكَة','Барака','Благодать','baraka'),('يَقِين','Якин','Твёрдая убеждённость','yaqin'),('تَوَكُّل','Таваккуль','Упование на Аллаха','tawakkul'),('صَبْر','Сабр','Терпение','sabr'),('إِخْلَاص','Ихляс','Искренность','ikhlas'),('رَحْمَة','Рахма','Милость','rahma'),('رِضَا','Рида','Довольство','rida'),('أَمَل','Амаль','Надежда','amal'),('نُور','Нур','Свет','nur'),('حِكْمَة','Хикма','Мудрость','hikma'),('مَوَدَّة','Мавадда','Любовь и привязанность','mawadda'),('حَنَان','Ханан','Нежность и забота','hanan'),('شُكْر','Шукр','Благодарность','shukr'),('إِحْسَان','Ихсан','Благодеяние, стремление к совершенству','ihsan'),('عَفْو','‘Афв','Прощение','afw'),('هُدًى','Худа','Верное руководство','huda'),('أُنْس','Унс','Душевная близость','uns'),('فِطْرَة','Фитра','Естественная, первозданная природа человека','fitra'),('بَصِيرَة','Басыра','Проницательность, внутреннее видение','basira'),('حَيَاء','Хая’','Скромность и стыдливость','haya')]
CSS=f'''*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#333;display:flex;flex-wrap:wrap;gap:30px;padding:30px}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;padding:150px 60px 150px;color:#16302C}}
.s::before{{content:"";position:absolute;inset:0;opacity:.05;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><g fill='none' stroke='%23175852' stroke-width='2'><rect x='60' y='60' width='60' height='60'/><rect x='60' y='60' width='60' height='60' transform='rotate(45 90 90)'/></g></svg>");background-size:180px}}
.s>*{{position:relative}}
.h{{position:absolute!important;top:56px;left:64px;font:500 30px Montserrat;color:#6f8a85}}
.n{{position:absolute!important;top:56px;right:64px;font:500 32px Oswald;letter-spacing:.08em;color:#6f8a85}}
.sw{{position:absolute!important;bottom:56px;right:64px;font:500 30px Montserrat;color:#6f8a85}}
.ar{{font:700 180px/1.75 Amiri;direction:rtl;color:#2F5D56;margin-top:-40px}}
.tr{{font:500 54px Montserrat;color:#2F5D56;margin-top:-30px}}
.ic{{width:460px;height:460px;border-radius:50%;background:{B};display:flex;align-items:center;justify-content:center;flex:none}}
.ic svg{{width:380px;height:380px}}
.ru{{font:600 58px/1.25 Montserrat;text-align:center;max-width:900px}}
.ru.long{{font-size:46px}}
.d{{background:#175852;color:#fff}}
.d::before{{opacity:.08;filter:invert(1)}}
.d .h,.d .n,.d .sw{{color:{M}}}
.big{{font:700 150px/1.05 Oswald;text-transform:uppercase;text-align:center}}
.pl{{background:{M};color:#0B302C;padding:4px 34px 12px;display:inline-block}}
.it{{font:800 italic 56px/1.2 Montserrat;text-align:center;color:{M}}}
.pill{{border:3px solid {M};border-radius:60px;padding:14px 40px;font:700 34px Montserrat;color:{M}}}
.sm{{font:500 40px/1.4 Montserrat;text-align:center;color:#CFF1EA}}

.list{{width:100%;background:rgba(255,255,255,.07);border:2px solid rgba(165,224,213,.35);border-radius:30px;padding:10px 34px}}
.lr{{display:flex;align-items:center;gap:26px;padding:4px 0;border-bottom:1px solid rgba(165,224,213,.2)}}
.lr:last-child{{border-bottom:none}}
.la{{font:700 50px/1.45 Amiri;direction:rtl;color:#fff;min-width:190px;text-align:right}}
.lt{{font:500 31px/1.2 Montserrat;color:#E6FAF5}}
.lt b{{color:#A5E0D5}}
.gift{{gap:24px 20px}}
.gift span{{font:700 80px/1.5 Amiri;padding:0 30px;border-radius:26px}}
.cta{{background:#fff;color:#175852;border-radius:30px;padding:26px 44px;font:700 40px Montserrat}}
.chips{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;max-width:900px}}
.chips span{{font:700 54px Amiri;color:#fff;background:rgba(255,255,255,.1);border:2px solid rgba(165,224,213,.4);border-radius:20px;padding:0 22px}}
'''
def page(part,words,start,cta=False):
    n=len(words)+1; out=[]
    for i,(a,t,r,k) in enumerate(words):
        cls='ru long' if len(r)>24 else 'ru'
        out.append(f'''<section class="s" id="p{i+1}"><div class="h">@global_arabic</div><div class="n">{i+1:02d} / {n:02d}</div>
<div class="ar">{a}</div><div class="tr">({t})</div>
<div class="ic"><svg viewBox="0 0 200 200">{DEFS}{CI[k]}</svg></div>
<div class="{cls}">{r}</div><div class="sw">Листайте 👉</div></section>''')
    chips=''.join(f'<span>{a}</span>' for a,*_ in words)
    if cta: out.append(f'''<section class="s d" id="p{n}" style="gap:46px;padding:150px 70px 110px"><div class="h">@global_arabic</div><div class="n">{n:02d} / {n:02d}</div>
<div class="pill">РАЗГОВОРНЫЙ АРАБСКИЙ</div>
<div class="big" style="font-size:96px;line-height:1.15">ХОЧЕШЬ ИЗУЧАТЬ<br><span class="pl">АРАБСКИЙ</span><br>В ЖИВОЙ ПРАКТИКЕ?</div>
<div class="sm">Учим слова и сразу говорим их вслух —<br>через разговорную практику</div>
<div class="cta" style="font-size:44px;text-align:center">Напиши <span style="background:#A5E0D5;color:#0B302C;padding:2px 16px;border-radius:12px">АРАБСКИЙ</span><br>в комментариях 👇</div>
<div class="it" style="font-size:40px">и мы расскажем о курсе 🤍</div></section>''')
    else: out.append(f'''<section class="s d" id="p{n}" style="gap:44px;padding:150px 60px 110px"><div class="h">@global_arabic</div><div class="n">{n:02d} / {n:02d}</div>
<div class="big" style="font-size:80px;line-height:1.15">КАКОЕ СЛОВО<br><span class="pl">ТЫ БЫ ПОДАРИЛ(А)</span><br>БЛИЗКОМУ ЧЕЛОВЕКУ?</div>
<div class="chips gift">{chips}</div>
<div class="it" style="font-size:44px">Напиши в комментариях 🤍</div></section>''')
    return f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Слова для души — часть {part}</title>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Montserrat:ital,wght@0,500;0,600;0,700;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(out)}</body></html>'''
import os
from cute_icons import I as CI, DEFS
d=os.path.dirname(os.path.abspath(__file__))
open(f'{d}/slova-dlya-dushi-1.html','w').write(page(1,W[:11],0))
open(f'{d}/slova-dlya-dushi-2.html','w').write(page(2,W[11:],11,cta=True))
