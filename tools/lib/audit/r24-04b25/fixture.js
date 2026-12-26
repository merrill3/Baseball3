// The flight test's 400 recorded balls against a copy: what differs (state.md 521).   node fixture.js /ABSOLUTE/COPY
const {loadCore}=require(process.argv[2]+'/tools/lib/load.js'),B3=loadCore();let n=0,d={},far=0,W=0;
for(const [c,pk,e] of require(process.argv[2]+'/tools/tests/fixtures/flight-a3.json')){n++;const f=B3.ball.flight(c,pk?B3.teams.park(pk):undefined),q=(a,b)=>a===null||a===undefined?b!==null&&b!==undefined:b===null||Math.abs(a-b)>=2e-4,k=(x)=>d[x]=(d[x]||0)+1;
if(q(f.land?f.land.t:null,e.land?e.land[0]:null)||q(f.land?f.land.r:null,e.land?e.land[1]:null))k('land');for(const x of['hr','wall','stop'])if(q(f[x]?f[x].t:null,e[x]))k(x);if(f.fair!==e.fair)k('fair');}
console.log(n,'balls; differ:',d);
