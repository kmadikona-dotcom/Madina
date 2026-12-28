// node render.js [outdir] -> story_1..6.png (1080x1920), Kazakhstan Very Nice informative style
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const F=n=>'data:font/woff2;base64,'+fs.readFileSync(path.join(__dirname,'fonts',n)).toString('base64');
const logo='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'fonts','logo.png')).toString('base64');
const out=process.argv[2]||path.join(__dirname,'out');fs.mkdirSync(out,{recursive:true});
let seed=11;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const snow=()=>Array.from({length:40},()=>{const s=10+rnd()*26;return `<b class="sf" style="left:${rnd()*1040}px;top:${rnd()*1880}px;font-size:${s}px;opacity:${.25+rnd()*.45}">❄</b>`}).join('');
const css=`
@font-face{font-family:M;font-weight:600;src:url(${F('montserrat-latin-600-normal.woff2')})}
@font-face{font-family:M;font-weight:700;src:url(${F('montserrat-latin-700-normal.woff2')})}
@font-face{font-family:M;font-weight:800;src:url(${F('montserrat-latin-800-normal.woff2')})}
@font-face{font-family:M;font-weight:700;font-style:italic;src:url(${F('montserrat-latin-700-italic.woff2')})}
@font-face{font-family:C;font-weight:600;src:url(${F('caveat-latin-600-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:M,'Noto Color Emoji';color:#1f3b8f;
 background:linear-gradient(180deg,#bfe7fc 0%,#8fd3f5 50%,#62bdec 100%)}
.sf{position:absolute;color:#fff;font-family:'Noto Sans Symbols 2',M;text-shadow:0 0 6px rgba(255,255,255,.6)}
.head{position:absolute;top:210px;left:0;right:0;text-align:center}
.head img{width:120px;height:120px}
.head div{font-weight:600;font-size:28px;color:#2b3f73;margin-top:10px}
.wrap{position:absolute;left:80px;right:80px;top:440px;text-align:center}
h1{font-weight:800;font-size:76px;line-height:1.12;text-transform:uppercase;
 background:linear-gradient(90deg,#2a4fb5 0%,#5a5fd0 55%,#9b5bd4 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.y{background:#FFDE59;color:#1f3b8f;-webkit-text-fill-color:#1f3b8f;padding:0 14px;border-radius:14px;-webkit-box-decoration-break:clone}
.pill{display:inline-block;background:#2453EE;color:#fff;font-weight:700;font-style:italic;font-size:40px;line-height:1.25;padding:22px 46px;border-radius:60px;box-shadow:0 10px 30px rgba(36,83,238,.25)}
.script{font-family:C;font-weight:600;font-size:74px;color:#2a63d8;margin-top:26px;transform:rotate(-3deg)}
.script:after{content:'';display:block;width:340px;height:6px;margin:4px auto 0;border-radius:4px;background:#1f2a44;transform:rotate(-2deg)}
p{font-weight:600;font-size:42px;line-height:1.4;color:#2b3f73;margin-top:30px}
p .hl{color:#2453EE;font-weight:800}
.card{background:#fff;border-radius:34px;padding:30px 40px;margin-top:28px;text-align:left;box-shadow:0 14px 40px rgba(31,59,143,.12)}
.card b{display:block;font-weight:800;font-size:50px;color:#2453EE}
.card span{display:block;font-weight:600;font-size:36px;line-height:1.35;margin-top:6px;color:#2b3f73}
ul{list-style:none;margin-top:36px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
li{background:#fff;border-radius:30px;padding:28px 20px;font-weight:700;font-size:38px;line-height:1.25;box-shadow:0 14px 40px rgba(31,59,143,.12)}
li em{display:block;font-style:normal;font-size:70px;margin-bottom:8px}
.tap{position:absolute;right:70px;bottom:250px;background:#2453EE;color:#fff;font-weight:700;font-style:italic;font-size:32px;padding:14px 34px;border-radius:40px}
`;
const S=[
`<div class="wrap"><span class="pill">New Year in Kazakhstan 🎄</span>
<h1 style="margin-top:56px">Did you know Kazakhstan celebrates New Year…</h1>
<h1 style="font-size:130px;margin-top:20px"><span class="y">3 times?</span></h1></div>
<div class="tap">Tap →</div>`,
`<div class="wrap" style="top:430px"><span class="pill">3 New Years 🎉</span>
<div class="card" style="margin-top:50px"><b>January 1</b><span>The main New Year celebration 🎆</span></div>
<div class="card"><b>January 14</b><span>“Old New Year”, by the old calendar ❄️</span></div>
<div class="card"><b>March 21–23</b><span>Nauryz, the traditional Kazakh New Year, on the spring equinox 🌷</span></div></div>`,
`<div class="wrap"><span class="pill">Meet Ayaz Ata 🎅</span>
<h1 style="margin-top:56px">Santa Claus here is called <span class="y">Ayaz Ata</span></h1>
<p>“Grandfather Frost”. He comes with his granddaughter <span class="hl">Akshakar</span>, the Snow Maiden ❄️</p></div>`,
`<div class="wrap" style="top:500px"><span class="pill">Fun fact 🎄</span>
<h1 style="margin-top:56px">Here it’s a <span class="y">New Year tree</span>, not a Christmas tree!</h1>
<p>Christmas is celebrated later, on <span class="hl">January&nbsp;7</span>, and it’s a public holiday in Kazakhstan.</p></div>`,
`<div class="wrap"><span class="pill">New Year table 🍽</span>
<h1 style="margin-top:50px">What’s on the table in Kazakhstan?</h1>
<ul><li><em>🥗</em>Olivier salad</li><li><em>🍊</em>Tangerines</li><li><em>🍖</em>Kazy &amp; beshbarmak</li><li><em>🥂</em>Champagne at midnight</li></ul></div>`,
`<div class="wrap"><span class="pill">Happy New Year ✨</span>
<h1 style="margin-top:56px">Spend your winter holidays in <span class="y">Almaty</span> with us</h1>
<div class="script">Book your winter trip!</div></div>`
];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of S.entries()){await pg.setContent(`<html><head><style>${css}</style></head><body>${snow()}<div class="head"><img src="${logo}"><div>@kazakhstanverynice</div></div>${h}</body></html>`);
await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:path.join(out,`story_${k+1}.png`)});}
await b.close();})();
