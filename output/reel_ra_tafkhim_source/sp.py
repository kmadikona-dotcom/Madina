import pathlib,json
D=pathlib.Path(__file__).parent
FONT="@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@600;700;800&family=Amiri:wght@700&display=block');*{margin:0;padding:0;box-sizing:border-box}"
CW,CH=280,220
ITEMS=[("رَ",710,555,"t"),("رِ",400,555,"s"),("رُ",90,555,"t"),
       ("أَرْ",710,800,"t"),("إِرْ",400,800,"s"),("أُرْ",90,800,"t"),
       ("رُرْ",555,1045,"t"),("رِرْ",245,1045,"s")]
cells="".join(f'<div class=c style="left:{x}px;top:{y}px"><span>{a}</span></div>' for a,x,y,k in ITEMS)
bg=f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{width:1080px;height:1920px;background:#F7F3EC;font-family:Montserrat;position:relative;overflow:hidden}}
.badge{{position:absolute;top:196px;left:50%;transform:translateX(-50%);background:#4F6F67;color:#fff;font-weight:700;font-size:28px;padding:9px 24px;border-radius:10px}}
.h{{position:absolute;top:262px;left:0;right:0;text-align:center;font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:84px;line-height:1.08;color:#1F2B28}}
.o{{color:#E8742F}}.g{{color:#4F6F67}}
.lg{{position:absolute;top:470px;left:0;right:0;display:flex;justify-content:center;gap:22px}}
.lg span{{display:flex;align-items:center;gap:12px;font-weight:800;font-size:26px;letter-spacing:3px;color:#1F2B28}}
.lg i{{width:26px;height:26px;border-radius:8px}}
.cta{{position:absolute;top:1452px;left:72px;width:856px;display:flex;align-items:center;justify-content:center;gap:24px;text-align:left;font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:58px;line-height:1.05;color:#1F2B28}}.cta small{{font-size:38px;color:#1F2B28}}
.c{{position:absolute;width:{CW}px;height:{CH}px;background:#fff;border-radius:30px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(31,43,40,.05)}}
.c span{{font-family:Amiri;font-weight:700;font-size:120px;color:#D3CDC1;direction:rtl;line-height:1;margin-top:6px}}
</style></head><body><div class=badge>@global_tajweed ✓</div>
<div class=h>Буква Ра:<br><span class=o>твёрдо</span> или <span class=g>мягко</span>?</div>
<div class=lg><span><i style="background:#E8742F"></i>ТВЁРДО</span><span><i style="background:#4F6F67"></i>МЯГКО</span></div>
{cells}<div class=cta><svg width="96" height="96" viewBox="0 0 64 64"><rect x="8" y="26" width="48" height="32" rx="5" fill="#4F6F67"/><rect x="5" y="18" width="54" height="12" rx="4" fill="#E8742F"/><rect x="29" y="18" width="6" height="40" fill="#F7F3EC"/><path d="M32 18c-4-10-16-12-16-4 0 4 8 4 16 4zm0 0c4-10 16-12 16-4 0 4-8 4-16 4z" fill="none" stroke="#E8742F" stroke-width="4"/></svg><div><small>Досмотрите до конца —</small><br><span class=o>вас ждёт подарок</span></div></div></body></html>"""
(D/"bg.html").write_text(bg)
for k,(a,x,y,kind) in enumerate(ITEMS):
    col,fill,lab=("#E8742F","#FDEBDD","ТВЁРДО") if kind=="t" else ("#4F6F67","#E4EDE9","МЯГКО")
    (D/f"act{k}.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:30px;width:{CW}px;height:{CH}px;background:{fill};border:5px solid {col};border-radius:30px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 18px 36px rgba(31,43,40,.18);position:relative}}
#c span{{font-family:Amiri;font-weight:700;font-size:128px;color:#1F2B28;direction:rtl;line-height:1;margin-top:-8px}}
#c em{{position:absolute;bottom:-20px;font-style:normal;background:{col};color:#fff;font-family:Montserrat;font-weight:800;font-size:22px;letter-spacing:3px;padding:7px 18px;border-radius:20px}}
</style></head><body><div id=c><span>{a}</span><em>{lab}</em></div></body></html>""")
CAPS=["","<b class=o>Ра</b> · <b class=g>Ри</b> · <b class=o>Ру</b>","<b class=o>Ар</b>","<b class=g>Ир</b>","<b class=o>Ур</b>","<b class=o>Рур</b>","<b class=g>Рир</b>","<b class=o>Ра</b>","<b class=g>Ри</b>","<b class=o>Ру</b>"]
for k,c in enumerate(CAPS):
    (D/f"cap{k}.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:24px;min-width:300px;display:inline-block;background:#fff;border-radius:30px;padding:18px 60px;text-align:center;font-family:Oswald;font-weight:700;font-size:96px;line-height:1.15;letter-spacing:2px;color:#1F2B28;box-shadow:0 12px 30px rgba(31,43,40,.08)}}
.o{{color:#E8742F}}.g{{color:#4F6F67}}b{{font-weight:800}}</style></head><body><div id=c>{c}</div></body></html>""")
json.dump({"items":[[x,y] for a,x,y,k in ITEMS],"CW":CW,"CH":CH,"NC":len(CAPS)},open(D/"geo.json","w"))
