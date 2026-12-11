const {chromium}=require('playwright');const fs=require('fs');
const dir=__dirname+'/frames';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/s'+(process.argv[2]||'1')+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const fps=30,dur=+(process.argv[3]||7);
for(let f=0;f<fps*dur;f++){await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),f*1000/fps);
await p.screenshot({path:dir+'/'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:95});}
await b.close();})();
