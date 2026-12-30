// same games, seed by seed: count of margins off right-handers that differ with the hand's levers on and off, in the same state
const path=require('path'),fs=require('fs');module.exports=function(B3){ if(B3.lk)return;B3.lk=1;require(path.join(process.cwd(),'tools/lib/audit/r24arch/tweak.js'))(B3);
const f=B3.manager.cpu.steal;let n=[0,0],x=[0,0];B3.manager.cpu.steal=function(d,g){const F=g.teams[1-g.half],L=F.players[F.pitcher].throws==='L'?1:0,l=d.runners.indexOf(2)>=0?2:1,S=B3.tune.STEAL;
if(l===1){const a=B3.ball.stealOdds(g,l,0),k=[S.leftLead,S.leftCost];S.leftLead=S.leftCost=0;const b=B3.ball.stealOdds(g,l,0);S.leftLead=k[0];S.leftCost=k[1];n[L]++;if(a!==b)x[L]++;}return f(d,g);};
process.on('exit',()=>console.log('chances off right-handers '+n[0]+', judged odds changed '+x[0]+'; off left-handers '+n[1]+', changed '+x[1]));};
