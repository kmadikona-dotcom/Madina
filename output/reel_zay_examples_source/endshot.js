const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const files=fs.readdirSync(__dirname).filter(f=>/^e_\w+\.html$/.test(f));
for(const f of files){await p.goto('file://'+__dirname+'/'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const e=document.getElementById('c').getBoundingClientRect();return [e.x,e.y,e.width,e.height]});
await p.screenshot({path:__dirname+'/'+f.replace('.html','.png'),omitBackground:true,clip:{x:0,y:0,width:Math.ceil(r[0]*2+r[2]),height:Math.ceil(r[1]*2+r[3])}});}
await b.close();})();
