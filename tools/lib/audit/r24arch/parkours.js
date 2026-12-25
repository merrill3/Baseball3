// Our 29 parks (no Montreal, no Denver) beside parkhalf.py: mean distance a fly must reach to leave, and how much parks differ.   node parkours.js
const fs=require('fs'),vm=require('vm'),root=require('path').resolve(__dirname,'../../../..');global.window=global;
for(const m of fs.readFileSync(root+'/index.html','utf8').matchAll(/src="(js\/core\/[^"]+)"/g))vm.runInThisContext(fs.readFileSync(root+'/'+m[1],'utf8'),m[1]);
const B=global.B3,P=(B.teams.list||B.teams.all||B.teams.TEAMS||Object.values(B.teams).find(Array.isArray)).filter(t=>t.id!='MTL'&&t.id!='DEN');
// a wall h ft high met by a ball falling at about 45 degrees adds h ft to the distance on the ground
for(const [u,v] of [[-45,-38],[-38,-30],[-30,-20],[-20,-8],[-8,8],[8,20],[20,30],[30,38],[38,45]]){const r=P.map(t=>{let s=0,n=0;for(let a=u;a<=v;a+=.5){s+=B.data.fenceAt(a,t.park)+B.data.wallAt(a,t.park);n++}return s/n});const m=r.reduce((a,b)=>a+b)/r.length;console.log(u,v,'ours',r.length,'mean',m.toFixed(0),'sd',Math.sqrt(r.reduce((a,b)=>a+(b-m)**2,0)/r.length).toFixed(1),'min',Math.min(...r).toFixed(0),'max',Math.max(...r).toFixed(0))}
