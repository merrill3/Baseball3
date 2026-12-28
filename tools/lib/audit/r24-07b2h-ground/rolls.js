// 7b2h (553): one ball at a time, straight away, no luck: where it stops; seconds and mph at given feet; bounces.   node rolls.js COPY ARM ..   (arms/NAME.json)
const path=require('path'),fs=require('fs'),C=process.argv[2],{loadCore}=require(path.resolve(C,'tools/lib/load.js'));
const rows=[[55,-22,111,130],[55,-10,115,134],[65,-22,122,141],[65,-10,126,143],[75,-22,123,142],[75,0,136,154],[85,-10,134,153],[80,-5,200,250],[95,-5,200,250],[105,-5,200,250],[110,-3,200,250]];
console.log('mph launch | '+process.argv.slice(3).map(x=>x.padEnd(36)).join('| '));
const F=process.argv.slice(3).map(n=>{const B3=loadCore(),J=JSON.parse(fs.readFileSync(path.join(__dirname,'arms',n+'.json')));for(const k in J){const p=k.split('.'),l=p.pop();let o=B3.tune;for(const x of p)o=o[x];o[l]=J[k];}return B3.ball;});
for(const [ev,la,a,b] of rows){let s=(ev+' '+la).padEnd(10)+' | ';for(const Q of F){const f=Q.flight({ev,la,sp:0,pull:0,L:false,aa:8,spinZ:0,cutZ:0,dragZ:0,airZ:0}),p=f.pts,at=(r)=>{for(let k=1;k<p.length;k++)if(p[k][4]>=r){const u=(r-p[k-1][4])/(p[k][4]-p[k-1][4]);return (p[k-1][0]+u*(p[k][0]-p[k-1][0])).toFixed(2)+'s '+((p[k][4]-p[k-1][4])/(p[k][0]-p[k-1][0])/1.4667).toFixed(0).padStart(2);}return '  .     ';};
 s+=('stops '+(f.wall?'wall':f.stop.r.toFixed(0).padStart(4))+'; '+at(a)+'; '+at(b)).padEnd(36)+'| ';}console.log(s);}
