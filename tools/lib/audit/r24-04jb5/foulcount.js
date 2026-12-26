// node foulcount.js ROOT SEED   (state.md 517)
// how often a foul flight ends as a play that isn't a catch
const [root,seed]=process.argv.slice(2);const B3=require(root+'/tools/lib/load').loadCore();const k={};let n=0;const ip=B3.ball.inPlay;let games=0;
B3.ball.inPlay=function(g,c,s){const p=ip(g,c,s);n++;if(!p.foul&&!p.caught){const f=B3.ball.flight(c,g.park);if(!f.fair){const e=p.script.events.find(e=>e.e==='field'),at=e&&p.script.fielders[e.pos]&&p.script.ball.find(b=>b[0]>=e.t-.005);const foulAt=at&&!(Math.abs(at[1])<=at[2]+.17);const key=p.code+(foulAt?' touched foul':' touched fair')+(e&&f.decided<=e.t+.005?' late':'');k[key]=(k[key]||0)+1;}}return p;};
const L=B3.league.create(seed),Sn=B3.season.create(L,{user:null});B3.season.sim(L,Sn,{to:Sn.days,stop:()=>++games>=700});console.log(seed,games,n,k);
