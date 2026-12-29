import pathlib
D=pathlib.Path(__file__).parent
FONT="@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@600;700;800&display=block');*{margin:0;padding:0;box-sizing:border-box}body{background:transparent;font-family:Montserrat;color:#1F2B28}.o{color:#E8742F}.g{color:#4F6F67}"
def W(name,css,html):
    (D/f"e_{name}.html").write_text(f"<!DOCTYPE html><html><head><meta charset=utf-8><style>{FONT}{css}</style></head><body><div id=c>{html}</div></body></html>")
W("h1","#c{margin:30px;width:900px;text-align:center;font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:82px;line-height:1.06}",
  "Хотите встретить<br>Рамадан<br><span class=o>уже с Кораном?</span>")
W("l2","#c{margin:20px;width:860px;text-align:center;font-weight:700;font-size:38px;line-height:1.35}",
  "В честь наступления Рамадана<br><b class=g>Global Tajweed</b> дарит")
for n in list(range(0,100,5))+[100]:
    W(f"n{n}","#c{margin:20px;width:820px;display:flex;align-items:baseline;justify-content:center;gap:22px}b{font-family:Oswald;font-size:250px;line-height:.9;color:#E8742F}span{font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:66px}",
      f"<b>{n}</b><span>участницам</span>")
W("l4","#c{margin:24px;width:860px;text-align:center;font-weight:700;font-size:42px;line-height:1.3}i{font-style:normal;display:inline-block;background:#E8742F;color:#fff;font-weight:800;padding:6px 22px;border-radius:40px;margin-top:10px}",
  "доступ к курсу <b class=g>«АлифБа»</b><br><i>на 7 дней</i>")
W("st","#c{margin:30px;width:780px;background:#4F6F67;color:#fff;border-radius:34px;padding:28px 40px;display:flex;align-items:center;gap:30px;box-shadow:0 16px 36px rgba(31,43,40,.18)}b{font-family:Oswald;font-size:120px;line-height:1;color:#F28A4A}p{font-weight:700;font-size:31px;line-height:1.3;text-align:left}p strong{display:block;font-family:Oswald;text-transform:uppercase;font-size:46px;margin-bottom:6px}",
  "<b>36</b><p><strong>видеоуроков</strong>знакомство с арабским алфавитом и первые шаги к чтению Корана</p>")
W("h2","#c{margin:30px;width:880px;text-align:center}svg{display:block;margin:0 auto 10px}div.t{font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:76px;line-height:1.08}",
  '<svg width="84" height="84" viewBox="0 0 64 64"><rect x="8" y="26" width="48" height="32" rx="5" fill="#4F6F67"/><rect x="5" y="18" width="54" height="12" rx="4" fill="#E8742F"/><rect x="29" y="18" width="6" height="40" fill="#F7F3EC"/><path d="M32 18c-4-10-16-12-16-4 0 4 8 4 16 4zm0 0c4-10 16-12 16-4 0 4-8 4-16 4z" fill="none" stroke="#E8742F" stroke-width="4"/></svg><div class=t>Чтобы получить<br><span class=o>доступ</span></div>')
for k,txt in [(1,"Подпишитесь<br>на нашу страницу"),(2,"Напишите в комментариях<br>слово")]:
    W(f"s{k}","#c{margin:30px;width:820px;background:#fff;border-radius:30px;padding:26px 34px;display:flex;align-items:center;gap:28px;box-shadow:0 14px 32px rgba(31,43,40,.1);text-align:left}em{flex:none;font-style:normal;width:84px;height:84px;border-radius:50%;background:#E8742F;color:#fff;font-family:Oswald;font-size:50px;display:flex;align-items:center;justify-content:center}p{font-weight:800;font-size:40px;line-height:1.25}",
      f"<em>{k}</em><p>{txt}</p>")
WORD="АЛИФБА"
for k in range(len(WORD)+1):
    W(f"b{k}","#c{margin:40px;width:640px;height:170px;background:#E8742F;border-radius:40px;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px rgba(232,116,47,.35);font-family:Oswald;font-weight:700;font-size:110px;color:#fff;letter-spacing:6px}i{display:inline-block;width:6px;height:96px;background:#fff;margin-left:8px;opacity:%s}"%("1" if k<len(WORD) else "0"),
      f"«{WORD[:k]}<i></i>»" if k else "<i></i>")

import base64
LG="data:image/png;base64,"+base64.b64encode((D/"glogo.png").read_bytes()).decode()
for k,(lab,bgc) in enumerate([("Подписаться","#E8742F"),("Подписаны ✓","#4F6F67")]):
    W(f"prof{k}","#c{margin:30px;width:800px;background:#fff;border-radius:30px;padding:24px 28px;display:flex;align-items:center;gap:22px;box-shadow:0 16px 36px rgba(31,43,40,.14)}img{width:110px;height:110px;border-radius:50%;flex:none;border:4px solid #E8742F}.n{flex:1;text-align:left}.n b{display:block;font-weight:800;font-size:38px}.n span{font-weight:600;font-size:26px;color:#65817A}.btn{flex:none;width:240px;text-align:center;background:BGC;color:#fff;font-weight:800;font-size:27px;padding:18px 0;border-radius:18px}".replace("BGC",bgc),
      f'<img src="{LG}"><div class=n><b>global_tajweed <span style="color:#3897F0;font-size:30px">✔</span></b><span>Global Tajweed · Коран и таджвид</span></div><div class=btn>{lab}</div>')

W("tease","#c{margin:24px;display:inline-flex;align-items:center;gap:20px;background:#fff;border-radius:40px;padding:16px 34px 16px 22px;box-shadow:0 12px 30px rgba(31,43,40,.1);font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:44px;color:#1F2B28;white-space:nowrap}",
  '<svg width="64" height="64" viewBox="0 0 64 64"><rect x="8" y="26" width="48" height="32" rx="5" fill="#4F6F67"/><rect x="5" y="18" width="54" height="12" rx="4" fill="#E8742F"/><rect x="29" y="18" width="6" height="40" fill="#F7F3EC"/><path d="M32 18c-4-10-16-12-16-4 0 4 8 4 16 4zm0 0c4-10 16-12 16-4 0 4-8 4-16 4z" fill="none" stroke="#E8742F" stroke-width="4"/></svg><span>В конце — <span class=o>небольшой сюрприз</span></span>')
