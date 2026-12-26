// Flies an infielder or outfielder drops, over foul ground and fair (state.md 517): node dropfoul.js ROOT SEED [GAMES]
const [root,seed,games]=process.argv.slice(2),B3=require(root+'/tools/lib/load').loadCore(),c={foul:0,fair:0};let n=0;const ip=B3.ball.inPlay;
B3.ball.inPlay=function(g,x,s){const p=ip(g,x,s);if(p.code==='E'){const e=p.script.events.find(e=>e.e==='error'),f=e&&!p.script.events.some(q=>q.e==='field')&&B3.ball.flight(x,g.park);if(f){let k=0;while(k<f.pts.length-1&&f.pts[k+1][0]<=e.t+1e-6)k++;const q=f.pts[k];c[Math.abs(q[1])<=q[2]+.17?'fair':'foul']++;}}return p;};
const L=B3.league.create(seed),Sn=B3.season.create(L,{user:null});B3.season.sim(L,Sn,{to:Sn.days,stop:()=>++n>=(+games||2430)});console.log(seed,'games',n,'dropped over',c);
