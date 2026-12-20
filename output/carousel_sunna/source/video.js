const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
const out='/home/user/Madina/output/carousel_sunna';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const fps=30,dur=6;
for(let i=1;fs.existsSync(__dirname+'/c'+i+'.html');i++){
 const dir=__dirname+'/frames';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
 await p.goto('file://'+__dirname+'/c'+i+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 for(let f=0;f<fps*dur;f++){await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),f*1000/fps);
  await p.screenshot({path:dir+'/'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}
 execSync(`ffmpeg -y -loglevel error -framerate ${fps} -i ${dir}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${out}/slide_${i}.mp4`);
 console.log('done',i);}
await b.close();})();
