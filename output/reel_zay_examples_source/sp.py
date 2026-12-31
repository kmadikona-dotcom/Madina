import pathlib,json
D=pathlib.Path('/tmp/claude-0/s/345568740893/scratchpad/mk2')
FONT="@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@600;700;800&family=Amiri:wght@700&family=Lora:ital,wght@1,600&display=block');*{margin:0;padding:0;box-sizing:border-box}"
CW,CH=200,190
ITEMS=[('زَ', 767, 610, 'n'), ('زِ', 549, 610, 'n'), ('زُ', 331, 610, 'n'), ('أَزْ', 113, 610, 'n'), ('إِزْ', 767, 820, 'n'), ('أُزْ', 549, 820, 'n'), ('زَرْ', 331, 820, 't'), ('إِزْ', 113, 820, 'n'), ('زُرْ', 767, 1030, 't'), ('رَزْ', 549, 1030, 't'), ('رِزْ', 331, 1030, 's'), ('رُزْ', 113, 1030, 't')]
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
.c{{position:absolute;width:{CW}px;height:{CH}px;background:#fff;border:2px solid #E9E3D8;border-radius:30px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(31,43,40,.05)}}
.c span{{font-family:Amiri;font-weight:700;font-size:96px;color:#AFC0BA;direction:rtl;line-height:1;margin-top:6px}}
.hd{{position:absolute;top:290px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:30px}}
.lt{{width:170px;height:170px;border-radius:50%;background:#E8742F;color:#fff;font-family:Amiri;font-weight:700;font-size:120px;line-height:1;display:flex;align-items:center;justify-content:center;padding-bottom:14px;box-shadow:0 14px 30px rgba(232,116,47,.3)}}
.tx{{text-align:left}}.hh{{font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:96px;line-height:1;color:#1F2B28}}
.sub{{font-family:Lora;font-style:italic;font-weight:600;font-size:50px;color:#4F6F67;margin-top:10px}}
</style></head><body><div class=badge>@global_tajweed ✓</div>
<div class=hd><div class=lt>ز</div><div class=tx><div class=hh>Буква <span class=o>Зай</span></div><div class=sub>читаем примеры</div></div></div>
{cells}</body></html>"""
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

for k,(a,x,y,kind) in enumerate(ITEMS):
    (D/f"done{k}.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:30px;width:{CW}px;height:{CH}px;background:#EEF3F1;border:2px solid #C9D6D1;border-radius:30px;display:flex;align-items:center;justify-content:center;position:relative}}
#c span{{font-family:Amiri;font-weight:700;font-size:96px;color:#4F6F67;direction:rtl;line-height:1;margin-top:6px}}
#c i{{position:absolute;top:12px;right:14px;width:34px;height:34px;border-radius:50%;background:#4F6F67;display:flex;align-items:center;justify-content:center}}
</style></head><body><div id=c><span>{a}</span><i><svg width="20" height="20" viewBox="0 0 20 20"><path d="M4 10l4 4 8-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></i></div></body></html>""")
(D/"ctap.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:30px;display:inline-flex;align-items:center;gap:26px;background:#4F6F67;border-radius:60px;padding:20px 46px 20px 20px;box-shadow:0 16px 34px rgba(31,43,40,.2)}}
#c i{{width:88px;height:88px;border-radius:50%;background:#E8742F;display:block}}
#c b{{font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:48px;color:#fff;letter-spacing:1px;white-space:nowrap}}#c b span{{color:#F8B183}}
</style></head><body><div id=c><i></i><b>Проверьте <span>своё чтение</span></b></div></body></html>""")
