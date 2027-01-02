// 7b2h7b's copy of 7b2h7a's fly7.js: two more inputs a ball, height at contact (ft) and the spin's turn (degrees); Q.form 'arrow' (iv) or 'under' (v).
// 7b2h7a's bench: js/core/ball.js flight()'s air part, copied, to the ground only, with knobs the game hasn't got. Base: g4's ball, as r24-07b2h6/fly.js.
// In: f32 rows of 12 (fly.js's ten: speed, launch, where it comes down, left-handed, climb, four draws, elevation; then a on drag and b on lift for this ball). Out, 4 a row: feet, seconds, start direction, where it came down.
// Q: {lift,drag (times), m,bdrag,at,k,a,u0,W,sat (values), by (degrees of backspin lost a degree started to pull), byc (its center), powD,powL}
const fs=require('fs'),path=require('path'),R=path.resolve(__dirname,'../../../..'),B3=require(R+'/tools/lib/load.js').loadCore(),B=B3.tune.BALL,V=B.bend;
const arm=JSON.parse(fs.readFileSync(path.join(__dirname,'../r24-07b2h4/arms/g4.json')));B.low=arm['BALL.low'];B.share=arm['BALL.share'];B.dragSd=arm['BALL.dragSd'];V.sd=arm['BALL.bend.sd'];B.drag=arm['BALL.drag'];
const q=Object.assign({lift:1,drag:1,m:V.m,bdrag:V.drag,at:V.at,k:V.k,a:V.a,u0:V.u0,W:V.W,sat:V.sat,by:0,byc:0,powD:.125,powL:.125,tw:1},JSON.parse(process.env.Q||'{}'));
const [,,fin,fout,part,parts]=process.argv,buf=fs.readFileSync(fin),I=new Float32Array(buf.buffer,buf.byteOffset,buf.length/4),W=14,N=I.length/W,a0=Math.floor(N*part/parts),a1=Math.floor(N*(+part+1)/parts),O=new Float32Array(4*(a1-a0));
const D2R=Math.PI/180,MPH=5280/3600,G=32.174,A=B.air,dt=B.dt,low=B.low;
function go(c,st){const psi=(c[3]>0?1:-1)*st*D2R;let sn=Math.sin(psi),cs=Math.cos(psi),x=0,y=0;const ev=c[0],L=c[1],la=L*D2R,v=ev*MPH,air=Math.exp(-A.k*(c[9]-A.ref)/A.height)*(1+B.airSd*c[8]);
  const back0=L-q.u0-q.a*(c[4]-9)-q.by*(st-q.byc)+V.sd*c[5],cut0=q.k*(st-q.at+V.sd*c[6]),tn=c[13]*D2R,ct=Math.cos(tn),si=Math.sin(tn),back=c[13]?(q.form==='under'?back0*ct:back0*ct+cut0*si):back0,cut=c[13]?(q.form==='under'?cut0-back0*si:cut0*ct-back0*si):cut0,g=Math.sqrt(back*back+cut*cut+q.W*q.W),level=back>0?1/Math.sqrt(1+q.sat*q.sat*back*back/900):1,rough=Math.sqrt(back*back+q.m*q.m*cut*cut);
  const held=B.share?1+B.share*B.dragSd*c[7]:1,l0=B.lift*q.lift*air,lift=L>0||(low&&low.spin)?l0*level*back/g*held*c[11]:0,turn=q.tw*(c[3]>0?1:-1)*l0*cut/g,drag=B.drag*q.drag*air*B.live*((1+q.bdrag*rough/g)*(1+B.dragSd*c[7]))*c[10];
  let vr=v*Math.cos(la),vh=v*Math.sin(la),h=low&&low.height?low.height+(c[12]-low.height)*Math.min(1,Math.max(0,(L-low.over[0])/(low.over[1]-low.over[0]))):c[12],t=0,pR=null,pH=0;
  while(t<B.maxTime){const s=Math.sqrt(vr*vr+vh*vh),ref=B.dragRef/(s>20?s:20),e8=Math.sqrt(Math.sqrt(Math.sqrt(ref))),sl=q.powL===.125?e8:Math.pow(ref,q.powL),up=lift*sl,pull=drag*(q.powD===.125?e8:Math.pow(ref,q.powD));
    const ar=-pull*s*vr-up*s*vh,ah=-pull*s*vh+up*s*vr-G,r0=vr,h0=vh;if(pR===null){pR=ar;pH=ah;}vr+=(1.5*ar-.5*pR)*dt;vh+=(1.5*ah-.5*pH)*dt;pR=ar;pH=ah;
    const mr=(r0+vr)/2,mh=(h0+vh)/2,d=turn*sl*s*dt,e=1-d*d/2,z=sn*e+cs*d;cs=cs*e-sn*d;sn=z;x+=mr*sn*dt;y+=mr*cs*dt;h+=mh*dt;t+=dt;if(h<=0)return[Math.sqrt(x*x+y*y),t,Math.atan2(x,y)/D2R*(c[3]>0?1:-1)];}
  return null;}
for(let i=a0;i<a1;i++){const c=I.subarray(i*W,i*W+W);let st=c[2],p=null,k=0,ls=NaN,lm=NaN;for(;k<14;k++){p=go(c,st);const e=p?p[2]-c[2]:NaN;if(!(Math.abs(e)>.02)||k===13)break;let u=(e-lm)/(st-ls);if(!(u>.5&&u<5))u=1/.9;ls=st;lm=e;st-=e/u;} /* the aim: by the last two tries' slope (fly.js's fixed .9 doesn't settle when the turn is much larger than today's) */O.set(p?[p[0],p[1],st,p[2]]:[NaN,NaN,st,NaN],4*(i-a0));}
fs.writeFileSync(fout+'.'+part,Buffer.from(O.buffer));
