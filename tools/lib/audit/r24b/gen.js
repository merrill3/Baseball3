// R2.4bm, Q6: who holds each pitch in 30 generated leagues (seeds 101-130; no games played).   node gen.js COPY_ROOT
const {loadCore}=require(process.argv[2]+'/tools/lib/load.js');const B3=loadCore();
const T=['FF','SI','FC','SL','ST','CU','CH','FS'];const agg={};
for(let s=101;s<=130;s++){const L=B3.league.create(s);
 const all=[];for(const t of L.teams){const o=t.org;for(const k of ['major','reserve','regulars','bench','starters','relievers','reserves']){} }
 const seen=new Set();const walk=(x,d)=>{if(!x||typeof x!=='object'||d>6||seen.has(x))return;seen.add(x);if(x.pitches&&x.ratings){all.push(x);return;}for(const k in x)walk(x[k],d+1);};walk(L.teams,0);
 for(const p of all){const r=p.role==='SP'?'SP':'RP';const a=agg[r]=agg[r]||{n:0,size:0,h:{},both:0,bySlot:{},hand:{}};a.n++;a.size+=p.pitches.length;for(const t of T)if(p.pitches.includes(t))a.h[t]=(a.h[t]||0)+1;if(p.pitches.includes('SL')&&p.pitches.includes('ST'))a.both++;
  const ang=B3.tune.releaseOf(p.ratings.extension||50,p.tendencies.armSlot,0).armAngle;const b=ang<25?'u25':ang<35?'25-35':ang<45?'35-45':'45+';const q=a.bySlot[b]=a.bySlot[b]||[0,0,0];q[0]++;if(p.pitches.includes('ST'))q[1]++;if(p.pitches.includes('SL'))q[2]++;
  const h=a.hand[p.throws]=a.hand[p.throws]||[0,0];h[0]++;if(p.pitches.includes('ST'))h[1]++;}}
for(const r in agg){const a=agg[r];console.log(r,'n',a.n,'size',(a.size/a.n).toFixed(2),T.map(t=>t+' '+(100*(a.h[t]||0)/a.n).toFixed(1)).join(' '),'both',(100*a.both/a.n).toFixed(1),'slot(n,ST%,SL%)',Object.entries(a.bySlot).map(([k,v])=>k+':'+v[0]+','+(100*v[1]/v[0]).toFixed(0)+','+(100*v[2]/v[0]).toFixed(0)).join(' '),'ST by hand',Object.entries(a.hand).map(([k,v])=>k+':'+(100*v[1]/v[0]).toFixed(0)).join(' '));}
