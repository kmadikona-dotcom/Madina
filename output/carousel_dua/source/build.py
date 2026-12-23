import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
CSS=CSS.replace("@import url('https://fonts.googleapis.com/css2?family=Oswald","@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Oswald")
CSS+="""
.ar{font-family:Amiri,serif;font-weight:700;direction:rtl;line-height:1.75;color:#4F6F67}
.green .ar{color:#fff}
.tr{font-weight:700;font-size:31px;line-height:1.4;color:#E8742F;margin-top:18px}
.green .tr{color:#F28A4A}
.mn{font-weight:600;font-size:34px;line-height:1.45;margin-top:22px}
.src{font-weight:800;font-size:22px;letter-spacing:4px;text-transform:uppercase;color:#8CA19C;margin-top:26px}
.green .src{color:#D3DBD9}
.src small{display:block;letter-spacing:1px;text-transform:none;font-weight:600;font-size:22px;margin-top:6px}
.box{width:920px;background:#fff;border-radius:36px;padding:46px 50px;box-shadow:0 14px 34px rgba(31,43,40,.08)}
.green .box{background:#5c7a73;box-shadow:none}
.saw{font-family:Amiri;font-size:1.3em;line-height:0}
"""
N=12
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N:02d}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
DUA=[
("Дуа о прощении","اللَّهُمَّ إِنَّكَ عَفُوٌّ تُحِبُّ الْعَفْوَ<br>فَاعْفُ عَنِّي",62,"Аллахумма иннака ‘афуввун тухиббуль-‘афва фа‘фу ‘анни","«О Аллах! Поистине, Ты — Прощающий, Ты любишь прощать, так прости же меня»","Ат-Тирмизи, 3513; Ибн Маджа, 3850",""),
("Дуа о стойкости в религии","يَا مُقَلِّبَ الْقُلُوبِ<br>ثَبِّتْ قَلْبِي عَلَى دِينِكَ",66,"Йа Мукаллибаль-кулюб, саббит кальби ‘аля дийник","«О Переворачивающий сердца! Укрепи моё сердце в Твоей религии»","Ат-Тирмизи, 2140",""),
("Дуа о благе обоих миров","رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي<br>الْآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ",54,"Раббана атина фид-дунья хасанатан ва филь-ахирати хасанатан ва кына ‘азабан-нар","«Господь наш! Одари нас добром в этом мире и добром в Последней жизни и защити нас от мучений в Огне»","Коран, 2:201","Перевод смыслов: Э. Кулиев"),
("Дуа о помощи в поклонении","اللَّهُمَّ أَعِنِّي عَلَى ذِكْرِكَ<br>وَشُكْرِكَ وَحُسْنِ عِبَادَتِكَ",58,"Аллахумма а‘инни ‘аля зикрика ва шукрика ва хусни ‘ибадатик","«О Аллах! Помоги мне поминать Тебя, благодарить Тебя и наилучшим образом поклоняться Тебе»","Абу Дауд, 1522",""),
("Дуа о ниспослании блага","رَبِّ إِنِّي لِمَا أَنْزَلْتَ إِلَيَّ<br>مِنْ خَيْرٍ فَقِيرٌ",64,"Рабби инни лима анзальта иляййа мин хайрин факыр","«Господи! Воистину, я нуждаюсь в любом благе, которое Ты ниспошлешь мне»","Коран, 28:24","Дуа пророка Мусы (мир ему) · перевод: Э. Кулиев"),
("Дуа о богобоязненности и достатке","اللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَى<br>وَالتُّقَى وَالْعَفَافَ وَالْغِنَى",60,"Аллахумма инни ас’алюкаль-худа ват-тука валь-‘афафа валь-гына","«О Аллах! Я прошу у Тебя верного руководства, богобоязненности, целомудрия и достатка»","Муслим, 2721",""),
("Дуа об избавлении от трудностей","لَا إِلَٰهَ إِلَّا أَنْتَ سُبْحَانَكَ<br>إِنِّي كُنْتُ مِنَ الظَّالِمِينَ",60,"Ля иляха илля Анта, субханака инни кунту миназ-залимин","«Нет божества, кроме Тебя! Пречист Ты! Воистину, я был одним из беззаконников!»","Коран, 21:87","Дуа пророка Юнуса (мир ему) · перевод: Э. Кулиев"),
("Дуа о приумножении знаний","رَبِّ زِدْنِي عِلْمًا",96,"Рабби зидни ‘ильма","«Господи! Приумножь мои знания»","Коран, 20:114","Перевод смыслов: Э. Кулиев"),
("Дуа о благе в семье и потомстве","رَبَّنَا هَبْ لَنَا مِنْ أَزْوَاجِنَا وَذُرِّيَّاتِنَا<br>قُرَّةَ أَعْيُنٍ وَاجْعَلْنَا لِلْمُتَّقِينَ إِمَامًا",50,"Раббана хаб лана мин азваджина ва зуррийатина куррата а‘йунин вадж‘альна лиль-муттакына имама","«Господь наш! Даруй нам отраду глаз в наших супругах и потомках и сделай нас образцом для богобоязненных»","Коран, 25:74","Перевод смыслов: Э. Кулиев"),
("Дуа о милости, здоровье и уделе","اللَّهُمَّ اغْفِرْ لِي وَارْحَمْنِي<br>وَاهْدِنِي وَعَافِنِي وَارْزُقْنِي",58,"Аллахуммагфир ли, вархамни, вахдини, ва‘афини, варзукни","«О Аллах! Прости меня, помилуй меня, наставь меня на прямой путь, даруй мне благополучие и пропитание»","Муслим, 2697",""),
]
S=[page(1,"green","""
 <div class=kick>Подготовка к Рамадану</div>
 <div class=h style="font-size:104px"><span class=o>10 коротких дуа,</span> которые стоит выучить до Рамадана</div>
 <div class=rule></div>
 <div class=t style="font-size:36px;color:#E4E9E8">Сохраните пост и начните подготовку уже сегодня</div>
 <div class=pill style="color:#F28A4A;border-color:#F28A4A">ЛИСТАЙТЕ →</div>
""",moon=True)]
for k,(t,ar,fs,tr,mn,src,note) in enumerate(DUA,1):
    th="cream" if k%2 else "green"
    S.append(page(k+1,th,f"""
 <div class=kick>Дуа {k:02d} / 10</div>
 <div class=h style="font-size:64px;margin-bottom:34px">{t}</div>
 <div class=box>
  <div class=ar style="font-size:{int(fs*1.25)}px">{ar}</div>
  <div class=tr>{tr}</div>
  <div class=mn>{mn}</div>
  <div class=src>— {src}{f'<small>{note}</small>' if note else ''}</div>
 </div>
""",moon=(th=="green")))
S.append(page(12,"cream","""
 <div class=kick>До Рамадана — меньше двух месяцев</div>
 <div class=h style="font-size:86px">Хотите встретить Рамадан <span class=o>с Кораном?</span></div>
 <div class=rule></div>
 <div class=t style="font-size:38px">Не ждите — начните уже сейчас. Сделайте свой <b>первый шаг</b> к Корану сегодня, чтобы в Рамадан читать Книгу Аллаха</div>
 <div class=t style="font-size:34px;margin-top:40px">Хотите научиться читать Коран с нуля?<br>Напишите в комментариях слово</div>
 <div class=cta>АЛИФБА</div>
"""))
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
