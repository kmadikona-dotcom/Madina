// usage: node render.js spec.json outdir
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const spec=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];
const dir=__dirname;
const f=w=>'data:font/woff2;base64,'+fs.readFileSync(path.join(dir,'fonts',`poppins-latin-${w}-normal.woff2`)).toString('base64');
const img=p=>'data:image/jpeg;base64,'+fs.readFileSync(p).toString('base64');
const css=`
@font-face{font-family:P;font-weight:600;src:url(${f(600)})}
@font-face{font-family:P;font-weight:700;src:url(${f(700)})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#111;font-family:P}
.g{position:absolute;inset:0;display:grid;grid-template:1fr 1fr/1fr 1fr}
.g div{background-size:cover;background-repeat:no-repeat}
.lab{position:absolute;left:0;right:0;top:675px;transform:translateY(-50%);text-align:center;color:#FEF7E4;
 font-weight:600;font-size:86px;line-height:1.02;letter-spacing:-0.5px;text-shadow:0 0 24px rgba(0,0,0,.55),0 2px 10px rgba(0,0,0,.45)}
.t{position:absolute;left:112px;top:262px;color:#FEF7E4;font-weight:600;font-size:104px;line-height:1.08;letter-spacing:-1px;
 text-shadow:0 0 28px rgba(0,0,0,.55),0 2px 12px rgba(0,0,0,.4)}
.big{position:absolute;left:104px;top:598px;color:#FFDE59;font-weight:700;font-size:196px;line-height:1;letter-spacing:-2px;
 text-shadow:0 0 30px rgba(0,0,0,.45),0 3px 14px rgba(0,0,0,.35)}
`;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(const [i,s] of spec.entries()){
 const cells=s.photos.map(p=>`<div style="background-image:url('${img(p.file)}');background-position:${p.pos||'center'}"></div>`).join('');
 const txt=s.cover?`<div class="t">${s.title}</div><div class="big">${s.big}</div>`:`<div class="lab">${s.label}</div>`;
 await pg.setContent(`<html><head><style>${css}</style></head><body><div class="g">${cells}</div>${txt}</body></html>`,{waitUntil:'load'});
 await pg.evaluate(()=>document.fonts.ready);
 await pg.screenshot({path:path.join(out,`slide_${i+1}.jpg`),type:'jpeg',quality:93});}
await b.close();})();
