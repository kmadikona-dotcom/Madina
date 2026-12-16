const {chromium}=require('playwright');const fs=require('fs');
const out='/home/user/Madina/output/carousel_lastday';fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=7;i++){await p.goto('file://'+__dirname+'/c'+i+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const ov=await p.evaluate(()=>{const w=document.querySelector('.wrap');return w?w.scrollHeight>w.clientHeight+2:'-'});console.log(i,'overflow',ov);
await p.screenshot({path:out+'/slide_'+i+'.png'});}await b.close();})();
