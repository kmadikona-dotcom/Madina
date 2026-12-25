const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:400}});
for(const f of fs.readdirSync(__dirname).filter(f=>/^sb\d_\d\.html$/.test(f))){await p.goto('file://'+__dirname+'/'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:__dirname+'/'+f.replace('.html','.png'),omitBackground:true,clip:{x:0,y:0,width:740,height:200}});}
await b.close();})();
