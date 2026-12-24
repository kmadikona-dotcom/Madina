const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const items=JSON.parse(fs.readFileSync(__dirname+'/sitems.json'));fs.mkdirSync(__dirname+'/sp',{recursive:true});
for(const n of items){await p.goto('file://'+__dirname+'/s_'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const e=await p.$('#e');await e.screenshot({path:__dirname+'/sp/'+n+'.png',omitBackground:true});}
await b.close();})();
