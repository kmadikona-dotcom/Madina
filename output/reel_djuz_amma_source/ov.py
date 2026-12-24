import json,pathlib
D=pathlib.Path(__file__).parent
CAPS=[
(3.3,5.6,"Тогда обратите внимание на пособие <o>«Джуз Амма»</o>"),
(5.7,7.9,"Это целый учебный комплект <o>из 4 книг</o>"),
(8.0,10.3,"<o>1 учебник</o> и <o>3 рабочие тетради</o>"),
(10.4,13.7,"В комплекте представлены все суры <o>30-й части Корана</o>"),
(13.8,15.7,"от <o>«Ан-Наба»</o> до <o>«Ан-Нас»</o>"),
(15.7,17.1,"Особенность учебника в&nbsp;том,"),
(17.2,19.7,"что над текстом сур обозначены <o>правила таджвида</o>"),
(19.8,20.9,"как: <o>мад, гунна,</o>"),
(21.0,23.2,"<o>калькаля, ихфа, идгам</o> и другие правила"),
(23.6,25.5,"Также к сурам добавлены <o>QR-коды</o>"),
(25.7,27.6,"по которым можно прослушать <o>правильное чтение</o>"),
(27.7,29.2,"шейха <o>Аймана Сувейда</o>"),
(29.3,32.6,"А <o>3 рабочие тетради</o> помогут закрепить результат — вы будете"),
(32.7,34.3,"самостоятельно <o>прописывать суры,</o>"),
(34.4,37.5,"тренировать арабское письмо и <o>лучше запоминать аяты</o>"),
(37.6,40.2,"Всё необходимое для практики собрано <o>в&nbsp;1&nbsp;комплекте</o>"),
]
json.dump(CAPS,open(D/"caps.json","w"),ensure_ascii=False)
CSS="""@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@600;700;800&display=swap');
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}
body{font-family:Montserrat}
o{color:#E8742F}
.cap{width:960px;height:244px;background:#F7F3EC;border-radius:38px;display:flex;align-items:center;justify-content:center;
box-shadow:inset 0 -7px 0 #E8742F;padding:0 80px 8px}
.cap p{text-wrap:balance;font-weight:800;font-size:50px;line-height:1.22;color:#4F6F67;text-align:center;max-width:800px}
.tcard{width:980px;height:580px;background:#F7F3EC;border-radius:44px;box-shadow:inset 0 -8px 0 #E8742F}
.tl{font-weight:800;font-size:62px;color:#4F6F67;text-align:center;width:980px;line-height:1.1}
.tb{font-family:Oswald;font-weight:700;font-size:210px;color:#E8742F;text-align:center;width:980px;line-height:1;letter-spacing:4px}
.ccard{width:800px;height:560px;background:#F7F3EC;border-radius:48px;box-shadow:inset 0 -8px 0 #E8742F}
.arr{width:200px;height:200px;border-radius:50%;background:#E8742F;display:flex;align-items:center;justify-content:center}
.ctext{text-wrap:balance;width:800px;text-align:center;font-weight:800;font-size:54px;line-height:1.22;color:#4F6F67}
.kick{font-weight:800;font-size:26px;letter-spacing:8px;color:#E8742F;text-align:center;width:800px}
"""
def page(body): return f"<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
items={}
for k,(a,b,t) in enumerate(CAPS): items[f"cap{k}"]=f'<div class=cap id=e><p>{t}</p></div>'
items["tcard"]='<div class=tcard id=e></div>'
items["t1"]='<div class=tl id=e>Хотите улучшить чтение</div>'
items["t2"]='<div class=tb id=e>КОРАНА</div>'
items["t3"]='<div class=tl id=e>и легче запоминать суры?</div>'
items["ccard"]='<div class=ccard id=e></div>'
items["carr"]='<div class=arr id=e><svg width="110" height="120" viewBox="0 0 110 120"><path d="M55 10 V100 M15 62 L55 104 L95 62" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
items["ctext"]='<div class=ctext id=e>Подробнее о пособии читайте <o>в описании</o> под видео</div>'
for n,h in items.items(): (D/f"h_{n}.html").write_text(page(h),encoding="utf-8")
json.dump(list(items),open(D/"items.json","w"))
