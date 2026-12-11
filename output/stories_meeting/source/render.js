const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(let i=1;i<=5;i++){await p.goto('file://'+__dirname+'/s'+i+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log(i, await p.evaluate(()=>[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+f.weight).join(',')), await p.evaluate(()=>document.querySelector('.wrap').getBoundingClientRect().bottom));
await p.screenshot({path:'/home/user/Madina/output/stories_meeting/story_'+i+'.png'});}
await b.close();})();
