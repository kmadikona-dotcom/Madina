const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/last.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
require('fs').mkdirSync('/home/user/Madina/output/stories_independence',{recursive:true});
await p.screenshot({path:'/home/user/Madina/output/stories_independence/story_lastday.png'});await b.close();})();
