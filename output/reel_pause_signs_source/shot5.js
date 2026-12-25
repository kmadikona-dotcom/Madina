const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:400,height:300}});
for(let n=1;n<=5;n++){await p.goto('file://'+__dirname+'/nb'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const bb=await p.evaluate(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.width,r.height]});
await p.screenshot({path:__dirname+'/nb'+n+'.png',omitBackground:true,clip:{x:0,y:0,width:Math.ceil(bb[0]+60),height:Math.ceil(bb[1]+70)}});}
await b.close();})();
