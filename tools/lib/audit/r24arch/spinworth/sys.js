const fs=require('fs'),path=require('path');const [hr,br,dir,seeds]=process.argv.slice(2);const load=r=>require(path.join(r,'tools/lib/load.js')).loadCore(),H=load(hr),B=load(br);
const TY='FF SI FC SL CU CH FS'.split(' '),A={};
const P={};for(const s of seeds.split(',')){const by=P[s]={};for(const t of H.league.create(s,{schedule:false}).teams)for(const k in t.org)if(Array.isArray(t.org[k]))for(const p of t.org[k])if(p&&p.pitches)by[p.id]=p;}
for(const s of seeds.split(','))for(const r of JSON.parse(fs.readFileSync(`${dir}/H-${s}.json`)).units){const p=P[s][r.id.split(':')[1]];if(!p)continue;const t=r.t,a=H.tune.moveType(t),b=B.tune.moveType(t),z=a.step*H.ratings.steps('mastery',H.ratings.effective(p).mastery[t]),dq=(b.mk-1)*(z-b.mid);
 const q=A[t]||(A[t]={n:0,v:0,h:0,mz:0,un:0,uv:0,uh:0});q.n+=r.n;q.v+=r.n*dq*a.dv;q.h+=r.n*dq*a.dh;q.mz+=r.n*z/(a.step*H.tune.MOVE.stepsSd[t]);if(r.n>=250&&r.sw>=80){q.un++;q.uv+=dq*a.dv;q.uh+=dq*a.dh;}}
console.log('type | by pitches thrown: ivb hb (in) | 250+ units: ivb hb | Mastery z by pitches thrown, mMid now');
for(const t of TY){const q=A[t],f=x=>x.toFixed(3);console.log(t,'|',f(q.v/q.n),f(q.h/q.n),'|',f(q.uv/q.un),f(q.uh/q.un),'|',f(q.mz/q.n),B.tune.MOVE.mMid[t]);}
const g=(a)=>{const m={};for(const t of H.league.create(a,{schedule:false}).teams)for(const k in t.org)if(Array.isArray(t.org[k]))for(const p of t.org[k])if(p)m[p.id]=p;return m;};
const x=g('501'),y=g('502'),sh=Object.keys(x).filter(i=>y[i]);console.log('players',Object.keys(x).length,'same id in another league',sh.length);
const pp=sh.filter(i=>x[i].pitches&&y[i].pitches).slice(0,3);for(const i of pp)console.log(i,x[i].name,'/',y[i].name,JSON.stringify(H.ratings.idZ(x[i],'FF|v').toFixed(3)),JSON.stringify(H.ratings.idZ(y[i],'FF|v').toFixed(3)));
