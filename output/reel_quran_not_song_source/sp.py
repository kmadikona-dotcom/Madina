import pathlib,json
D=pathlib.Path(__file__).parent
FONT="@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@600;700;800&display=block');*{margin:0;padding:0;box-sizing:border-box}"
VX,VY,VW,VH=90,470,900,800
bg=f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{width:1080px;height:1920px;background:#F7F3EC;font-family:Montserrat;position:relative;overflow:hidden}}
.brand{{position:absolute;top:200px;left:0;right:0;text-align:center;font-weight:800;font-size:26px;letter-spacing:11px;color:#4F6F67}}
.pill{{position:absolute;top:256px;left:50%;transform:translateX(-50%);background:#4F6F67;color:#fff;font-weight:800;font-size:26px;letter-spacing:4px;padding:10px 28px;border-radius:30px;white-space:nowrap}}
.h{{position:absolute;top:322px;left:0;right:0;text-align:center;font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:96px;line-height:1.1;color:#1F2B28}}
.h span{{color:#E8742F}}
.v{{position:absolute;left:{VX-8}px;top:{VY-8}px;width:{VW+16}px;height:{VH+16}px;border-radius:44px;background:#fff;box-shadow:0 22px 44px rgba(31,43,40,.16)}}
</style></head><body><div class=brand>GLOBAL TAJWEED</div><div class=pill>ШЕЙХ АЙМАН СУВЕЙД</div>
<div class=h>Коран — <span>не песня</span></div><div class=v></div></body></html>"""
(D/"bg.html").write_text(bg)
CAPS=["Мне бы хотелось,<br>чтобы тот, кто читает Коран,",
"читал его <b>с печалью</b>",
"Под печалью я имею в виду<br><b>смирение и покорность</b>",
"Ведь в Коране есть<br>и <b>обещание награды</b>",
"и <b>предостережение</b><br>от наказания",
"Поэтому такое чтение<br><b>подобает Корану</b>",
"В преданиях говорится,<br>что Коран был ниспослан<br><b>с печалью</b>",
"То есть читать его следует<br><b>с чувством печали</b>",
"Его читают <b>не ради<br>услаждения слуха</b>",
"Коран не читают<br><b>на мотив песни</b>",
"и не стремятся вызвать<br><b>восхищение у слушателей</b>",
"Пусть многие и будут<br>недовольны моими словами",
"и даже станут<br>оскорблять меня —",
"<b>я обязан это сказать</b>",
"А они вольны поступать,<br>как хотят",
"<b>Аллах спросит</b><br>и с меня, и с них",
"Аллах ниспослал Коран<br>не для того, чтобы<br>он <b>стал песней</b>",
"Аллах ниспослал Коран<br>не для того, чтобы",
"при чтении переходили<br><b>от одного макама</b>",
"к другому,<br>затем к третьему",
"А кто-то из слушателей<br><b>даже встаёт!</b>",
"Клянусь Аллахом, он встал<br><b>не из-за слов Аллаха</b>",
"Его восхитило<br><b>мастерство чтеца</b>",
"то, как он перешёл<br>с одного макама на другой",
"Словно <b>слушаешь песню</b>",
"Разве для этого Аллах<br><b>ниспослал Коран?!</b>",
"Задайте себе<br>всего один вопрос:",
"Разве для этого Аллах<br><b>ниспослал Коран?</b>"]
for k,c in enumerate(CAPS):
    (D/f"cap{k}.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:20px;width:780px;text-align:center;font-family:Montserrat;font-weight:700;font-size:44px;line-height:1.25;color:#1F2B28}}#c b{{color:#E8742F;font-weight:800}}</style></head><body><div id=c>{c}</div></body></html>""")
json.dump({"VX":VX,"VY":VY,"VW":VW,"VH":VH,"N":len(CAPS)},open(D/"geo.json","w"))
