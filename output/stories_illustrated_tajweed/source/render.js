const {chromium}=require('playwright');const fs=require('fs');
const out='/home/user/Madina/output/stories_illustrated_tajweed';fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=1;fs.existsSync(__dirname+'/s'+i+'.html');i++){await p.goto('file://'+__dirname+'/s'+i+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const ov=await p.evaluate(()=>{const w=document.querySelector('.wrap');return w.scrollHeight>w.clientHeight+2});console.log(i,'overflow',ov);
await p.screenshot({path:out+'/story_'+i+'.png'});}await b.close();})();
