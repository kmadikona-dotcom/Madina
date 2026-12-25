const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/bg.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:__dirname+'/bg.png'});
for(let k=0;fs.existsSync(__dirname+'/cap'+k+'.html');k++){await p.goto('file://'+__dirname+'/cap'+k+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const bb=await p.evaluate(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.width,r.height]});console.log(k,bb.map(Math.round).join('x'));
await p.screenshot({path:__dirname+'/cap'+k+'.png',omitBackground:true,clip:{x:0,y:0,width:Math.ceil(bb[0]+60),height:Math.ceil(bb[1]+70)}});}
await b.close();})();
