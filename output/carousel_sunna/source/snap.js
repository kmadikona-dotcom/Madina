const {chromium}=require('playwright');const fs=require('fs');
const out='/home/user/Madina/output/carousel_sunna';fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;fs.existsSync(__dirname+'/c'+i+'.html');i++){await p.goto('file://'+__dirname+'/c'+i+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=4000}));
const ov=await p.evaluate(()=>{const w=document.querySelector('.wrap');return w.scrollHeight>w.clientHeight+2});console.log(i,'overflow',ov);
await p.screenshot({path:out+'/slide_'+i+'.png'});}await b.close();})();
