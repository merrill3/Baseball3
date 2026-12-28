// 7b2h3 (563): the topspin line fitted to our own collision in our own games (557 part 8: the line of 557 gives less), by launch, climb, exit speed.   node spinfit.js ARM.json [GAMES]
const fs=require('fs'),path=require('path'),R=path.join(__dirname,'../../../..'),{loadCore}=require(R+'/tools/lib/load.js'),rf=fs.readFileSync;
fs.readFileSync=function(p,...a){let s=rf.call(fs,p,...a);if(String(p).endsWith('js/core/pitch.js')){s=String(s);const put=(x,y)=>{if(s.split(x).length!==2)throw Error('place '+x);s=s.replace(x,y);};
put("return { la: Math.atan2(oz, ox) / RAD, ev: Math.hypot(ox, oz) };","return { la: Math.atan2(oz, ox) / RAD, ev: Math.hypot(ox, oz), rim: spin + 2.5 * slip };");put("    out.contact = { ev:","    if (B3.see57) B3.see57(met, la, la - lift, ev);\n    out.contact = { ev:");}return s;};
const B3=loadCore(),J=JSON.parse(rf(process.argv[2]));for(const k in J){const p=k.split('.'),l=p.pop();let o=B3.tune;for(const x of p)o=o[x];o[l]=J[k];}
const D=[],Q=B3.tune.BALL.ground,N=['-80 to -30','-30 to -15','-15 to -5','-5 to 5','5 to 10','10 to 20'],O=N.map(()=>[]);B3.see57=(m,la,aa,ev)=>{if(la>=20||ev<40)return;const c=m.rim*22/15/.121*30/Math.PI,f=Math.max(Q.spinEnds[0],Math.min(Q.spinEnds[1],Q.spin[0]+Q.spin[1]*la+Q.spin[2]*aa+Q.spin[3]*ev));D.push([1,la,aa,ev,c]);};
const {ratedPair}=require(R+'/tools/lib/testteams.js');for(let i=0;i<+(process.argv[3]||400);i++)B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:'+i)),{type:'regular',rng:B3.rng.create('spin:'+i)}));


// least squares on low balls (la under 5, as spin.py), and what is left over; the collision's percentiles by launch beside the new line's
const S=D.filter(d=>d[1]<5&&d[1]>-60),A=[...Array(4)].map(()=>Array(5).fill(0));for(const d of S)for(let i=0;i<4;i++)for(let j=0;j<5;j++)A[i][j]+=d[i]*d[j];
for(let i=0;i<4;i++){const p=A[i][i];for(let j=i;j<5;j++)A[i][j]/=p;for(let k=0;k<4;k++)if(k!==i){const f=A[k][i];for(let j=i;j<5;j++)A[k][j]-=f*A[i][j];}}
const w=A.map(r=>r[4]),ln=d=>w[0]+w[1]*d[1]+w[2]*d[2]+w[3]*d[3],old=d=>Q.spin[0]+Q.spin[1]*d[1]+Q.spin[2]*d[2]+Q.spin[3]*d[3],pc=v=>{v.sort((a,b)=>a-b);return [.1,.25,.5,.75,.9].map(p=>String(Math.round(v[Math.floor(p*(v.length-1))])).padStart(6)).join('');};
console.log('line: '+w.map(x=>x.toFixed(1)).join(', ')+' | balls '+S.length+' | left over (sd) '+Math.round(Math.sqrt(S.reduce((s,d)=>s+(d[4]-ln(d))**2,0)/S.length)));
for(const [a,b] of [[-80,-30],[-30,-15],[-15,-5],[-5,5]]){const d=D.filter(x=>x[1]>=a&&x[1]<b);console.log((a+' to '+b).padEnd(11),'collision',pc(d.map(x=>x[4])),'| new line',pc(d.map(ln)),'| 557\'s line',pc(d.map(old)),'| over 5,000 rpm: collision '+(100*d.filter(x=>x[4]>5000).length/d.length).toFixed(0)+' of 100');}
