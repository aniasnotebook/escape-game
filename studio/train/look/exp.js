// plate (nine-slice) and walls for one look: node exp.js voiture tole <img folder>
const fs=require('fs');let src=fs.readFileSync(__dirname+'/gen.js','utf8').split('const mag=')[0];const {P,Z,chromium}=new Function('require',src+';return{P,Z,chromium}')(require);
const[,,p,z,out]=process.argv;(async()=>{const b=await chromium.launch(),g=await b.newPage();
await g.setViewportSize({width:600,height:420});await g.setContent(`<style>body{margin:0;background:none}svg{display:block}</style>${P[p](600,420)}`);await g.screenshot({path:out+'/train-plate.png',omitBackground:true});
for(const[n,w,h]of[['trwall',1920,1080],['trwallt',1000,1500]]){await g.setViewportSize({width:w,height:h});await g.setContent(`<style>body{margin:0}</style><svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${Z[z](w,h)}</svg>`);await g.screenshot({path:`${out}/m/${n}.jpg`,type:'jpeg',quality:84})}await b.close()})();
