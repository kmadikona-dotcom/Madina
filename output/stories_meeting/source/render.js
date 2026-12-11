const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(let i=1;i<=5;i++){await p.goto('file://'+__dirname+'/s'+i+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=8000}));
await p.screenshot({path:'/home/user/Madina/output/stories_meeting/story_'+i+'.png'});}
await b.close();})();
