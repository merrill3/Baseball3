// league-level checks, no games: node look.js HEAD BUILD FIRST LAST
const path=require('path');const [h,b,a,z]=process.argv.slice(2);const load=d=>require(path.resolve(d,'tools/lib/load.js')).loadCore();
const H=load(h),B=load(b);const m=v=>v.reduce((x,y)=>x+y,0)/v.length;
const pits=(L)=>L.teams.flatMap(t=>['starters','relievers','reserves'].flatMap(k=>t.org[k].filter(p=>p.pitches).map(p=>({p,k,t:t.id}))));
const acc={head:{},build:{}};
const push=(o,k,v)=>(o[k]=o[k]||[]).push(v);
for(const [n,X] of [['head',H],['build',B]]) for(let s=+a;s<=+z;s++){X.SALT=s+'-';const L=X.league.create(s);
 for(const {p,k} of pits(L)){const r=p.role==='SP'?'SP':'RP',o=acc[n];const act=k!=='reserves';
  push(o,r+' fbonly',p.pitches.every(t=>/FF|SI|FC/.test(t))?1:0);push(o,r+' n'+p.pitches.length,1);push(o,r+' nobreak',p.pitches.some(t=>/SL|ST|CU/.test(t))?0:1);
  push(o,r+' CHFS',p.pitches.includes('CH')&&p.pitches.includes('FS')?1:0);
  if(act){push(o,r+' ovr',X.overall.of(p));push(o,r+' ars',X.overall.arsenal(p).arsenal);push(o,r+' raw',X.overall.raw(p));const A=X.overall.arsenal(p);if(A.breaking!==null)push(o,r+' brk',A.breaking);if(A.offspeed!==null)push(o,r+' off',A.offspeed);push(o,r+' fb',A.fastball);push(o,r+' cmd',p.ratings.command);push(o,r+' velo',p.ratings.velocity);}
  if((k==='starters')!==(r==='SP')&&act)push(o,'odd',1);
  if(p.pitches[0]!=='FF'&&p.pitches[0]!=='SI')push(o,'first not fastball',1);
 }}
for(const n in acc){console.log(n);for(const k of Object.keys(acc[n]).sort())console.log('  ',k.padEnd(12),acc[n][k].length,m(acc[n][k]).toFixed(3));}
console.log('BASE pit',H.overall.BASE.pit,'rel',H.overall.BASE.rel,JSON.stringify(H.overall.BASE.arsenal));
// an old save's pitchers under the build: overall, arsenal, use
B.SALT=H.SALT=undefined;const L=H.league.create(104);const d=[],dA=[];let mx=0;const rs={SP:[],RP:[]};
for(const {p,k} of pits(L)){const x=B.overall.of(p)-H.overall.of(p);d.push(x);dA.push(B.overall.arsenal(p).arsenal-H.overall.arsenal(p).arsenal);if(k!=='reserves')rs[p.role==='SP'?'SP':'RP'].push(x);mx=Math.max(mx,Math.abs(x));}
console.log('old league 104 under the build: Overall change mean SP',m(rs.SP).toFixed(2),'RP',m(rs.RP).toFixed(2),'abs mean',m(d.map(Math.abs)).toFixed(2),'max',mx,'share >=3',m(d.map(x=>Math.abs(x)>=3?1:0)).toFixed(3),'Arsenal abs mean',m(dA.map(Math.abs)).toFixed(2),'max',Math.max(...dA.map(Math.abs)));
// number of draws per pitcher
const ctx=B.players.context();const cnt={};for(const role of ['SP','CL','LR'])for(const tier of ['regular','reserve'])for(let i=0;i<400;i++){const r=B.rng.create('n'+i),q=Object.assign(Object.create(Object.getPrototypeOf(r)),r);let n=0;const nx=r.next.bind(r);r.next=()=>{n++;return nx();};B.players.pitcher(r,ctx,{role,tier});cnt[n]=(cnt[n]||0)+1;}
console.log('draws a pitcher (rng.next seen):',JSON.stringify(cnt));
// 40 later signings by role
const t={};for(let i=0;i<4000;i++){const p=B.players.pitcher(B.rng.create('sign:'+i),{seq:5000+i,used:{}},{role:i%2?'SP':'MR',tier:'reserve',age:25});const k=p.role+(p.throws)+' n'+p.pitches.length;t[k]=(t[k]||0)+1;if(p.pitches.some(x=>!p.arsenal[x]||!(p.arsenal[x].mastery>=1))||(p.pitches.includes('CH')&&p.arsenal.CH.gap===undefined))throw Error('bad '+p.id);}
console.log('signings',JSON.stringify(t));
// two-pitch and seven-pitch pitchers go through every reader
let c2=0,c7=0;B.SALT=undefined;for(let s=101;s<=106;s++)for(const {p} of pits(B.league.create(s)))if(p.pitches.length===2||p.pitches.length===7){const c=B.pitchCard.of(p),A=B.overall.arsenal(p);if(!Number.isFinite(A.arsenal)||Math.abs(c.pitches.reduce((q,x)=>q+x.use,0)-100)>0.5)throw Error('card '+p.id);p.pitches.length===2?c2++:c7++;}
console.log('cards fine: two-pitch',c2,'seven-pitch',c7);
