import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base[base.index('CSS="""')+7:base.index('"""\nN=6')]
CSS=CSS.replace("@import url('https://fonts.googleapis.com/css2?family=Oswald","@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@1,500;1,600;1,700&family=Oswald")
CSS+="""
.rv{width:920px;background:#fff;border-radius:40px;padding:64px 60px 48px;text-align:left;position:relative;box-shadow:0 18px 44px rgba(31,43,40,.10);color:#1F2B28}
.rv .qm{position:absolute;top:-46px;left:48px;width:100px;height:100px;border-radius:50%;background:#E8742F;color:#fff;font-family:Lora,serif;font-style:italic;font-weight:700;font-size:120px;line-height:150px;text-align:center}
.rv p{font-weight:500;font-size:33px;line-height:1.5}
.rv p+p{margin-top:18px}
.rv em{font-family:Lora,serif;font-style:italic;font-weight:600;font-size:1.22em;color:#4F6F67;line-height:1.3;background:linear-gradient(transparent 62%,rgba(232,116,47,.22) 62%)}
.rv .who{display:flex;align-items:center;gap:20px;margin-top:36px;padding-top:28px;border-top:2px solid #EFEAE0}
.rv .av{width:76px;height:76px;border-radius:50%;background:#E9E2D6;overflow:hidden;display:flex;align-items:flex-end;justify-content:center;flex:0 0 auto}
.rv .av svg{width:66px;height:80px;margin-bottom:-6px}
.rv .who b{display:block;font-family:Oswald;font-weight:700;font-size:32px;text-transform:uppercase;letter-spacing:1px}
.rv .who span{font-weight:600;font-size:24px;color:#65817A}
.rv .st{margin-left:auto;color:#E8742F;font-size:30px;letter-spacing:4px}
.lead{font-family:Lora,serif;font-style:italic;font-weight:600}
.mini{width:920px;background:#fff;border-radius:30px;padding:34px 44px;text-align:left;color:#1F2B28;font-weight:500;font-size:31px;line-height:1.45;box-shadow:0 12px 30px rgba(31,43,40,.08);margin-top:26px}
.mini em{font-family:Lora,serif;font-style:italic;font-weight:600;font-size:1.2em;color:#4F6F67;background:linear-gradient(transparent 62%,rgba(232,116,47,.22) 62%)}
.green .rv,.green .mini{box-shadow:0 18px 44px rgba(0,0,0,.18)}
"""
SIL=(D/"sil.svg.txt").read_text().replace("C1","#4F6F67").replace("C2","#3E5A53").replace("C3","rgba(247,243,236,.16)")
N=10
import re
SILG=re.sub(r"</?svg[^>]*>","",SIL)
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N:02d}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
def rv(paras,who="Ученица курса",sub="отзыв о преподавателе"):
    ps="".join(f"<p>{p}</p>" for p in paras)
    return f"""<div class=rv><div class=qm>“</div>{ps}<div class=who><div class=av>{SIL}</div><div><b>{who}</b><span>{sub}</span></div><div class=st>★★★★★</div></div></div>"""
def head(k,h): return f'<div class=kick>{k}</div><div class=h style="font-size:56px;margin-bottom:64px">{h}</div>'
S=[
page(1,"green",f"""
 <div style="position:absolute;top:0;left:0;right:0;text-align:center"><div class=kick>Отзывы наших учениц</div></div>
 <div class=lead style="position:absolute;top:56px;left:0;right:0;font-size:47px;line-height:1.3;color:#fff;text-align:center">«Вы стали причиной того, что я&nbsp;стала больше изучать Коран — именно так, как положено. Вы дали мне понять его <span style="color:#F28A4A">глубину и&nbsp;важность</span>»</div>
 <svg style="position:absolute;left:170px;top:360px" width="560" height="590" viewBox="0 -30 600 640">
  <defs>
   <linearGradient id=ag x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#FBF7F0"/><stop offset=1 stop-color="#F1DFCB"/></linearGradient>
   <radialGradient id=gl cx=".5" cy=".42" r=".5"><stop offset=0 stop-color="#FFE2C4" stop-opacity="1"/><stop offset=".55" stop-color="#F7C79F" stop-opacity=".55"/><stop offset=1 stop-color="#F7C79F" stop-opacity="0"/></radialGradient>
   <clipPath id=cp><path d="M40 640V250C40 120 170 40 300 0C430 40 560 120 560 250V640Z"/></clipPath>
  </defs>
  <path d="M14 640V246C14 104 156 18 300 -24C444 18 586 104 586 246V640" fill="none" stroke="#F28A4A" stroke-width="4" opacity=".9"/>
  <path d="M40 640V250C40 120 170 40 300 0C430 40 560 120 560 250V640Z" fill="url(#ag)"/>
  <g clip-path="url(#cp)">
   <ellipse cx="420" cy="250" rx="300" ry="280" fill="url(#gl)"/>
   <image href="girl_color.png" x="58" y="196" width="450" height="414"/>
  </g>
 </svg>
 <div style="position:absolute;top:968px;left:0;right:0;text-align:center"><span style="display:inline-block;background:#E8742F;color:#fff;font-weight:800;font-size:24px;letter-spacing:5px;padding:14px 34px;border-radius:40px">ЛИСТАЙТЕ →</span></div>
"""),
page(2,"cream",head("Отзыв","С нуля — <span class=o>до конца курса</span>")+rv([
 "К вам в школу я пришла можно сказать с нулевым уровнем. Для меня все буквы были как обычные русские буквы, правил я вообще не знала.",
 "Вы сами знаете, сколько раз у меня опускались руки, даже доходило до слёз, но <em>с вашей поддержкой я дошла до конца.</em> Альхамдулиллах!"])),
page(3,"green",head("Отзыв","7 месяцев — <span class=o>и уже суры</span>")+rv([
 "Мы пришли к вам, не умея произнести один слог красиво и правильно, а <em>сегодня мы уже можем читать целые суры</em> — пусть даже не идеально, но уже читаем.",
 "Вы исправили наши махраджи во многих буквах и научили читать каждую букву, давая ей её полное право."]),moon=True),
page(4,"cream",head("Отзыв","Махраджи и сыфаты")+rv([
 "Альхамдулиллах, вы первая, кто взяла меня и довела до конца! Махраджи не знала. <em>Сыфаты даже не снились мне.</em>",
 "Спасибо за вашу трепетную работу, сабр и ответы на наши внезапные вопросы."])+
 '<div class=mini>«Ценные знания очень структурированно и мягко донесены. Ещё надо исправлять, но <em>уже слышу и вижу ошибки</em>»</div>'),
page(5,"green",head("Отзыв","Экзамен <span class=o>без страха</span>")+rv([
 "Перед экзаменом я несколько ночей не спала, думала, что не пройду на углублённый уровень.",
 "Но вы так хорошо провели экзамен, что <em>у меня больше этих страхов никогда не будет.</em> Такая спокойная атмосфера была, что даже не успела понервничать."]),moon=True),
page(6,"cream",head("Отзыв","Сложное — <span class=o>просто</span>")+rv([
 "Благодарю за то, как вы доносите информацию, разжёвывая нам, как самым несмышлёным детям, — и <em>она ложится в память, как будто всегда там была.</em>",
 "За мягкое направление и наставление: к каждой вы подбираете нужные слова."])),
page(7,"green",head("Отзыв","Любовь <span class=o>к Корану</span>")+rv([
 "Спасибо за вашу нежность, теплоту и терпение, за то, как ласково и бережно вы всё объясняли, даже когда нам было трудно.",
 "<em>В вас столько любви к Корану, и эта любовь передавалась нам на каждом уроке.</em> Рядом с вами хотелось учиться и становиться ближе к Аллаху."]),moon=True),
page(8,"cream",head("Отзыв","Не только <span class=o>чтение</span>")+rv([
 "Вы не просто замечательный преподаватель — <em>вы человек, который вдохновляет, поддерживает и прививает любовь к знаниям и Корану.</em>", "Очень ценю вас и бесконечно благодарна за всё, чему вы нас учите."])+
 '<div class=mini>«Мы у вас учимся <em>не только Корану, но и адабу</em>»</div>'),
page(9,"green",head("Отзыв","Путь, который <span class=o>меняет</span>")+rv([
 "Мы стали друг другу родными. Каждая набралась знаний, опыта, новых знакомств.",
 "Каждая сделала вклад в мою душу, изменила меня к лучшему, и <em>такой, как раньше, я уже никогда не буду</em>, ин шаа Аллах."]),moon=True),
page(10,"cream","""
 <div class=kick>Ваш первый шаг</div>
 <div class=h style="font-size:84px">Хотите тоже <span class=o>сделать свой первый шаг</span> к Корану?</div>
 <div class=rule></div>
 <div class=t style="font-size:38px">Станьте одной из наших учениц — начните с первой буквы, а дальше мы пройдём этот путь <b>вместе</b></div>
 <div class=t style="font-size:34px;margin-top:40px">Напишите в комментариях слово</div>
 <div class=cta>АЛИФБА</div>
"""),
]
SIDE=(D/"side3.svg.txt").read_text()
for k,v in {"1":"#4F6F67","2":"#476961","3":"rgba(247,243,236,.16)","4":"#FFFFFF","5":"#F3ECE0","6":"#B9824F"}.items(): SIDE=SIDE.replace(f"@{k}@",v)
S[0]=S[0].replace("SILX",SIDE)
for i,h in enumerate(S,1): (D/f"s{i}.html").write_text(h,encoding="utf-8")
