// The staff test's case in N leagues: does the cover call the starter back?  node cover.js COPY N
const path=require('path'),d=path.resolve(process.argv[2]),{loadCore}=require(d+'/tools/lib/load.js');const B3=loadCore();
let ok=0,no=0,other=0,dupe=0,who=[];
for(let k=0;k<+process.argv[3];k++){const L3=B3.league.create(k?'dup-'+k:'dup2'),S=B3.season.create(L3),tid='NYB',o=S.org[tid],P=id=>B3.staff.player(L3,id);
B3.season.sim(L3,S,{days:5});const A=o.rot[4];if(!B3.staff.swapJobs(L3,S,tid,A,o.pen[5]).ok){other++;continue;}
const B=o.rot[2],up=o.reserves.find(id=>P(id).role!=='SP'&&B3.staff.canMove(L3,S,tid,'swap',id,B,S.day)===null);if(!up){other++;continue;}
const was=o.rot.slice();if(!B3.staff.swap(L3,S,tid,up,B,S.day).ok){other++;continue;}
const nw=o.rot.find(x=>!was.includes(x));const both=o.rot.concat(o.pen);if(new Set(both).size!==both.length)dupe++;
if(o.rot.includes(A))ok++;else{no++;who.push([k,nw,nw&&P(nw).role,nw&&B3.overall.of(P(nw)),'A',P(A).role,B3.overall.of(P(A)),'up',up===nw].join(' '));}
if(!k)console.log(d.slice(-9),'dup2: A back',o.rot.includes(A));}
console.log(d.slice(-9),'A back',ok,'another',no,'case not reached',other,'listed twice',dupe,'|',who.slice(0,6).join('; '));
