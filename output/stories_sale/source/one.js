const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/oneday.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>{const w=document.querySelector('.wrap');return w.scrollHeight>w.clientHeight+2}));
await p.screenshot({path:'/home/user/Madina/output/stories_sale/story_1day.png'});await b.close();})();
