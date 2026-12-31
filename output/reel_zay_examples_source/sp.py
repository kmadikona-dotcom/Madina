import pathlib,json
D=pathlib.Path('/tmp/claude-0/s/345568740893/scratchpad/mk2')
FONT="@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@600;700;800&family=Amiri:wght@700&display=block');*{margin:0;padding:0;box-sizing:border-box}"
CW,CH=200,190
ITEMS=[('زَ', 727, 590, 'n'), ('زِ', 509, 590, 'n'), ('زُ', 291, 590, 'n'), ('أَزْ', 73, 590, 'n'), ('إِزْ', 727, 800, 'n'), ('أُزْ', 509, 800, 'n'), ('زَرْ', 291, 800, 't'), ('إِزْ', 73, 800, 'n'), ('زُرْ', 727, 1010, 't'), ('رَزْ', 509, 1010, 't'), ('رِزْ', 291, 1010, 's'), ('رُزْ', 73, 1010, 't')]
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
.cta{{position:absolute;top:1488px;left:72px;width:856px;text-align:center;font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:64px;color:#1F2B28;letter-spacing:1px}}
.c{{position:absolute;width:{CW}px;height:{CH}px;background:#fff;border-radius:30px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(31,43,40,.05)}}
.c span{{font-family:Amiri;font-weight:700;font-size:96px;color:#D3CDC1;direction:rtl;line-height:1;margin-top:6px}}
</style></head><body><div class=badge>@global_tajweed ✓</div>
<div class=h>Буква <span class=o>Зай</span><br><span style="font-size:58px">читаем примеры</span></div>
{cells}<div class=cta>Проверьте <span class=o>своё чтение</span></div></body></html>"""
(D/"bg.html").write_text(bg)
for k,(a,x,y,kind) in enumerate(ITEMS):
    col,fill,lab={"t":("#E8742F","#FDEBDD","РА ТВЁРДО"),"s":("#4F6F67","#E4EDE9","РА МЯГКО"),"n":("#E8742F","#FDEBDD","")}[kind]
    (D/f"act{k}.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:30px;width:{CW}px;height:{CH}px;background:{fill};border:5px solid {col};border-radius:30px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 18px 36px rgba(31,43,40,.18);position:relative}}
#c span{{font-family:Amiri;font-weight:700;font-size:104px;color:#1F2B28;direction:rtl;line-height:1;margin-top:-8px}}
#c em{{position:absolute;bottom:-20px;font-style:normal;background:{col};color:#fff;font-family:Montserrat;font-weight:800;font-size:19px;letter-spacing:2px;padding:6px 14px;white-space:nowrap;border-radius:20px}}
</style></head><body><div id=c><span>{a}</span>{'<em>'+lab+'</em>' if lab else ''}</div></body></html>""")
CAPS=["","<b class=o>За</b>","<b class=o>Зи</b>","<b class=o>Зу</b>","<b class=o>Аз</b>","<b class=o>Из</b>","<b class=o>Уз</b>","<b class=o>Зар</b>","<b class=o>Зур</b>","<b class=o>Раз</b>","<b class=g>Риз</b>","<b class=o>Руз</b>"]
for k,c in enumerate(CAPS):
    (D/f"cap{k}.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:24px;min-width:300px;display:inline-block;background:#fff;border-radius:30px;padding:18px 60px;text-align:center;font-family:Oswald;font-weight:700;font-size:96px;line-height:1.15;letter-spacing:2px;color:#1F2B28;box-shadow:0 12px 30px rgba(31,43,40,.08)}}
.o{{color:#E8742F}}.g{{color:#4F6F67}}b{{font-weight:800}}</style></head><body><div id=c>{c}</div></body></html>""")
json.dump({"items":[[x,y] for a,x,y,k in ITEMS],"CW":CW,"CH":CH,"NC":len(CAPS)},open(D/"geo.json","w"))
