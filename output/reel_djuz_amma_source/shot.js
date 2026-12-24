const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const items=JSON.parse(fs.readFileSync(__dirname+'/items.json'));fs.mkdirSync(__dirname+'/ov',{recursive:true});
for(const n of items){await p.goto('file://'+__dirname+'/h_'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const e=await p.$('#e');const bb=await e.boundingBox();if(n.startsWith('cap')){const ov=await p.evaluate(()=>{const p=document.querySelector('#e p');return p.scrollHeight>200});if(ov)console.log(n,'tall');}
await e.screenshot({path:__dirname+'/ov/'+n+'.png',omitBackground:true});}
await b.close();})();
