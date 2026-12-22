// The architect's premise check for R2.4m (state.md 410): per season-pitcher-type means from cache v2. node pitches.js DIR (writes DIR/work/c.json).
const cache=require('../../cache'),fs=require('fs');const S=process.argv[2];
const D=Math.PI/180,G=new Map();
(async()=>{
 await cache.each(process.env.HOME+'/b3-audit/cache',(r)=>{
  if(r.ivb===null||r.hb===null||r.spin_axis===null||r.release_speed===null)return;
  const y=r.game_date.slice(0,4),k=y+'|'+r.pitcher+'|'+r.pitch_type;let g=G.get(k);
  if(!g)G.set(k,g={n:0,s:0,c:0,iv:0,hb:0,px:0,pz:0,sp:0,v:0,aa:0,na:0,sw:0,wh:0,R:r.p_throws});
  g.n++;g.s+=Math.sin(r.spin_axis*D);g.c+=Math.cos(r.spin_axis*D);g.iv+=r.ivb;g.hb+=r.hb;g.px+=r.pfx_x*12;g.pz+=r.pfx_z*12;g.sp+=r.release_spin_rate||0;g.v+=r.release_speed;
  if(r.arm_angle!==null){g.aa+=r.arm_angle;g.na++;} if(r.swing){g.sw++;g.wh+=r.whiff;}
 },{cols:['game_date','pitcher','pitch_type','p_throws','ivb','hb','pfx_x','pfx_z','spin_axis','release_spin_rate','release_speed','arm_angle','swing','whiff']});
 const o={};for(const[k,g]of G)if(g.n>=50)o[k]={n:g.n,ax:(Math.atan2(g.s,g.c)/D+360)%360,iv:g.iv/g.n,hb:g.hb/g.n,px:g.px/g.n,pz:g.pz/g.n,sp:g.sp/g.n,v:g.v/g.n,aa:g.na?g.aa/g.na:null,wh:g.sw>=80?g.wh/g.sw:null,R:g.R};
 fs.writeFileSync(S+'/work/c.json',JSON.stringify(o));console.log(Object.keys(o).length);
})();
