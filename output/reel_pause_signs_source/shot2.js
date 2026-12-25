const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of ['q1','q2','q3','q4','q5']){await p.goto('file://'+__dirname+'/'+k+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const bb=await p.evaluate(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.width,r.height]});
await p.screenshot({path:__dirname+'/'+k+'.png',omitBackground:true,clip:{x:0,y:0,width:Math.ceil(bb[0]+60),height:Math.ceil(bb[1]+70)}});}
await b.close();})();
