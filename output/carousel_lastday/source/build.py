import pathlib,sys
D=pathlib.Path(__file__).parent
sys.path.insert(0,str(D/"../kz")); from parts import MOT
base=(D/"../carousel/build.py").read_text()
css=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
css+="""
.wrap{top:160px;bottom:150px;justify-content:flex-start}
.tag{display:inline-flex;align-items:center;gap:12px;background:#E8742F;color:#fff;font-weight:800;font-size:24px;letter-spacing:4px;text-transform:uppercase;border-radius:40px;padding:10px 26px}
.meta{font-weight:600;font-size:32px;max-width:880px;margin-left:auto;margin-right:auto;line-height:1.38;margin-top:16px;opacity:.88}
.pic{flex:1;display:flex;align-items:center;justify-content:center;min-height:0;margin:24px 0}
.pic img{display:block;max-height:100%;max-width:760px;filter:drop-shadow(0 18px 26px rgba(0,0,0,.25))}
.price{display:flex;justify-content:center;align-items:center;gap:28px}
.old{font-family:Oswald;font-weight:600;font-size:50px;color:var(--brand);text-decoration:line-through;text-decoration-color:#E8742F;text-decoration-thickness:4px}
.new{font-family:Oswald;font-weight:700;font-size:72px;background:#E8742F;color:#fff;border-radius:24px;padding:4px 36px}
.grid{display:flex;flex-direction:column;gap:30px;align-items:center;margin-top:auto;margin-bottom:auto}
.grid div{display:flex;gap:40px;align-items:flex-end;justify-content:center}
.grid img{display:block;filter:drop-shadow(0 16px 22px rgba(31,43,40,.25))}
.chips{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;margin-top:36px}
.chips span{background:#fff;color:#1F2B28;border:2.5px solid #4F6F67;border-radius:40px;padding:12px 26px;font-weight:700;font-size:28px}
.orn{display:flex;justify-content:center;gap:14px;margin:6px 0 14px}
"""
N=7
orn=f'<div class=orn>'+''.join(f'<svg viewBox="0 0 120 120" width=46 height=46 style="transform:rotate(180deg)">{MOT.replace("#FEC50C","#E8742F")}</svg>' for _ in range(3))+'</div>'
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>0{i} / 0{N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""

import sys as _s; _s.path.insert(0,str(D/"../kz")); import parts as _p
EAGLE='<svg viewBox="768 440 624 330" width=630 height=333><path d="M1056.467 711.467c-3.6.2-7.1.666-10.534 1.766-4.7.634-9.2 2.267-13.866 3.034l-1.867.3-3.133.3c.2.866.333 1.733.333 2.6 0 .9-.1 1.766-.333 2.5-.2.7-.834 1.566-1.334 2.1-.666.733-1.366 1.366-2.2 1.766-.8.4-1.7.567-2.6.634-.9.033-1.833 0-2.7-.334-.9-.3-1.733-.866-2.5-1.533a21.57 21.57 0 0 1-2.8.5c-.933.1-1.8.1-2.633 0-.933-.267-1.9-.567-2.8-.933a16.14 16.14 0 0 1-2.6-1.367c-3.4 2-7.2 3.9-9.267 7.4-1.166 1.6-1.4 3.433-1.666 5.333-.167 2.334.433 4.8 1.433 6.967.367.633.667-2.3 1.8-2.7 1.9-1.567 4.267-2.7 6.667-3.333 2.033-1.034 1.766.066.933 1.666-.2.834-1.333 4 .2 2.4 6.767-3 14.267-3.6 21.567-4.166 10.6-1.1 21.233-1.334 31.866-1.467l30 .633c4.767.134 9.567 1.2 14.267.4 1.133-.3 2.9-.366 3.567-1.033-2.134-1.233-4.634-1.267-7-1.567H1080.2c-5.3-.533-10.833-.6-15.833-2.6-1.334-.533-2.567-1.8-3.834-.433-1.9.667-3.933 1.133-5.933 1.267-3.5.266-7-.467-10.233-1.767 2.333-3.233 5.133-6.067 7.7-9.067-2.067-.333-4.067-.766-6.134-1.266 3.634-2.5 7-5.334 10.534-8z" fill="#FEC50C"/><path d="M1212.2 746.01c-7.245 4.35-12.775-3.362-18.831-5.675-4.325 2.349-4.729 10.208-8.77 13.93-4.835 5.502-10.76-1.537-10.319-6.965-5.782 4.874-8.706 15.922-18.057 14.446-4.43-3.615-7.721-11.201-11.106-2.564-2.76 4.222-10.11 10.23-13.916 3.854-1.178-5.63-4-12.25-7.063-3.308-2.102 6.325-8.85 10.978-15.379 8.209-3.574-2.922 2.865-13.727-1.684-12.958-6.8 4.495-10.753 15.658-20.242 14.764-3.685-4.136 2.236-11.144-1.806-15.735-4.77 6.123-10.063 15.089-18.315 15.735-3.988-3.232.157-12.501-2.39-13.873-8.467 5.078-17.401 14.128-28.05 11.294 4.15-15.873 21.49-21.442 36.073-22.68 25.089-3.084 51.484 2.586 75.624-6.47 3.9-2.373 13.35-5.739 9.985-11.243-2.98-4.347 7.753-2.647 8.785-7.724-.639-6.43 4.927-5.545 10.364-6.108 24.376-1.052 48.455 4.082 72.758 4.954 1.836 11.842-11.3 20.157-21.876 16.5-5.052.819-12.627-11.615-11.142-2.57-1.018 4.748-.305 11.018-4.643 14.189m-207.4-24.248c5.643 5.165 9.6-.973 14.875-3.216 17.692-6.085 33.128-16.719 48.346-27.344 9.22-7.63 17.214-17.525 29.597-20 24.155-7.303 49.832-6.417 74.08-13.157 18.465-25.28 49.826-34.299 76.097-48.83 5.899-1.833 8.178-6.688 10.062-12.048 10.028-15.83 23.689-29.857 39.845-39.439 7.644-4.177 16.764-6.582 25.418-4.672-.62 10.307-6.533 19.442-13.672 26.57 5.842-.128 10.863-3.819 16.767-3.611 2.023 10.578-9.4 16.114-15.478 22.7 3.385.787 16.353 1.768 9.286 5.159-9.005 6.25-19.289 10.541-27.602 17.799 7.67 1.378 8.544 3.008.745 5.782-4.222 2.862-12.341 3.862-13.126 9.437 5.794 3.561-2.669 7.097-5.933 8.255-6.242 1.454-12.798 4.165-4.507 8.907-3.136 4.738-9.865 5.749-15.356 5.28 1.666 5.37 4.078 11.379-2.892 13.748-15.624 11.81-33.96 20.402-53.6 22.367 24.535 1.886 49.806-2.668 70.772-16.011 2.768-3.273 17.282-6.79 9.164-9.542-3.822-1.59-12.016-3.357-12.57-6.271 11.355-7.006 25.664-4.514 37.88-8.676.316-3.955-9.292-2.855-12.874-3.755-8.543-.7-8.042-2.88.195-3.688 10.422-2.76 22.226-3.303 30.993-10.098-7.138-3.307-16.116-.396-23.732-3.096 12.911-5.65 28.142-6.217 39.726-14.704 5.277-5.87-6.76-4.036-10.267-3.893-7.15 1.245-10.456-2.178-2.332-5.149 13.87-10.227 31.433-16.87 41.176-31.697 2.308-3.319 5.433-13.319-1.928-9.722-9.68 3.219-18.198 14.101-29.228 10.735 21.733-16.844 42.413-36.02 57.267-59.33.768-6.723-9.785-7.45-12.532-2.172-13.963 13.454-26.6 29.335-44.477 37.77 17.121-16.525 31.276-36.092 43.626-56.372 2.648-6.032 9.764-13.286 5.902-19.983-6.225-5.153-14.013-.436-17.248 5.73-10.854 14.17-19.096 30.709-33.054 42.25 12.22-23.321 24.871-48.147 25.18-75.046-.038-5.538-1.15-13.694-8.67-12.66-5.962 1.069-4.546 9.992-7.004 14.505-5.411 18.377-7.951 38.279-19.05 54.37 2.497-14.933 6.866-30.5 3.512-45.58-1.567-6.739-12.45-3.84-11.048 2.83-13.002 65.86-57.194 123.46-114.99 156.78-26.464 14.973-56.023 24.626-86.096 29.002-8.09 1.771-16.84.732-24.572 3.49-18.736 14.367-30.08 38.407-53.802 45.935-10.632 5.284-24.496 6.356-32.098 16.233-.658 1.263-.8 2.727-.774 4.128" fill="#FEC50C"/><path d="M1075.8 654.95c-3.5 6.354-5.56 13.658-10.06 19.347-13.541-12.321-33.171-11.914-50.347-12.734-14.177-.757-29.594-2.065-40.563-12.176-11.539-9.452-20.958-21.724-33.852-29.393-11.769-3.2-23.633-7.204-33.095-15.271-20.22-16.482-31.8-40.937-51.558-57.933-3.767-3.708-8.209-6.581-12.429-9.727-4.01.977-2.195 9.631-7.102 5.22-2.67-1.9-9.348-2.085-9.95.569 6.041 7.96 12.088 17.049 12.925 27.23-4.12.422-11.445-.87-13.487.664 5.471 8.2 12.484 15.473 20.452 21.263-3.822.614-11.353.28-12.818 1.82 7.909 6.446 16.39 13.034 26.747 14.69 2.12 2.794-3.1 8.19 1.29 10.576 2.545 1.04 10.944 2.78 5.159 5.675-3.97 2.675-2.497 8.91 2.58 8.77 3.21 1.64 10.417 2.041 10.981 4.88-2.845 2.895-11.698 6.328-4.163 9.04 7.039 3.904 15.067 6.439 23.105 6.717-4.034 3.394-9.004 5.32-13.156 8.513 18.55 10.877 39.113 18.03 59.433 24.919 8.09 2.703 16.274 5.223 24.66 6.81-24.368-1.407-47.921-8.621-70.115-18.495-11.503-5.045-23.084-9.92-34.873-14.265 5.169-2.69 11.148-3.347 16.509-5.675-11.128-2.23-23.285-2.96-33.067-9.077 1.5-2.676 7.183-2.802 10.326-4.164 5.911-1.416 9.578-3.134 1.243-3.648-8.405-2.281-18.045-1.257-25.452-6.328.477-3.04 8.229-1.98 11.386-3.293 3.976-.683 8.396-1.255 11.573-3.93-12.994-5.387-29.99-1.57-40.168-13.045-2.347-4.372 7.289-.85 10.033-1.579 6.973 0 14.467 2.216 21.107-.595-18.934-8.313-39.215-16.095-53.655-31.471-1.603-2.472-6.407-9.225-2.531-10.06 11.239 1.487 19.374 13.753 31.396 11.844 1.597-2.153-6.984-5.681-9.126-8.758-17.528-15.041-34.54-31.364-46.825-51.066-.845-6.58 9.497-7.565 12.22-2.484 13.405 12.911 25.514 27.977 42.21 36.791 5.924 2.873-3.402-3.4-4.644-5.675-15.427-17.914-30.113-36.834-40.895-57.932-1.93-3.802-5.128-10.686.646-12.71 5.773-2.892 11.501 1.048 14.428 6.007 11.342 14.305 19.688 31.307 33.817 43.225-12.037-23.359-24.889-47.948-25.2-74.828.283-5.21.618-13.092 7.684-12.878 5.933-.9 4.996 6.696 6.94 10.318 5.846 19.747 8.395 41.121 20.122 58.556-2.59-14.649-6.403-29.735-3.87-44.627.584-4.89 6.089-6.37 9.682-3.414 2.905 7.11 3.51 15.89 6.157 23.491 15.06 51.52 48.875 96.832 92.941 127.24 36.292 24.891 79.362 39.75 123.32 42.341 3.97.346 7.956.466 11.932.71" fill="#FEC50C"/></svg>'
def KZ():
    dots="".join(f"<b class={'on' if k==1 else ''}></b>" for k in range(1,N+1))
    pat=_p.PAT.replace('width=120 height=120','width=100 height=100').replace('<path','<path transform="scale(.8333)"')
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}
body.kz{{background:radial-gradient(circle at 50% 28%,#22C3DC 0,#00AFCA 45%,#0095B0 100%);color:#fff}}
.kz .band{{position:absolute;top:0;bottom:0;width:100px}}.kz .band.l{{left:22px}}.kz .band.r{{right:22px;transform:scaleX(-1)}}
.kz .top i{{background:rgba(255,255,255,.55)}}.kz .badge{{background:#4F6F67}}
.kz .num{{color:rgba(255,255,255,.85)}}
.kz .dots b{{background:rgba(255,255,255,.4)}}.kz .dots b.on{{background:#fff}}.kz .brand{{color:rgba(255,255,255,.85)}}
.sun{{position:absolute;left:390px;top:150px;width:300px;height:300px}}.sun svg{{width:300px;height:300px;display:block}}
.eagle{{position:absolute;left:343px;top:298px}}
.kzw{{position:absolute;left:150px;right:150px;top:515px;text-align:center}}
.kzw .d{{font-family:Oswald;font-weight:700;font-size:44px;letter-spacing:9px;color:#FEC50C}}
.kzw .h{{font-size:86px;line-height:1.03;margin-top:10px;text-shadow:0 6px 24px rgba(0,60,80,.25)}}
.kzw .k{{font-weight:800;font-size:32px;margin-top:20px}}
.kzw .w{{font-weight:600;font-size:28px;line-height:1.45;margin-top:20px;color:#EFFBFD}}
.kzw .s{{display:inline-block;margin-top:24px;background:#FEC50C;color:#1F2B28;font-weight:800;font-size:23px;letter-spacing:1px;border-radius:40px;padding:12px 26px}}
</style></head><body class=kz>
<svg class="band l" viewBox="0 0 100 1350" style="height:1350px"><defs>{pat}</defs><rect width=100 height=1350 fill="url(#orn)"/></svg>
<svg class="band r" viewBox="0 0 100 1350" style="height:1350px"><defs>{pat.replace('id=orn','id=orn2')}</defs><rect width=100 height=1350 fill="url(#orn2)"/></svg>
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>

<div class=sun>{_p.SUN}</div><div class=eagle>{EAGLE.replace('width=630 height=333','width=394 height=208')}</div>
<div class=kzw><div class=d>16 ДЕКАБРЯ</div>
<div class=h>С Днём <span style="color:#FEC50C">Независимости,</span><br>Казахстан!</div>
<div class=k>Тәуелсіздік күні құтты болсын!</div>
<div class=w>Пусть Аллах дарует нашей стране мир, единство и процветание, а нашему народу — благополучие, знания и баракат</div>
<div class=s>В честь праздника — последний день скидки −30%</div></div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
I="sh/"
def book(i,theme,title,meta,img,o,n,size="font-size:84px"):
    return page(i,theme,f"""
 <div><span class=tag>Последний день · −30%</span></div>
 <div class=h style="{size};margin-top:26px">{title}</div>
 <div class=meta>{meta}</div>
 <div class=pic><img src={I}{img}></div>
 <div class=price><span class=old>{o} ₸</span><span class=new>{n} ₸</span></div>
""",moon=theme=="green")
S=[
KZ(),
book(2,"green","Хильят ат-тилява","«Украшение чтения Корана» — для учеников и преподавателей, желающих углубить знания таджвида","c_cover.png","15 000","10 500"),
book(3,"cream","Джуз Амма","Учебник и 3 рабочие тетради для заучивания 30-го джуза Корана","c_juz.png","16 000","11 200"),
book(4,"green","Детский таджвид","Игровой набор для детей от 4 до 11 лет: буквы, произношение и первые суры","c_kids.png","15 000","10 500"),
book(5,"cream","Иллюстрированный<br>таджвид","Все правила таджвида с иллюстрациями махраджей и аудиопримерами по QR-кодам","c_illus.png","20 000","14 000",size="font-size:76px"),
book(6,"green","Набор по арабскому<br>языку","10 книг и 200 видеоуроков — чтобы понимать Коран без перевода","c_arabic.png","55 000","38 500",size="font-size:76px"),
page(7,"cream",f"""
 <div style="margin:auto 0">
  {orn}
  <div class=kick>Скидка −30% действует только сегодня</div>
  <div class=h style="font-size:86px">Успейте приобрести<br>книгу <span class=o>со скидкой</span></div>
  <div class=t style="font-size:34px;margin-top:30px">Напишите её название в комментариях —<br>мы свяжемся с вами и всё расскажем</div>
  <div class=chips><span>Хильят ат-тилява</span><span>Джуз Амма</span><span>Детский таджвид</span><span>Иллюстрированный таджвид</span><span>Арабский язык</span></div>
 </div>
"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
