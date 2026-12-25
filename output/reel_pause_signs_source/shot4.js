const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:300}});
await p.goto('file://'+__dirname+'/badge.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:__dirname+'/badge.png',omitBackground:true,clip:{x:0,y:0,width:432,height:160}});await b.close();})();
