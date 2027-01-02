// dumps the tune words the swing needs, with joined3's levers on (reads only)
const R='/home/user/Baseball3'; process.chdir(R);
const load=require(R+'/tools/lib/load.js'); const fs=require('fs');
const B3=(load.load||load.loadCore||load)();
const L=JSON.parse(fs.readFileSync(R+'/tools/lib/audit/r24-07b2pt1/arms/joined3.json','utf8'));
const T=B3.tune; 
for(const k in L){ const p=k.split('.'); let o=T; for(let i=0;i<p.length-1;i++){ if(o[p[i]]==null) o[p[i]]={}; o=o[p[i]]; } o[p[p.length-1]]=L[k]; }
const S=T.SWING; 
fs.writeFileSync(process.argv[2],JSON.stringify({SWING:{radius:S.radius,missMs:S.missMs,mistime:S.mistime,pass:S.pass,push:S.push,batSd:S.batSd,batCap:S.batCap,slow:S.slow,hit:S.hit,along:S.along,hard:S.hard,evSd:S.evSd,collision:S.collision,plateShare:S.plateShare,barrelCost:S.barrelCost,barrelSlip:S.barrelSlip,depthMap:S.depthMap,foulLine:S.foulLine,bat:S.bat,dir:S.dir,twoStrike:S.twoStrike,oneStrike:S.oneStrike,noStrike:S.noStrike},TIMING:{off:T.TIMING.off},BAT:{batSpeed:T.BAT.batSpeed,launchK:T.BAT.launchK,contactSd:T.BAT.contactSd},PLATOON:T.PLATOON,TYPEreach:Object.fromEntries(Object.keys(T.TYPE).map(k=>[k,T.TYPE[k].reach]))}));
console.log('ok', Object.keys(load), typeof T.SWING.hit.keep.length, S.hit.keep.length, T.PLATOON&&T.PLATOON.hand);
