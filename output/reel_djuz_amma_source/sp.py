import json,pathlib
D=pathlib.Path(__file__).parent
caps=json.load(open(D/"caps.json")); bbs=json.load(open(D/"capbb.json"))
bbs[14]=[166,1324,938,1474]
json.dump(bbs,open(D/"capbb.json","w"))
CSS="""@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@600;700;800&display=swap');
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{font-family:Montserrat;display:inline-block}
o{color:#E8742F}
.cap{font-weight:800;font-size:46px;line-height:1.2;color:#3C5A53;text-align:center;text-wrap:balance}
.tl{font-weight:800;font-size:58px;line-height:1.15;color:#3C5A53;text-align:center;text-wrap:balance}
.tb{font-family:Oswald;font-weight:700;font-size:170px;line-height:1;color:#E8742F;letter-spacing:6px}
.chip{display:inline-flex;align-items:center;gap:16px;padding:20px 34px;border-radius:999px;font-weight:800;font-size:40px;color:#fff;background:#4F6F67;box-shadow:0 10px 26px rgba(0,0,0,.22);white-space:nowrap}
.chip.or{background:#E8742F}.chip.cr{background:#F7F3EC;color:#3C5A53}
.chip small{font-weight:700;font-size:30px;opacity:.85}
.badge{width:230px;height:230px;border-radius:50%;background:#E8742F;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 14px 30px rgba(0,0,0,.25);border:8px solid #F7F3EC}
.badge b{font-family:Oswald;font-size:110px;line-height:.9}.badge span{font-weight:800;font-size:32px}
.row{display:flex;align-items:center;gap:18px;background:#F7F3EC;border-radius:28px;padding:18px 30px 18px 18px;font-weight:800;font-size:38px;color:#3C5A53;box-shadow:0 10px 24px rgba(0,0,0,.2);white-space:nowrap}
.ck{width:58px;height:58px;border-radius:50%;background:#E8742F;display:flex;align-items:center;justify-content:center}
.icon{width:190px;height:190px;border-radius:44px;background:#F7F3EC;display:flex;align-items:center;justify-content:center;box-shadow:0 12px 28px rgba(0,0,0,.25);border:6px solid #E8742F}
.arr{width:170px;height:170px;border-radius:50%;background:#E8742F;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(0,0,0,.2)}
.cta{font-weight:800;font-size:52px;line-height:1.2;color:#3C5A53;text-align:center;text-wrap:balance;width:700px}
"""
CK='<div class=ck><svg width="34" height="34" viewBox="0 0 34 34"><path d="M7 18 L14 25 L28 9" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
QR='<svg width="120" height="120" viewBox="0 0 120 120" fill="#4F6F67"><rect x="6" y="6" width="40" height="40" rx="6"/><rect x="74" y="6" width="40" height="40" rx="6"/><rect x="6" y="74" width="40" height="40" rx="6"/><rect x="16" y="16" width="20" height="20" fill="#F7F3EC"/><rect x="84" y="16" width="20" height="20" fill="#F7F3EC"/><rect x="16" y="84" width="20" height="20" fill="#F7F3EC"/><rect x="58" y="58" width="14" height="14"/><rect x="80" y="62" width="14" height="14"/><rect x="100" y="80" width="14" height="14"/><rect x="66" y="88" width="14" height="14"/><rect x="88" y="100" width="14" height="14"/><rect x="56" y="104" width="10" height="10"/></svg>'
HP='<svg width="44" height="44" viewBox="0 0 44 44"><path d="M8 26 v-4 a14 14 0 0 1 28 0 v4" stroke="#fff" stroke-width="5" fill="none"/><rect x="5" y="24" width="9" height="14" rx="4" fill="#fff"/><rect x="30" y="24" width="9" height="14" rx="4" fill="#fff"/></svg>'
items={}
for k,((a,b,t),bb) in enumerate(zip(caps,bbs)):
    w=max(560,min(880,bb[2]-bb[0]+20))
    items[f"cap{k}"]=f'<div class=cap style="width:{w}px">{t}</div>'
items["ta"]='<div class=tl style="width:820px">Хотите улучшить чтение</div>'
items["tb"]='<div class=tb>КОРАНА</div>'
items["tc"]='<div class=tl style="width:900px">и легче запоминать суры?</div>'
items["ha"]='<div class=tl style="white-space:nowrap;color:#fff;font-size:62px;text-shadow:0 4px 18px rgba(0,0,0,.35)">Хотите улучшить чтение</div>'
items["hb"]='<div class=tb style="font-size:200px;text-shadow:0 8px 30px rgba(0,0,0,.30)">КОРАНА</div>'
items["hc"]='<div class=tl style="white-space:nowrap;color:#fff;font-size:62px;text-shadow:0 4px 18px rgba(0,0,0,.35)">и легче запоминать суры?</div>'
items["b4"]='<div class=badge><b>4</b><span>книги</span></div>'
items["c1"]='<div class="chip">1 учебник</div>'
items["c3"]='<div class="chip or">+ 3 рабочие тетради</div>'
items["cjuz"]='<div class="chip or">30-й джуз</div>'
items["csur"]='<div class="chip">Ан-Наба → Ан-Нас <small>· 37 сур</small></div>'
for n,(w,cl) in {"mad":("мад",""),"gun":("гунна","or"),"kal":("калькаля",""),"ihf":("ихфа","or"),"idg":("идгам","")}.items():
    items["r_"+n]=f'<div class="chip {cl}">{w}</div>'
items["qr"]=f'<div class=icon>{QR}</div>'
items["aud"]=f'<div class="chip">{HP}правильное чтение</div>'
items["sh"]='<div class="chip cr">шейх Айман Сувейд</div>'
items["k1"]=f'<div class=row>{CK}прописывать суры</div>'
items["k2"]=f'<div class=row>{CK}тренировать письмо</div>'
items["k3"]=f'<div class=row>{CK}запоминать аяты</div>'
items["one"]='<div class=badge><b>1</b><span>комплект</span></div>'
items["arr"]='<div class=arr><svg width="90" height="100" viewBox="0 0 90 100"><path d="M45 8 V84 M12 52 L45 87 L78 52" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
items["cta"]='<div class=cta>Подробнее о пособии читайте <o>в описании</o> под видео</div>'
for n,h in items.items(): (D/f"s_{n}.html").write_text(f"<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><div id=e style='display:inline-block;padding:30px'>{h}</div></body></html>",encoding="utf-8")
json.dump(list(items),open(D/"sitems.json","w"))
