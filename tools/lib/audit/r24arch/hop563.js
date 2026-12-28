// The architect's quick test of outside answer 6 (state.md 557b): run in a scratch copy of the game whose hop() in js/core/ball.js is patched (v1: rim kept at or under the forward speed after the loss; v3: v1 and loss x (forward speed / 95)^2, at most .45; v4: v3 and the bounce tapered above 45 ft/s; v5: the taper alone).
// node run.js COPYDIR [spinCap]: a ball's path on the new ground, straight up the middle, by exit speed and launch.
const path=require('path'),dir=path.resolve(process.argv[2]),cap=+process.argv[3]||9000;
const L=require(path.join(dir,'tools/lib/load.js')); const ctx=L.loadCore(); const B3=ctx.B3||ctx;
B3.tune.BALL.ground={spin:[-5314,-158,138.8,53.9],spinEnds:[-6000,cap],loss:0.15,roll:6};
const out=[];
for(const [ev,la] of [[60,-30],[70,-30],[60,-15],[75,-10],[90,-10],[95,-20],[100,-5],[100,-8],[100,-15],[100,-25],[105,-25],[105,-30],[108,-18]]){
  const p=B3.ball.flight({ev:ev,la:la,sp:0},null).pts; const at=(d)=>{for(let i=1;i<p.length;i++) if(p[i][4]>=d){const a=p[i-1],b=p[i],f=(d-a[4])/(b[4]-a[4]||1);return [a[0]+f*(b[0]-a[0]),a[3]+f*(b[3]-a[3])];} return [NaN,NaN];};
  let hi=0,over=0,n=0; for(const q of p) if(q[4]>=95&&q[4]<=140){n++; hi=Math.max(hi,q[3]); if(q[3]>5) over++;}
  const a=at(105),b=at(130); out.push(`${ev} mph ${la}: at 105 ft ${a[0].toFixed(2)} s, ${a[1].toFixed(1)} ft up | at 130 ft ${b[0].toFixed(2)} s, ${b[1].toFixed(1)} ft up | highest from 95 to 140 ft: ${hi.toFixed(1)} ft; above 5 ft on ${Math.round(100*over/(n||1))} of 100 of that stretch | stops at ${p[p.length-1][4].toFixed(0)} ft`);
}
console.log(out.join('\n'));
