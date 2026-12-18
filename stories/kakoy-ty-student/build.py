import re
src=open('/home/user/Madina/stories/blitz-frazy/build.py').read()
css=re.search(r"css=f'''(.*?)'''",src,re.S).group(1).replace('{{','{').replace('}}','}')
css=css.replace('{pattern}',re.search(r'pattern="""(.*?)"""',src,re.S).group(1))
css+='''.q{font:700 92px/1.7 Amiri;direction:rtl;text-align:center}
.qru{font:700 64px/1.15 Oswald;text-transform:uppercase;text-align:center}.qru span{background:#fff;color:#0B302C;padding:2px 26px 8px;display:inline-block}
.row{padding:12px 30px}.row .e{font-size:60px;flex:none}.row{justify-content:flex-start;gap:26px;padding:18px 34px}.row .r{flex:1;text-align:left;font:700 46px/1.25 Montserrat;color:#fff}.row .a{font-size:58px}
.gap{flex:none;width:900px}
.num{flex:none;width:84px;height:84px;border-radius:50%;background:#A5E0D5;color:#0B302C;font:700 56px/84px Oswald;text-align:center}'''
def row(k,e,a,r): return f'<div class="row"><div class="num">{k}</div><div class="e">{e}</div><div class="r">{r}</div></div>'
Q=[('أَيُّ طَالِبٍ أَنْتَ؟','Какой ты студент?',[('⏰','أَصِلُ قَبْلَ الْمُعَلِّمِ','Прихожу раньше учителя'),('🏃‍♀️','أَتَأَخَّرُ دَائِمًا','Всегда опаздываю')]),
   ('مَتَى تُحِبُّ أَنْ تَدْرُسَ؟','Когда ты любишь заниматься?',[('🌅','أُحِبُّ الدُّرُوسَ الصَّبَاحِيَّةَ','Люблю утренние уроки'),('🌙','أُحِبُّ الدُّرُوسَ الْمَسَائِيَّةَ','Люблю вечерние уроки')]),
   ('مَتَى تُنْجِزُ الْوَاجِبَ؟','Когда ты делаешь домашку?',[('✅','فَوْرًا','Сразу'),('⏳','فِي آخِرِ لَحْظَةٍ','В последний момент')]),
   ('مَاذَا تَفْعَلُ إِذَا لَمْ تَفْهَمْ؟','Что делаешь, если не понял(а)?',[('🙋','أَسْأَلُ الْمُعَلِّمَ','Спрашиваю учителя'),('📱','أَبْحَثُ فِي الْإِنْتَرْنِتْ','Ищу в интернете')]),
   ('هَلْ تَتَكَلَّمُ كَثِيرًا فِي الدَّرْسِ؟','Ты много говоришь на уроке?',[('😄','نَعَمْ، كَثِيرًا','Да, много'),('🙈','أَخْجَلُ قَلِيلًا','Немного стесняюсь')]),
   ('كَيْفَ تُحِبُّ أَنْ تَدْرُسَ؟','Как ты любишь учиться?',[('💻','عَنْ بُعْدٍ','Онлайн'),('🏫','حُضُورِيًّا','Офлайн')])]
n=len(Q)+2;S=[]
S.append(('d','''<div class="pill">БЛИЦ ⚡ 6 ВОПРОСОВ</div>
<div class="q" style="font-size:110px">لِنَعْرِفْ:<br>أَيُّ طَالِبٍ أَنْتَ؟</div>
<div class="big" style="font-size:96px">ДАВАЙ УЗНАЕМ:<br><span class="pl">КАКОЙ ТЫ</span><br>СТУДЕНТ? 🤔</div>
<div class="it">Жми 👉</div>'''))
for i,(q,ru,opts) in enumerate(Q):
    fs=' style="font-size:80px"' if len(q)>28 else ''
    S.append(('',f'''<div class="pill">ВОПРОС {i+1} ИЗ {len(Q)}</div>
<div class="q"{fs}>{q}</div><div class="qru"><span>{ru}</span></div>
<div class="rows">{''.join(row(j+1,*o) for j,o in enumerate(opts))}</div><div class="gap" style="height:330px"></div>'''))
S.append(('d','''<div class="pill">У НАС ОТЛИЧНАЯ НОВОСТЬ 🎉</div>
<div class="big" style="font-size:92px">В ЯНВАРЕ<br><span class="pl">СТАРТУЕТ</span><br>НОВЫЙ ПОТОК 🗓️</div>
<div class="sm" style="font-size:44px">арабского языка</div>
<div class="sm">Хотели бы вы практиковать арабский<br><b>в живой разговорной практике?</b></div>
<div class="it">Открыта предзапись —<br>жми 👇</div><div class="gap" style="height:190px"></div>'''))
out=''.join(f'<section class="s {c}" id="p{i+1}"><div class="n">{i+1:02d} / {n:02d}</div>{h}</section>' for i,(c,h) in enumerate(S))
FONTS='<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;1,600;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">'
open('kakoy-ty-student.html','w').write(f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Какой ты студент?</title>{FONTS}<style>{css}</style></head><body>{out}</body></html>')
print(n)
