// node render.js outdir  -> story_1..6.png (1080x1920)
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const fdir=path.join(__dirname,'..','carousel','fonts');
const f=w=>'data:font/woff2;base64,'+fs.readFileSync(path.join(fdir,`poppins-latin-${w}-normal.woff2`)).toString('base64');
const out=process.argv[2]||path.join(__dirname,'out');fs.mkdirSync(out,{recursive:true});
// deterministic snowflakes
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const snow=()=>Array.from({length:70},()=>{const s=3+rnd()*9;return `<i style="left:${rnd()*1080}px;top:${rnd()*1920}px;width:${s}px;height:${s}px;opacity:${.25+rnd()*.6}"></i>`}).join('');
const mountains=`<svg class="mt" viewBox="0 0 1080 420" preserveAspectRatio="none"><path d="M0 420 L0 250 L120 170 L210 230 L330 90 L430 200 L520 140 L640 260 L760 60 L880 210 L960 150 L1080 240 L1080 420Z" fill="#2a5590"/><path d="M330 90 L300 130 L345 120 L370 140 L392 160 Z M760 60 L725 110 L770 98 L800 120 L815 95Z" fill="#e9f0f8" opacity=".85"/><path d="M0 420 L0 330 L160 280 L300 340 L470 270 L620 330 L800 290 L950 340 L1080 300 L1080 420Z" fill="#13305a"/></svg>`;
const css=`
@font-face{font-family:P;font-weight:600;src:url(${f(600)})}@font-face{font-family:P;font-weight:700;src:url(${f(700)})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:P,'Noto Color Emoji';color:#FEF7E4;
 background:radial-gradient(ellipse at 50% 0%,#2b5a9a 0%,#16335f 45%,#0b1d3a 100%)}
i{position:absolute;border-radius:50%;background:#fff;filter:blur(.6px)}
.mt{position:absolute;left:0;bottom:0;width:1080px;height:420px}
.wrap{position:absolute;left:90px;right:90px;top:270px}
.tag{display:inline-block;font-weight:600;font-size:30px;letter-spacing:4px;color:#0b1d3a;background:#FFDE59;padding:10px 24px;border-radius:40px}
h1{font-weight:600;font-size:84px;line-height:1.1;margin-top:46px;text-shadow:0 4px 24px rgba(0,0,0,.35)}
.y{color:#FFDE59;font-weight:700}
.big{font-weight:700;font-size:150px;line-height:1;color:#FFDE59;margin-top:10px;text-shadow:0 4px 26px rgba(0,0,0,.35)}
p{font-size:46px;line-height:1.35;margin-top:34px;font-weight:600;opacity:.95}
.card{background:rgba(254,247,228,.10);border:2px solid rgba(254,247,228,.25);border-radius:34px;padding:34px 40px;margin-top:34px}
.card b{display:block;color:#FFDE59;font-weight:700;font-size:54px}
.card span{display:block;font-size:40px;line-height:1.3;margin-top:6px;font-weight:600}
ul{list-style:none;margin-top:40px}li{font-size:56px;font-weight:600;line-height:1.25;margin:22px 0}
.hint{position:absolute;left:0;right:0;bottom:300px;text-align:center;font-size:36px;font-weight:600;opacity:.8}
.brand{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-weight:700;font-size:34px;letter-spacing:5px;color:#FEF7E4;opacity:.9}
`;
const S=[
`<div class="wrap"><span class="tag">NEW YEAR IN KAZAKHSTAN</span>
<h1>Did you know Kazakhstan celebrates New Year…</h1><div class="big">3 TIMES?</div></div>
<div class="hint">Tap to find out 👉</div>`,
`<div class="wrap" style="top:430px"><span class="tag">3 NEW YEARS 🎉</span>
<div class="card"><b>January 1</b><span>The main New Year celebration 🎆</span></div>
<div class="card"><b>January 14</b><span>“Old New Year”, by the old calendar ❄️</span></div>
<div class="card"><b>March 21–23</b><span>Nauryz, the traditional Kazakh New Year, on the spring equinox 🌷</span></div></div>`,
`<div class="wrap"><span class="tag">MEET AYAZ ATA 🎅</span>
<h1>Santa Claus here is called <span class="y">Ayaz Ata</span></h1>
<p>“Grandfather Frost”. He comes with his granddaughter <span class="y">Akshakar</span>, the Snow Maiden ❄️</p></div>`,
`<div class="wrap" style="top:560px"><span class="tag">FUN FACT 🎄</span>
<h1>Here it’s a <span class="y">New Year tree</span>, not a Christmas tree!</h1>
<p>Christmas is celebrated later, on <span class="y">January 7</span>, and it’s a public holiday in Kazakhstan.</p></div>`,
`<div class="wrap"><span class="tag">NEW YEAR TABLE 🍽</span>
<h1>What’s on the table in Kazakhstan?</h1>
<ul><li>🥗 Olivier salad</li><li>🍊 Tangerines</li><li>🍖 Kazy &amp; beshbarmak</li><li>🥂 Champagne at midnight</li></ul></div>`,
`<div class="wrap" style="text-align:center"><span class="tag">HAPPY NEW YEAR ✨</span>
<h1>Spend your winter holidays in <span class="y">Almaty</span> with us 🏔</h1>
<p>Book your winter trip via WhatsApp 📲</p></div>`
];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of S.entries()){await pg.setContent(`<html><head><style>${css}</style></head><body>${snow()}${mountains}${h}<div class="brand">KAZAKHSTAN VERY NICE</div></body></html>`);
await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:path.join(out,`story_${k+1}.png`)});}
await b.close();})();
