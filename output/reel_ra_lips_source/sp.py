import pathlib,json
D=pathlib.Path(__file__).parent
FONT="@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@600;700;800&family=Amiri:wght@700&display=block');*{margin:0;padding:0;box-sizing:border-box}"
VX,VY,VW,VH=90,515,900,594
bg=f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{width:1080px;height:1920px;background:#F7F3EC;font-family:Montserrat;position:relative;overflow:hidden}}
.moon{{position:absolute;width:520px;height:520px;border-radius:50%;background:#EFE8DC;top:1260px;left:-300px}}
.moon:after{{content:"";position:absolute;width:520px;height:520px;border-radius:50%;background:#F7F3EC;top:-40px;left:120px}}
.brand{{position:absolute;top:200px;left:0;right:0;text-align:center;font-weight:800;font-size:26px;letter-spacing:11px;color:#4F6F67}}
.pill{{position:absolute;top:258px;left:50%;transform:translateX(-50%);background:#4F6F67;color:#fff;font-weight:800;font-size:26px;letter-spacing:5px;padding:10px 28px;border-radius:30px;white-space:nowrap}}
.h{{position:absolute;top:326px;left:0;right:0;text-align:center;font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:76px;line-height:1.12;color:#1F2B28}}
.h span{{color:#E8742F}}
.v{{position:absolute;left:{VX-8}px;top:{VY-8}px;width:{VW+16}px;height:{VH+16}px;border-radius:44px;background:#fff;box-shadow:0 22px 44px rgba(31,43,40,.16)}}
</style></head><body><div class=brand>GLOBAL TAJWEED</div><div class=pill>ТАДЖВИД · МАХРАДЖ</div>
<div class=h>В букве Ра <span>губы<br>не участвуют</span></div><div class=v></div></body></html>"""
(D/"bg.html").write_text(bg)
CAPS=["Произнося букву Ра,<br><b>не используйте губы</b>","Посмотрите на ошибку:","В букве Ра <b>губы не участвуют</b>","Ра — буква,<br><b>которая исходит от языка</b>","Смотрите, брат мой:","Губы здесь <b>никак не участвуют</b>","<b>Не произносите так:</b>","<b>Не делайте так!</b>"]
for k,c in enumerate(CAPS):
    (D/f"cap{k}.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:20px;width:900px;font-family:Montserrat;text-align:center;font-weight:700;font-size:44px;line-height:1.22;color:#1F2B28}}#c b{{color:#E8742F;font-weight:800}}</style></head><body><div id=c>{c}</div></body></html>""")
for name,col,mark,txt in [("bad","#E8742F","✕","Губы вытягиваются вперёд — ошибка"),("good","#3E7A6B","✓","Губы неподвижны — правильно")]:
    (D/f"card_{name}.html").write_text(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}
body{{background:transparent}}#c{{margin:30px;width:740px;text-align:center;font-family:Montserrat}}
.k{{background:#fff;border-radius:34px;padding:8px 20px 18px;box-shadow:0 16px 34px rgba(31,43,40,.12);border:3px solid {col}}}
.a{{font-family:Amiri;font-weight:700;font-size:98px;line-height:1.45;direction:rtl;color:#1F2B28}}
.a i{{font-style:normal;color:{col}}}
.l{{display:inline-flex;align-items:center;gap:14px;margin-top:22px;background:{col};color:#fff;font-weight:800;font-size:30px;padding:12px 26px;border-radius:30px}}
</style></head><body><div id=c><div class=k><div class=a>ٱل<i>رَّ</i>حْمَٰنِ ٱل<i>رَّ</i>حِيمِ</div></div><div class=l><span>{mark}</span>{txt}</div></div></body></html>""")
json.dump({"VX":VX,"VY":VY,"VW":VW,"VH":VH},open(D/"geo.json","w"))
