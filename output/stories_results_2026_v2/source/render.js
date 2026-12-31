const {chromium}=require('playwright');const fs=require('fs');
const out='/home/user/Madina/output/stories_results_2026_v2';fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=1;i<=11;i++){await p.goto('file://'+__dirname+'/c'+i+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const ov=await p.evaluate(()=>[...document.querySelectorAll('.wrap')].some(w=>{const r=w.getBoundingClientRect();return w.scrollHeight>w.clientHeight+2||r.top<250}));console.log(i,'overflow',ov);
await p.screenshot({path:out+'/story_'+i+'.png'});}await b.close();})();
