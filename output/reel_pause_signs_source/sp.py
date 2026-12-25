from caps import CAP
import pathlib
F="@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;800&family=Oswald:wght@600;700&display=swap');"
bg=f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{F}
body{{margin:0;width:1080px;height:1920px;background:#4F6F67;position:relative;overflow:hidden;font-family:Montserrat}}
.moon{{position:absolute;width:520px;height:520px;border-radius:50%;background:#65817A;top:1180px;left:-300px}}
.moon:after{{content:"";position:absolute;width:520px;height:520px;border-radius:50%;background:#4F6F67;top:-40px;left:-120px}}
.top{{position:absolute;top:192px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:24px}}
.top i{{width:150px;height:2px;background:#8CA19C}}
.badge{{background:#3C5A53;color:#fff;font-weight:700;font-size:28px;padding:10px 24px;border-radius:12px}}
.frame{{position:absolute;left:153px;top:496px;width:774px;height:1072px;border-radius:42px;background:#F7F3EC;box-shadow:0 30px 60px rgba(0,0,0,.28)}}
.brand{{position:absolute;bottom:250px;left:0;right:0;text-align:center;color:#C9D3D0;font-weight:800;letter-spacing:10px;font-size:24px}}
</style></head><body><div class=moon></div><div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div><div class=frame></div><div class=brand>GLOBAL TAJWEED</div></body></html>"""
pathlib.Path("bg.html").write_text(bg)
for k,(a,b) in enumerate(CAP):
    one = not a
    h=f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{F}
body{{margin:0;background:transparent;font-family:Montserrat}}
#c{{display:inline-block;margin:30px;background:#F7F3EC;border-radius:34px;padding:{'34px 54px' if one else '22px 54px 26px'};text-align:center;box-shadow:0 14px 30px rgba(0,0,0,.22);border-bottom:8px solid #E8742F;min-width:520px}}
.a{{font-weight:800;font-size:54px;line-height:1.15;color:#1F2B28}}
.b{{font-weight:800;font-size:{'64px' if one else '60px'};line-height:1.15;color:#E8742F}}
</style></head><body><div id=c>{'' if one else f'<div class=a>{a}</div>'}<div class=b>{b}</div></div></body></html>"""
    pathlib.Path(f"cap{k}.html").write_text(h)
