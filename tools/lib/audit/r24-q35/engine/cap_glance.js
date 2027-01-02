// (3) the cap and (4) the glance rule, from the engine's formulas (collide copied by hand from pitch.js, read only) and the working constants.
const RAD=Math.PI/180, clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const H={q:.2242,qs:.00091,grip:.2857,fric:.3,whole:true,R:2.7,top:1.027566,off:.5897,lose:.7328,keep:[-0.0317,1.5290821,2.675,1.675849,1.835],slip:[.1014,1.9243]};
const Y={from:2.1,soft:1.4,rate:.9}, COLL=.2242, PS=.9, SQ=.89;
function collide(tilt,vb,va,down,up,spin){const c=Math.cos(tilt),n=Math.sin(tilt);
  const bx=-vb*Math.cos(down*RAD),bz=-vb*Math.sin(down*RAD),ax=va*Math.cos(up*RAD),az=va*Math.sin(up*RAD);
  const bn=bx*c+bz*n,bt=-bx*n+bz*c,an=ax*c+az*n,at=-ax*n+az*c,w=Math.max(0,an-bn);
  const out=(1+H.q+H.qs*(160-(H.whole?Math.hypot(ax-bx,az-bz):w)))*w,grip=H.grip*(at-bt-spin),slip=clamp(grip,-H.fric*out,H.fric*out);
  const vn=bn+out,vt=bt+slip,ox=vn*c-vt*n,oz=vn*n+vt*c;return{la:Math.atan2(oz,ox)/RAD,ev:Math.hypot(ox,oz)};}
const closing=(vb,va,down,up)=>Math.atan2(vb*Math.sin(down*RAD)+va*Math.sin(up*RAD),vb*Math.cos(down*RAD)+va*Math.cos(up*RAD));
const capLoss=(dv)=>Y.rate*Y.soft*Math.log(1+Math.exp((dv-Y.from)/Y.soft));
console.log('(3) CAP: paid = bat - .9*1.4*ln(1+exp((dv-2.1)/1.4)); exit mph = x '+(H.top*(1+COLL)).toFixed(4)+' an mph of bat');
console.log('dv | bat mph taken | exit mph taken | share of a 109 mph top, of 100 | share of the next mph that counts');
for(const dv of [-4,-2,0,1,2,2.1,3,4,6,8]){const L=capLoss(dv),m=1-Y.rate/(1+Math.exp(-(dv-Y.from)/Y.soft));console.log(dv+' | '+L.toFixed(3)+' | '+(L*H.top*(1+COLL)).toFixed(3)+' | '+(100*L*H.top*(1+COLL)/109).toFixed(2)+' | '+m.toFixed(3));}
// mean cap loss for a population: dv ~ N(mu, 3.48) with the draw held at +2.5 SD
let s=777;const rnd=()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
const norm=()=>{let u=0;while(u===0)u=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*rnd());};
console.log('mean cap loss, dv = mu + 3.4824*min(2.5,z): mu | mean exit mph taken | of 100 of top | share of swings with dv>2.1 | p90 exit mph taken');
for(const mu of [-5,-1.6,-.1,.5,.7,-.3]){const N=4e5,a=[];let t=0,k=0;for(let i=0;i<N;i++){const dv=mu+3.4824*Math.min(2.5,norm());const L=capLoss(dv)*H.top*(1+COLL);a.push(L);t+=L;if(dv>2.1)k++;}a.sort((x,y)=>x-y);
  console.log(mu+' | '+(t/N).toFixed(3)+' | '+(100*t/N/109).toFixed(2)+' | '+(100*k/N).toFixed(1)+' | '+a[Math.floor(.9*N)].toFixed(2));}
// (4) GLANCE
const pGl=(d)=>{const K=H.keep,side=d<K[0]?3:1;return 1-1/(1+Math.pow(Math.abs((d-K[0])/K[side]),K[side+1]));};
console.log('\n(4) GLANCE chance by inches off center (+: bat under the ball; -: bat over it)');
console.log([-2.5,-2,-1.5,-1,-.5,0,.5,.75,1,1.25,1.5,1.75,2,2.25,2.5].map(d=>d+': '+(100*pGl(d)).toFixed(1)).join('  '));
function ball(d,bat,pit,climb,fall,spin){const vb=.915*pit,line=closing(vb,bat,fall,climb),x=clamp(d/H.R,-.9995,.9995);
  const met=collide(Math.asin(x)+line,vb,bat,fall,climb,spin),sqr=collide(line,vb,bat,fall,climb,spin);
  const top=H.top*(COLL*pit*PS+(1+COLL)*bat);const offC=Math.min(.95,SQ*H.off*Math.pow(Math.max(0,1-met.ev/sqr.ev),H.lose));
  return{la:met.la,bare:met.ev,paid:top*(1-offC),top:top,sq:sqr.ev};}
for(const [bat,pit,climb] of [[72,89,10],[76,93,10],[80,95,10],[76,93,18],[76,93,2]]){
  console.log('\nbat '+bat+' pitch '+pit+' climb '+climb+' fall 6 spin 20: top '+ball(0,bat,pit,climb,6,20).top.toFixed(1)+' square bare '+ball(0,bat,pit,climb,6,20).sq.toFixed(1));
  console.log('inches under | launch | speed as written (bare) | speed, off-center loss paid, no along-bat loss | glance chance of 100');
  for(const d of [0,.25,.5,.75,1,1.25,1.5,1.75,2,2.25,2.5]){const b=ball(d,bat,pit,climb,6,20);console.log(d.toFixed(2)+' | '+b.la.toFixed(1)+' | '+b.bare.toFixed(1)+' | '+b.paid.toFixed(1)+' | '+(100*pGl(d)).toFixed(1));}
}
// crude population (NOT the engine's own): d ~ N(m, 1.45) cut to +-2.7 (m .15 and .4), bat N(72,4.5) -> dv, pitch N(89,5.5), climb N(10,9), fall 6, spin 15
// along-bat loss drawn as in (1) for a middle of 38 (SD 5.9263). Foul launch: rolled as hit.graze has it (tilt 33.2, SD 15).
for(const m of [.15,.4]){const N=3e6;let wb=0,wbG=0,wp=0,wpG=0,all=0,allG=0;const bins={};let wbL=0,wbGL=0;
  for(let i=0;i<N;i++){let d;do{d=m+1.45*norm();}while(Math.abs(d)>2.69);const dv=3.4824*Math.min(2.5,norm());const bat=72+3*norm()+dv,pit=89+5.5*norm(),climb=10+9*norm();
    const vb=.915*pit,line=closing(vb,bat,6,climb),met=collide(Math.asin(d/H.R)+line,vb,bat,6,climb,15),sqr=collide(line,vb,bat,6,climb,15);
    if(Math.abs(met.la)>=90)continue;
    const spot=38+5.9263*norm(),end=1/(1+Math.exp(-(spot-46.56)/2.9868)),lossBar=Math.min(.9,SQ*(.1174*Math.pow(Math.max(0,37.6641-spot)/10,1.82)+.3844*end));
    const paidBat=bat-capLoss(dv),top=H.top*(COLL*pit*PS+(1+COLL)*paidBat),offC=Math.min(.95,SQ*H.off*Math.pow(Math.max(0,1-met.ev/sqr.ev),H.lose));
    let slipK=1;if(d<0)slipK=Math.exp(SQ*H.slip[0]*Math.pow(-d,H.slip[1])*Math.log((1-rnd())*(1-rnd()))/2);
    const evPaid=top*(1-offC)*(1-lossBar)*slipK, g=rnd()<pGl(d);
    const roll=Math.cos((33.2+15*norm())*RAD), laF=Math.asin(clamp(Math.sin(met.la*RAD)*roll,-1,1))/RAD;
    all++;if(g)allG++;
    if(evPaid>=95&&met.la>=25){wp++;if(g)wpG++;const k=Math.floor(d*4)/4;bins[k]=bins[k]||[0,0];bins[k][0]++;if(g)bins[k][1]++;}
    if(met.ev>=95&&met.la>=25){wb++;if(g)wbG++;}
    if(met.ev>=95&&(g?laF:met.la)>=25){wbL++;if(g)wbGL++;}
  }
  console.log('\nCRUDE population, middle of d '+m+': glanced of all forward contact '+(100*allG/all).toFixed(1));
  console.log(' would be 95+/25+ with losses paid: '+(100*wp/all).toFixed(2)+' of 100 contacts; of them glanced '+(100*wpG/wp).toFixed(1)+' (n '+wp+')');
  console.log(' 95+/25+ by the bare speed: '+(100*wb/all).toFixed(2)+'; glanced '+(100*wbG/wb).toFixed(1)+'; with the foul launch rolled (as recorded): '+(100*wbL/all).toFixed(2)+', glanced '+(100*wbGL/wbL).toFixed(1));
  console.log(' by inches under (losses paid, 95+/25+): '+Object.keys(bins).map(Number).sort((a,b)=>a-b).map(k=>k.toFixed(2)+': share '+(100*bins[k][0]/wp).toFixed(1)+' glanced '+(100*bins[k][1]/bins[k][0]).toFixed(0)).join(' | '));
}
