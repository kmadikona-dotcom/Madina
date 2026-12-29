import pathlib
D=pathlib.Path(__file__).parent
base=(D/"../carousel/build.py").read_text()
CSS=base.split('CSS="""',1)[1].split('"""\nN=6',1)[0]
CSS=CSS.replace("family=Oswald:wght@600;700","family=Amiri:wght@700&family=Lora:ital,wght@1,600&family=Oswald:wght@600;700")
CSS+="""
.yrs{display:flex;align-items:center;justify-content:center;gap:26px;margin-top:34px}
.yr{display:flex;flex-direction:column;align-items:center}
.yr b{font-family:Oswald;font-weight:700;font-size:190px;line-height:.95;letter-spacing:2px}
.yr span{font-weight:800;font-size:34px;letter-spacing:7px;text-transform:uppercase;margin-top:12px}
.yr.old b{color:transparent;-webkit-text-stroke:4px #D3DBD9}.yr.old span{color:#D3DBD9}
.yr.new b{color:#F28A4A}.yr.new span{color:#fff}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px;width:920px;margin-top:40px}
.tile{background:#fff;border-radius:28px;padding:30px 28px;text-align:left;box-shadow:0 10px 26px rgba(31,43,40,.07)}
.tile svg{width:74px;height:74px;display:block;margin-bottom:18px}
.tile p{font-weight:700;font-size:31px;line-height:1.3}
.page{width:900px;background:#fff;border-radius:30px;padding:40px 46px;text-align:left;box-shadow:0 14px 34px rgba(31,43,40,.08);position:relative;margin-top:36px}
.page .ln{display:flex;gap:22px;align-items:flex-start;padding:16px 0 26px;border-bottom:2.5px dashed #D6D1C6}
.page .ln:last-child{border-bottom:0;padding-bottom:4px}
.page .bx{flex:none;width:40px;height:40px;border:3.5px solid #4F6F67;border-radius:10px;margin-top:2px}
.page .ln p{font-weight:700;font-size:33px;line-height:1.3;color:#1F2B28}
.bub{display:flex;flex-direction:column;gap:20px;width:920px;margin-top:38px}
.bub div{max-width:780px;padding:24px 32px;border-radius:30px;font-weight:700;font-size:32px;line-height:1.3;text-align:left}
.bub div:nth-child(odd){align-self:flex-start;background:#fff;color:#1F2B28;border-bottom-left-radius:8px}
.bub div:nth-child(even){align-self:flex-end;background:#F28A4A;color:#fff;border-bottom-right-radius:8px}
.cal{width:880px;background:#fff;border-radius:30px;overflow:hidden;box-shadow:0 14px 34px rgba(31,43,40,.08);margin-top:36px;text-align:left}
.cal .hd{background:#4F6F67;color:#fff;font-family:Oswald;font-weight:700;font-size:56px;padding:18px 40px;display:flex;justify-content:space-between;align-items:center}
.cal .hd i{font-style:normal;font-family:Montserrat;font-weight:800;font-size:24px;letter-spacing:6px;color:#D3DBD9}
.cal .r{display:flex;align-items:center;gap:22px;padding:22px 40px;border-top:2px solid #EFE8DC;font-weight:700;font-size:33px}
.cal .r em{font-style:normal;flex:none;width:46px;height:46px;border-radius:50%;background:#E8742F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:26px}
.spheres{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;width:920px;margin-top:40px}
.sp{background:#65817A;border-radius:26px;padding:26px 12px 22px;display:flex;flex-direction:column;align-items:center;gap:14px;font-weight:800;font-size:27px;line-height:1.2}
.sp svg{width:70px;height:70px}
.sp.w{grid-column:span 3;flex-direction:row;justify-content:center;background:#F28A4A;padding:22px}
.stairs{display:flex;align-items:flex-end;gap:14px;width:920px;height:560px;margin-top:40px}
.st{flex:1;border-radius:22px 22px 8px 8px;padding:20px 14px;display:flex;flex-direction:column;justify-content:flex-start;text-align:center}
.st b{font-family:Oswald;font-size:40px;text-transform:uppercase;line-height:1.05}
.st small{font-weight:600;font-size:24px;margin-top:8px;line-height:1.25}
.arch{width:900px;border:4px solid #4F6F67;border-radius:450px 450px 34px 34px;padding:120px 50px 50px;position:relative}
.ar{font-family:Amiri;font-weight:700;font-size:70px;direction:rtl;line-height:1.75;color:#4F6F67}
.qm{font-family:Lora;font-style:italic;font-size:300px;line-height:.7;color:#F28A4A;height:150px}
"""
N=10
def page(i,theme,body,moon=False):
    dots="".join(f"<b class={'on' if k==i else ''}></b>" for k in range(1,N+1))
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={theme}>{'<div class=moon></div>' if moon else ''}
<div class=top><i></i><span class=badge>@global_tajweed ✓</span><i></i></div>
<div class=num>{i:02d} / {N}</div>
<div class=wrap>{body}</div>
<div class=foot><div class=dots>{dots}</div><div class=brand>GLOBAL TAJWEED</div></div></body></html>"""
G="#4F6F67";O="#E8742F";C="#F7F3EC"
def ic(p,col=G,sw=5): return f'<svg viewBox="0 0 64 64" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
I={
"eye":'<path d="M4 32s10-18 28-18 28 18 28 18-10 18-28 18S4 32 4 32z"/><circle cx="32" cy="32" r="8" fill="#E8742F" stroke="#E8742F"/>',
"heart":'<path d="M32 54S8 40 8 23a12 12 0 0 1 24-4 12 12 0 0 1 24 4c0 17-24 31-24 31z"/><path d="M24 30h6l3-6 4 12 3-6h4" stroke="#E8742F"/>',
"target":'<circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="13"/><circle cx="32" cy="32" r="3" fill="#E8742F" stroke="#E8742F"/>',
"glass":'<path d="M16 6h32M16 58h32M20 6c0 16 24 16 24 26S20 42 20 58M44 6c0 16-24 16-24 26s24 10 24 26"/><path d="M26 52h12" stroke="#E8742F"/>',
"mosque":'<path d="M14 56V36c0-10 18-12 18-24 0 12 18 14 18 24v20zM8 56h48M28 56V46a4 4 0 0 1 8 0v10"/><path d="M32 4v6" stroke="#F28A4A"/>',
"book":'<path d="M32 16C24 10 14 10 6 12v38c8-2 18-2 26 4 8-6 18-6 26-4V12c-8-2-18-2-26 4zM32 16v38"/>',
"home":'<path d="M8 30 32 10l24 20M14 26v28h36V26M27 54V40h10v14"/>',
"leaf":'<path d="M12 52C12 26 28 12 54 10c0 26-14 42-42 42zM12 52 34 30"/>',
"star":'<path d="m32 8 7 15 16 2-12 11 3 16-14-8-14 8 3-16L9 25l16-2z"/>',
"link":'<path d="M28 36a10 10 0 0 0 14 0l8-8a10 10 0 0 0-14-14l-3 3M36 28a10 10 0 0 0-14 0l-8 8a10 10 0 0 0 14 14l3-3"/>',
"plus":'<circle cx="32" cy="32" r="24"/><path d="M32 22v20M22 32h20"/>',
}
NOTE='''<svg viewBox="0 0 640 330" width="640" height="330">
 <g fill="none" stroke="#D3DBD9" stroke-width="3" opacity=".7"><path d="M540 40a34 34 0 1 0 30 52 28 28 0 1 1-30-52z" fill="#F28A4A" stroke="none"/><path d="M604 36l5 11 11 5-11 5-5 11-5-11-11-5 11-5z" fill="#fff" stroke="none"/><path d="M86 70l4 8 8 4-8 4-4 8-4-8-8-4 8-4z" fill="#fff" stroke="none"/></g>
 <path d="M120 80h400v230H120z" fill="#3E5C55"/>
 <path d="M130 70c60-12 120-10 190 6v224c-70-16-130-18-190-6z" fill="#F7F3EC"/>
 <path d="M510 70c-60-12-120-10-190 6v224c70-16 130-18 190-6z" fill="#fff"/>
 <path d="M320 76v224" stroke="#D6D1C6" stroke-width="3"/>
 <text x="225" y="122" font-family="Oswald" font-weight="700" font-size="34" fill="#ACADA7" text-anchor="middle">2026</text>
 <g stroke="#4F6F67" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M160 156l8 8 14-16M160 202l8 8 14-16M160 248l8 8 14-16"/>
 </g>
 <g stroke="#D6D1C6" stroke-width="6" stroke-linecap="round"><path d="M196 158h96M196 204h80M196 250h90"/></g>
 <text x="415" y="122" font-family="Oswald" font-weight="700" font-size="34" fill="#E8742F" text-anchor="middle">2027</text>
 <g fill="none" stroke="#E8742F" stroke-width="4"><rect x="348" y="142" width="24" height="24" rx="6"/><rect x="348" y="188" width="24" height="24" rx="6"/><rect x="348" y="234" width="24" height="24" rx="6"/></g>
 <g stroke="#D6D1C6" stroke-width="6" stroke-linecap="round"><path d="M388 156h92M388 202h76M388 248h86"/></g>
 <g transform="rotate(-38 560 230)"><rect x="470" y="218" width="170" height="24" rx="6" fill="#E8742F"/><path d="M640 218l30 12-30 12z" fill="#F7F3EC"/><path d="M660 226l10 4-10 4z" fill="#1F2B28"/><rect x="470" y="218" width="30" height="24" fill="#C55E22"/></g>
</svg>'''
def li(items): return "<ul class=list>"+"".join(f"<li data-n={k}>{x}</li>" for k,x in enumerate(items,1))+"</ul>"
S=[
page(1,"green",f"""
 <div class=kick style="color:#F28A4A;margin-bottom:10px;font-size:34px">Отчёт мусульманина</div>
 {NOTE}
 <div class=yrs>
  <div class="yr old"><b>2026</b><span>итоги</span></div>
  <svg width="90" height="60" viewBox="0 0 90 60"><path d="M6 30h70M56 10l22 20-22 20" fill="none" stroke="#F28A4A" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <div class="yr new"><b>2027</b><span>намерения</span></div>
 </div>
 <div class=t style="margin-top:40px;font-size:32px;color:#D3DBD9">Листайте →</div>""",True),
page(2,"cream",f"""
 <svg width="170" height="170" viewBox="0 0 64 64" fill="none" stroke="#E8742F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="30" fill="#4F6F67" stroke="none"/><path d="M32 46S18 38 18 28a7 7 0 0 1 14-2 7 7 0 0 1 14 2c0 10-14 18-14 18z" fill="#F7F3EC" stroke="none"/><path d="M26 31h4l2-4 3 8 2-4h3"/></svg>
 <div class=kick style="margin-top:34px">Зачем подводить итоги?</div>
 <div class=h style="font-size:88px">Отчёт перед собой&nbsp;—<br><span class=o>это поклонение<br>сердца</span></div>
 <div class=t style="margin-top:40px;font-size:36px;width:860px">Мусульманин не проживает жизнь впустую: он <b>осознанно делает шаги к Аллаху</b>.</div>"""),
page(3,"cream",f"""
 <div class=h style="font-size:72px">Почему это нужно<br><span class=o>мусульманину?</span></div>
 <div class=grid>
  <div class=tile>{ic(I['eye'])}<p>Увидеть своё истинное состояние перед Аллахом</p></div>
  <div class=tile>{ic(I['heart'])}<p>Оживить иман, а не просто выполнять дела</p></div>
  <div class=tile>{ic(I['target'])}<p>Исправить намерение, а не считать количество дел</p></div>
  <div class=tile>{ic(I['glass'])}<p>Не прожить жизнь в беспечности</p></div>
 </div>"""),
page(4,"green","""
 <div class=qm>“</div>
 <div class=h style="font-size:84px;margin-top:10px">Отчитывайте себя<br><span class=o>прежде, чем вас<br>призовут к отчёту</span></div>
 <div class=t style="font-size:32px;margin-top:30px;color:#D3DBD9">Умар ибн аль-Хаттаб,<br>да будет доволен им Аллах</div>
 <div class=rule></div>
 <div class=t style="font-size:38px">Этот отчёт — не ради контроля,<br>а ради <b class=o>возвращения к Аллаху</b></div>""",True),
page(5,"cream",f"""
 <div style="display:flex;align-items:center;gap:26px">{ic(I['book'],O,4.5).replace('<svg ','<svg width="110" height="110" ',1)}<div style="text-align:left"><div class=kick style="margin-bottom:6px">Итоги года</div><div class=h style="font-size:104px">Коран</div></div></div>
 <div class=page>
  <div class=ln><span class=bx></span><p>Как я улучшу своё чтение Корана?</p></div>
  <div class=ln><span class=bx></span><p>Как укреплю связь с Кораном?</p></div>
  <div class=ln><span class=bx></span><p>На какие курсы запишусь?</p></div>
  <div class=ln><span class=bx></span><p>Какие шаги сделаю, чтобы совершенствовать чтение?</p></div>
  <div class=ln><span class=bx></span><p>Как исправлю своё намерение?</p></div>
 </div>"""),
page(6,"green","""
 <div class=h style="font-size:76px">Задайте себе<br><span class=o>честные вопросы</span></div>
 <div class=bub>
  <div>Что главное я сделала для изучения Корана в этом году?</div>
  <div>Что больше всего мешало мне учиться?</div>
  <div>Какого результата я достигла?</div>
  <div>Какой урок я вынесла?</div>
  <div>Какого уровня хочу достичь в 2027 году?</div>
 </div>""",True),
page(7,"cream","""
 <div class=h style="font-size:80px">Оглянитесь<br><span class=o>на свой год</span></div>
 <div class=cal><div class=hd>2026<i>ГОДОВОЙ ОТЧЁТ</i></div>
  <div class=r><em>3</em>Три главных урока года</div>
  <div class=r><em>✓</em>Чему я научилась</div>
  <div class=r><em>!</em>Мои ошибки</div>
  <div class=r><em>♡</em>За что я благодарю Аллаха</div>
  <div class=r><em>↺</em>Грехи года — и как от них очиститься</div>
 </div>"""),
page(8,"green",f"""
 <div class=kick style="color:#F28A4A">Намерения на 2027</div>
 <div class=h style="font-size:80px">Намерение<br><span class=o>в каждой сфере</span></div>
 <div class=spheres>
  <div class=sp>{ic(I['mosque'],'#fff',4)}Поклонение</div>
  <div class=sp>{ic(I['book'],'#fff',4)}Знания</div>
  <div class=sp>{ic(I['home'],'#fff',4)}Семья</div>
  <div class=sp>{ic(I['leaf'],'#fff',4)}Здоровье</div>
  <div class=sp>{ic(I['star'],'#fff',4)}Благой нрав</div>
  <div class=sp>{ic(I['link'],'#fff',4)}Родственные<br>связи</div>
  <div class="sp w">{ic(I['plus'],'#fff',4)}Для каждой — своё намерение и свои дуа</div>
 </div>""",True),
page(9,"cream","""
 <div class=kick>Мои цели на 2027</div>
 <div class=h style="font-size:80px">Большая цель —<br><span class=o>маленькими шагами</span></div>
 <div class=stairs>
  <div class=st style="height:34%;background:#E6E0D4;color:#1F2B28"><b>Каждый день</b><small>маленькое дело</small></div>
  <div class=st style="height:55%;background:#8CA19C;color:#fff"><b>Каждую неделю</b><small>шаг вперёд</small></div>
  <div class=st style="height:76%;background:#4F6F67;color:#fff"><b>Каждый месяц</b><small>заметный результат</small></div>
  <div class=st style="height:100%;background:#E8742F;color:#fff"><b>Год</b><small>главная цель достигнута</small></div>
 </div>"""),
page(10,"cream","""
 <div class=arch>
  <svg style="position:absolute;top:34px;left:50%;transform:translateX(-50%)" width="70" height="70" viewBox="0 0 64 64"><path d="M40 6a26 26 0 1 0 18 40A22 22 0 1 1 40 6z" fill="#E8742F"/></svg>
  <div class=ar>إِنَّ ٱللَّهَ لَا يُغَيِّرُ مَا بِقَوۡمٍ<br>حَتَّىٰ يُغَيِّرُواْ مَا بِأَنفُسِهِمۡ</div>
  <div class=h style="font-size:58px;margin-top:20px">«Воистину, Аллах не меняет<br>положения людей,<br><span class=o>пока они не изменят<br>самих себя»</span></div>
  <div class=t style="font-size:30px;margin-top:22px;color:#65817A">Сура «Ар-Раад», 13:11</div>
 </div>
 <div class=t style="font-size:34px;margin-top:40px">Сохраните, чтобы подвести <b>итоги своего года</b></div>"""),
]
for i,h in enumerate(S,1): (D/f"c{i}.html").write_text(h,encoding="utf-8")
