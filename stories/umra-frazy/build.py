import re
src=open('/home/user/Madina/stories/blitz-frazy/build.py').read()
css=re.search(r"css=f'''(.*?)'''",src,re.S).group(1).replace('{{','{').replace('}}','}')
css=css.replace('{pattern}',re.search(r'pattern="""(.*?)"""',src,re.S).group(1))
css+='''.ic{width:300px;height:300px}.emo{font-size:160px;line-height:1}
.ph{font-size:104px;line-height:1.75;margin:-10px 0 -20px}
.ru{font-size:70px}
.note{font:600 34px Montserrat;color:#CFF1EA}.note .a{font:700 44px Amiri}
.lst{width:960px;background:rgba(255,255,255,.07);border:2px solid rgba(165,224,213,.35);border-radius:30px;padding:8px 30px}
.li{display:flex;align-items:center;justify-content:space-between;gap:20px;border-bottom:1px solid rgba(165,224,213,.2);padding:2px 0}.li:last-child{border:none}
.li .r{font:600 30px/1.2 Montserrat;color:#E6FAF5}.li .r i{color:#A5E0D5;font-style:normal;font-weight:800;margin-right:8px}
.li .a{font:700 46px/1.8 Amiri;direction:rtl;white-space:nowrap}'''
P=[('أَيْنَ الْكَعْبَةُ؟','а́йна ль-Ка́‘ба?','Где находится Кааба?','🕋',''),
('أَيْنَ الْمَخْرَجُ؟','а́йна ль-ма́храдж?','Где находится выход?','🚪',''),
('أَيْنَ مَاءُ زَمْزَمَ؟','а́йна ма́’у За́мзам?','Где находится вода Замзам?','💧',''),
('هَلْ يُمْكِنُكَ مُسَاعَدَتِي؟','халь юмкину́ка мусаа́дати?','Не могли бы вы мне помочь?','🙏',''),
('أَيْنَ الْمَسْجِدُ؟','а́йна ль-ма́сджид?','Где находится мечеть?','🕌',''),
('أَيْنَ مَكَانُ الْوُضُوءِ؟','а́йна мака́ну ль-вуду́’?','Где находится место для омовения?','💦',''),
('أَنَا تَائِهَةٌ','а́на та́’иха','Я заблудилась','🧭','Мужчина скажет: <span class="a">أَنَا تَائِهٌ</span> [а́на та́’их]'),
('أَبْحَثُ عَنْ مَجْمُوعَتِي','абха́су ‘ан маджму́‘ати','Я ищу свою группу','👥',''),
('بِكَمْ هَذَا؟','би-кя́м ха́за?','Сколько это стоит?','💰',''),
('لَا أَفْهَمُ','ля а́фхаму','Я не понимаю','🤷‍♀️','')]
n=len(P)+5;S=[]
S.append(('d','''<div class="ic"><span class="emo">🕋</span></div>
<div class="big" style="font-size:92px">10 ПОЛЕЗНЫХ<br><span class="pl">ФРАЗ НА АРАБСКОМ</span><br>ДЛЯ УМРЫ</div>
<div class="sm">Пригодятся в Мекке и Медине 🤍</div><div class="it">Листай 👉</div>'''))
for i,(a,t,r,e,note) in enumerate(P):
    nt=f'<div class="note">{note}</div>' if note else ''
    rcls=' style="font-size:60px"' if len(r)>26 else ''
    S.append(('',f'''<div class="pill">ФРАЗА {i+1} ИЗ {len(P)}</div>
<div class="ic"><span class="emo">{e}</span></div>
<div class="ph">{a}</div><div class="tr">[{t}]</div>
<div class="ru"{rcls}><span>{r}</span></div>{nt}'''))
lst=''.join(f'<div class="li"><div class="r"><i>{i+1}</i>{r}</div><div class="a">{a}</div></div>' for i,(a,t,r,e,_) in enumerate(P))
S.append(('d',f'''<div class="big" style="font-size:72px">ШПАРГАЛКА <span class="pl">ДЛЯ УМРЫ</span> 🕋</div>
<div class="lst">{lst}</div>
<div class="it" style="font-size:40px">🤍 Сделай скрин, чтобы повторить<br>перед поездкой на умру!</div>'''))
S.append(('','''<div class="pill">БОНУС 🤍 ГЛАВНАЯ ФРАЗА УМРЫ</div>
<div class="ph" style="font-size:96px">لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ</div>
<div class="tr">[ляббайка Аллахумма ляббайк]</div>
<div class="ru" style="font-size:60px"><span>Вот я перед Тобой, о Аллах,</span><br><span>вот я перед Тобой</span></div>
<div class="sm">Тальбия — её произносят<br>в ихраме во время умры</div>'''))
S.append(('d','''<div class="big" style="font-size:100px">А ТЫ<br><span class="pl">СОБИРАЕШЬСЯ</span><br>НА УМРУ? 🕋</div><div class="gap" style="width:900px;height:300px"></div>'''))
S.append(('','''<div class="sm" style="font-size:46px">Хочешь не просто читать фразы,<br>а <b>свободно говорить</b><br>в Мекке и Медине? 🕋</div>
<div class="pill">У НАС ОТЛИЧНАЯ НОВОСТЬ 🎉</div>
<div class="big" style="font-size:88px">В ЯНВАРЕ<br><span class="pl">СТАРТУЕТ</span><br>НОВЫЙ ПОТОК 🗓️</div>
<div class="sm">Учим арабский через<br><b>живую разговорную практику</b></div>
<div class="it">Открыта предзапись — жми 👇</div><div class="gap" style="width:900px;height:170px"></div>'''))
out=out=''.join(f'<section class="s {c}" id="p{i+1}"><div class="n">{i+1:02d} / {n:02d}</div>{h}</section>' for i,(c,h) in enumerate(S))
FONTS='<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Montserrat:ital,wght@0,500;0,600;0,700;0,800;1,600;1,800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">'
open('umra-frazy.html','w').write(f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Фразы для умры</title>{FONTS}<style>{css}</style></head><body>{out}</body></html>')
print(n)
