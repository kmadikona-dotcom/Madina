// node render.js -> logo_newyear_*.png
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const logo='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'logo_white.png')).toString('base64');
// logo_white.png is 1281x1236; frame top-left corner at (147,21), top-right at (1137,21)
const hat=`<svg class="hat" viewBox="0 0 400 330" width="460" height="380">
 <path d="M40 250 C70 150 150 40 290 30 C330 28 360 60 352 110 C344 160 300 150 300 120 C300 100 250 110 230 150 C210 190 210 230 220 260 Z" fill="#E53935"/>
 <path d="M150 90 C200 55 250 40 290 30 C250 60 230 100 225 140 C215 110 185 95 150 90Z" fill="#C62828" opacity=".55"/>
 <rect x="10" y="232" width="250" height="70" rx="35" fill="#fff" transform="rotate(-8 135 267)"/>
 <circle cx="330" cy="125" r="42" fill="#fff"/>
</svg>`;
const flakes=[[1180,330,50],[1260,470,32],[1150,560,24],[250,720,40],[300,900,26],[1270,880,34]].map(([x,y,s])=>`<div class="f" style="left:${x}px;top:${y}px;font-size:${s}px">❄</div>`).join('');
const colors=['#E53935','#FFDE59','#43A047','#2453EE','#FF8F00'];
const lights=()=>{let s='<svg class="g" viewBox="0 0 1000 120" width="1000" height="120"><path d="M0 10 Q125 80 250 10 Q375 80 500 10 Q625 80 750 10 Q875 80 1000 10" fill="none" stroke="#fff" stroke-width="5"/>';
 for(let i=0;i<16;i++){const x=31+i*62.5;const seg=(x%250)/250;const y=10+2*seg*(1-seg)*70;
  s+=`<g transform="translate(${x} ${y})"><rect x="-7" y="-6" width="14" height="12" rx="3" fill="#fff"/><ellipse cx="0" cy="22" rx="13" ry="19" fill="${colors[i%5]}"/></g>`;}
 return s+'</svg>';};
const css=`*{margin:0;padding:0}body{width:1600px;height:1600px;position:relative;background:transparent;font-family:'Noto Color Emoji'}
.bg{position:absolute;inset:0;border-radius:50%;background:#81C2FA}
.logo{position:absolute;left:377px;top:395px;width:845px;height:816px}
.hat{position:absolute;left:300px;top:250px;width:330px;height:272px;transform:rotate(-16deg)}
.g{display:block}
.f{position:absolute;color:#fff;font-family:'Noto Sans Symbols 2',sans-serif}`;
const variants={hat:'',hat_lights:'lights'};
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1600,height:1600}});
for(const [name,v] of Object.entries(variants)) for(const bg of [false,true]){
 const extra=v?`<div style="position:absolute;left:474px;top:400px;width:653px">${lights().replace('width="1000" height="120"','width="653" height="78"')}</div>`:'';
 await pg.setContent(`<html><head><style>${css}</style></head><body>${bg?'<div class="bg"></div>':''}<img class="logo" src="${logo}">${extra}${hat}${flakes}</body></html>`);
 await pg.screenshot({path:path.join(__dirname,`logo_newyear_${name}${bg?'_preview':''}.png`),omitBackground:!bg});}
await b.close();})();
