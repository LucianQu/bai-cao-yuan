const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.join(__dirname,'..');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const embedded=new Set([...html.matchAll(/data:image\/png;base64,([A-Za-z0-9+/=]+)/g)].map(m=>hash(Buffer.from(m[1],'base64'))));
for(const name of ['sheet_extra_defenders.png','sheet_combo_plants.png','gatling_pea.png','sheet_support_plants.png','sheet_element_plants.png','laser_flower.png','sheet_ultimate_plants.png','sheet_ultimate_zombies.png']){
 const buf=fs.readFileSync(path.join(root,'art',name));
 if(!embedded.has(hash(buf)))throw new Error('图片与游戏内嵌素材不一致: '+name);
 if(buf.length<10000||buf.subarray(0,8).toString('hex')!=='89504e470d0a1a0a'||buf.subarray(-8).toString('hex')!=='49454e44ae426082')throw new Error('图片无效: '+name);
 console.log('PASS 图集一致:',name);
}
