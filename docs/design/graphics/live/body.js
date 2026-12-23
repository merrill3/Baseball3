// The sculpted body (body-data.js, made by body.py) carried by the motion's joints. No drawing here. Inches, in the motion's own frame.
// Every point follows up to five bones, blended as turns rather than as places (dual quaternions), so bent hips, knees and elbows keep their thickness.
(function(){
'use strict';
const D=Math.PI/180,Z=[0,0,1],clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),add=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k],sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],len=a=>Math.hypot(a[0],a[1],a[2]),unit=a=>{const l=len(a)||1e-9;return[a[0]/l,a[1]/l,a[2]/l]},mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],flat=(a,n)=>unit(add(a,n,-dot(a,n))),ss=(t,a,b)=>{const x=clamp((t-a)/(b-a),0,1);return x*x*(3-2*x)};
// turns, as quaternions x y z w
const qm=(a,b)=>[a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]],qn=q=>{const l=Math.hypot(q[0],q[1],q[2],q[3]);return[q[0]/l,q[1]/l,q[2]/l,q[3]/l]},
 qr=(q,v)=>{const u=[q[0],q[1],q[2]],t=cross(u,v),s=[2*t[0],2*t[1],2*t[2]];return add(add(v,s,q[3]),cross(u,s))},qa=(n,a)=>{const s=Math.sin(a/2);return[n[0]*s,n[1]*s,n[2]*s,Math.cos(a/2)]},arc=(a,b)=>{const c=cross(a,b);return qn([c[0],c[1],c[2],1+dot(a,b)])},
 slerp=(a,b,t)=>{let d=a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3],g=1;if(d<0){g=-1;d=-d}const o=Math.acos(Math.min(1,d));if(o<1e-4)return a;const s=Math.sin(o),p=Math.sin((1-t)*o)/s,q=g*Math.sin(t*o)/s;return a.map((x,i)=>x*p+b[i]*q)},
 frame=(x,y,z)=>{const t=x[0]+y[1]+z[2];if(t>0){const s=2*Math.sqrt(t+1);return qn([(y[2]-z[1])/s,(z[0]-x[2])/s,(x[1]-y[0])/s,s/4])}if(x[0]>y[1]&&x[0]>z[2]){const s=2*Math.sqrt(1+x[0]-y[1]-z[2]);return qn([s/4,(y[0]+x[1])/s,(z[0]+x[2])/s,(y[2]-z[1])/s])}if(y[1]>z[2]){const s=2*Math.sqrt(1+y[1]-x[0]-z[2]);return qn([(y[0]+x[1])/s,s/4,(z[1]+y[2])/s,(z[0]-x[2])/s])}const s=2*Math.sqrt(1+z[2]-x[0]-y[1]);return qn([(z[0]+x[2])/s,(z[1]+y[2])/s,s/4,(x[1]-y[0])/s])},
 turn=(a,b,n)=>Math.atan2(dot(cross(a,b),n),dot(a,b)),twist=(q,n0,n,d)=>qm(qa(d,turn(flat(qr(q,n0),d),flat(n,d),d)),q);
// how far the pelvis tips forward, degrees. Swing: measured (the study's pelvTilt, where minus is forward). Pitch: not measured; our estimate from the lean of the trunk and the lift of the higher thigh
function tip(J,move,t){
  if(move==='swing'){const T=window.LIVE.tilt,n=T.length;if(t<=T[0][0])return-T[0][1];for(let i=1;i<n;i++)if(t<=T[i][0])return-(T[i-1][1]+(T[i][1]-T[i-1][1])*(t-T[i-1][0])/(T[i][0]-T[i-1][0]));return-T[n-1][1]}
  const lean=Math.asin(clamp(dot(J.up,J.hf),-1,1))/D,lift=Math.max(...['F','B'].map(s=>{const d=unit(sub(J['knee'+s],J['hip'+s]));return Math.acos(clamp(-d[2],-1,1))/D*ss(dot(d,J.hf),-.1,.3)})); return .6*lean-.2*Math.max(0,lift-35);
}
// the middle line of the neck: up out of the chest first, then over to the head
function neckAt(J,t){const a=add(add(J.sc,J.up,-2.5),J.sf,-.2),m=add(add(J.sc,J.up,2.2),J.sf,-.1),e=add(add(J.head,J.neck,-2.3),J.look,-.9);return mix(mix(a,m,t),mix(m,e,t),t)}
const SQUASH=1.6;      // about 1.2 of cloth and air, the rest flesh
let raw;const bytes=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
function load(){const B=window.LIVE.body,n=B.n,m=B.mid,h=(n+m)/2,K=B.per,kn=B.spine.length,both=(t,flip)=>{const o=new Float32Array(n*3);o.set(t);for(let i=h;i<n;i++)for(let j=0;j<3;j++)o[i*3+j]=(j?1:-1)*t[(i-h+m)*3+j];return o},swap=b=>b<kn||b>kn+17?b:b<kn+9?b+9:b-9,b0=bytes(B.b),w0=bytes(B.w),b=new Uint8Array(n*K),w=new Float32Array(n*K);
  for(let i=0;i<n;i++){const k=i<h?i:i-h+m;for(let j=0;j<K;j++){b[i*K+j]=i<h?b0[k*K+j]:swap(b0[k*K+j]);w[i*K+j]=w0[k*K+j]/255}}
  const i0=new Uint16Array(bytes(B.i).buffer),i=new Uint16Array(i0.length*2),ot=v=>v<m?v:v+h-m; i.set(i0); for(let k=0;k<i0.length;k+=3){i[i0.length+k]=ot(i0[k]);i[i0.length+k+1]=ot(i0[k+2]);i[i0.length+k+2]=ot(i0[k+1])}
  const k0=bytes(B.kind),u0=new Int16Array(bytes(B.u).buffer),kind=new Uint8Array(n),u=new Float32Array(n);for(let v=0;v<n;v++){const k=v<h?v:v-h+m;kind[v]=k0[k];u[v]=u0[k]/5000}
  raw={n,h,m,K,kn,b,w,kind,u,p:both(Float32Array.from(new Int16Array(bytes(B.p).buffer),v=>v*B.k)),i,d:{}}; for(const k in B.dials){const[s,t]=B.dials[k];raw.d[k]=both(Float32Array.from(new Int8Array(bytes(t).buffer),v=>v*s))} return raw}
function make(dials,wear={}){
  const R=raw||load(),B=window.LIVE.body,{n,K,kn,b,w,kind,u}=R,I=R.i.filter(((_,i,a)=>{const t=i-i%3,k=Math.max(kind[a[t]],kind[a[t+1]],kind[a[t+2]]);return k===1?!wear.socks:k===6?!!wear.socks:true})),p=R.p.slice(); for(const k in dials){const t=R.d[k];if(!t)continue;for(let i=0;i<p.length;i++)p[i]+=t[i]*dials[k]}
  const part=new Float32Array(n),R3=new Float32Array(n*3); for(let v=0;v<n;v++){const k=kind[v],x=R.p[v*3],y=R.p[v*3+1],z=R.p[v*3+2],o=B.J[x<0?'F':'B'],t=u[v],ax=(a,b,c)=>t<1?mix(a,b,t):mix(b,c,t-1);let c=[0,0,0],L=0; if(k<2||k===6){c=ax(o.hip,o.knee,o.ank);if(t<0)c=[o.hip[0],0,z];L=t*17}else if(k===5||(k===2&&t>.12)){c=ax(o.sh,o.elb,o.wr);L=k===2?17+t/.84*17:t*17}else L=k===2?23.2-(B.collar-z-.42*(y-1.2)+.5*Math.sqrt(x*x+.3)):z;
    part[v]=k<2?(x<0?2:3):k===2?(t>.12?(x<0?5:6):4):k===3?13:k===5?7:0; R3[v*3]=x-c[0];R3[v*3+1]=k<2?c[1]-y:y-c[1];R3[v*3+2]=L}
  const NB=kn+19,Q=new Float64Array(NB*8); let c=0;
  const put=(q,p0,p1)=>{const o=c++*8,t=sub(p1,qr(q,p0)),d=qm([t[0],t[1],t[2],0],q);for(let i=0;i<4;i++){Q[o+i]=q[i];Q[o+4+i]=d[i]/2}};   // p0 at rest goes to p1
  const M={n,idx:I,rest:p,sewn:R.p,part,on:R3,kind,along:u,solve,skin,neckAt,miss:0,bones:Q};
  function solve(J,fwd){joints=J;
    c=0; const rt=J.hl.map(v=>-v),u0=flat(Z,rt),th=fwd*D,up=add(u0.map(v=>v*Math.cos(th)),cross(u0,rt),Math.sin(th)),qp=frame(rt,cross(up,rt),up);
    // the chest: part of a tilt of the shoulder line is the shoulders' own, the ribs take the rest; it leans on past the line from hips to shoulders, as the top of a bent back does
    const sl=J.sl,a=Math.asin(clamp(dot(sl,J.up),-1,1)),own=clamp(a*.45,-14*D,14*D),fl=flat(sl,J.up),rib=add(fl.map(v=>v*Math.cos(a-own)),J.up,Math.sin(a-own)),cr=rib.map(v=>-v),S0=[0,B.J.F.sh[1],B.J.F.sh[2]],lean=Math.atan2(S0[1],S0[2]),uc=flat(J.up,cr),
     ex=clamp((turn(flat(up,cr),uc,cr)+lean)*.75,-35*D,35*D),cu=qr(qa(cr,ex+lean),uc),qc=frame(cr,cross(cu,cr),cu);
    const at=B.spine.map(z=>[0,-1,z]),W=at.map((_,i)=>.5*ss(i/(kn-1),0,1)+.5*i/(kn-1)),q=W.map(x=>slerp(qp,qc,x)),C=[]; let e;
    for(let n=0;n<4;n++){C.length=0;C.push(add(J.pc,qr(qp,at[0])));const seg=[];for(let i=1;i<kn;i++){seg.push(qr(slerp(q[i-1],q[i],.5),sub(at[i],at[i-1])));C.push(add(C[i-1],seg[i-1]))} e=sub(J.sc,add(C[kn-1],qr(qc,sub(S0,at[kn-1]))));
      if(n<3){let v=[0,0,0];seg.forEach((g,i)=>{v=add(v,g,Math.sin((i+.5)/(kn-1)*Math.PI))});let o=cross(v,e).map(x=>x/dot(v,v));const l=len(o);if(l>1e-4){const m=Math.min(l,.07);o=unit(o);for(let i=1;i<kn-1;i++)q[i]=qm(qa(o,m*Math.sin(i/(kn-1)*Math.PI)),q[i])}}}      // the middle of the back bends until the chest arrives where the motion has it
    for(let i=0;i<kn;i++)put(q[i],at[i],add(C[i],e,W[i]));     // whatever is left to reach the neck joint is shared along the spine
    M.miss=len(e);
    for(const s of['F','B']){const o=B.J[s],hip=J['hip'+s],kne=J['knee'+s],sh=J['sh'+s],el=J['elb'+s];
      {const d=unit(sub(kne,hip)),g=unit(sub(J['ank'+s],kne)),x=cross(d,g),l=len(x),y=[Math.cos(J['yaw'+s]*D),Math.sin(J['yaw'+s]*D),0],side=flat(cross(unit(add(y.map(v=>v*.6),J.hf,.4)),Z),d),r=unit(mix(side,x.map(v=>-v/(l||1)),ss(l,.12,.5)));   // a bent knee says which way it faces; a straight one follows the foot
       const a=qm(arc(qr(qp,unit(sub(o.knee,o.hip))),d),qp),b=twist(a,[1,0,0],r,d),k=qm(arc(qr(b,unit(sub(o.ank,o.knee))),g),b);put(a,o.hip,hip);put(b,o.knee,kne);put(k,o.knee,kne);put(slerp(k,twist(k,[1,0,0],cross(y,Z),g),.6),o.ank,J['ank'+s])}
      {const d0=unit(sub(o.elb,o.sh)),e0=unit(sub(o.wr,o.elb)),d=unit(sub(el,sh)),g=unit(sub(J['wr'+s],el)),a=qm(arc(qr(qc,d0),d),qc),n0=unit(cross(d0,e0)),x=cross(d,g),f0=turn(flat(qr(a,n0),d),flat(x,d),d),f=(f0<-2.36?f0+2*Math.PI:f0)*ss(len(x),.06,.4),b=qm(qa(d,f),a),up2=qm(qa(d,f*.45),a),k=qm(arc(qr(b,e0),g),b);     // a throwing arm twists past half a turn, so the count runs from -135 to 225 degrees; the shoulder end takes some of it
      
       put(slerp(qc,a,.3),o.sh,sh);put(up2,o.sh,sh);put(b,o.elb,el);put(k,o.elb,el);put(k,o.wr,J['wr'+s])}
    }
    {const p=[0,-.4,19.4],P=add(J.sc,qr(qc,sub(p,S0))),r=sub(B.neck,p),on=neckAt(J,.5);put(qm(arc(qr(qc,unit(r)),unit(sub(on,P))),qc),p,P)}   // the collar stays round the neck
  }
  function skin(P,N){                             // the first n points of P and N
    for(let v=0;v<n;v++){let a=0,e=0,f=0,g=0,h=0,k=0,l=0,m=0;const o0=b[v*K]*8,x0=Q[o0],y0=Q[o0+1],z0=Q[o0+2],w0=Q[o0+3];
      for(let j=0;j<K;j++){let s=w[v*K+j];if(!s)continue;const o=b[v*K+j]*8;if(Q[o]*x0+Q[o+1]*y0+Q[o+2]*z0+Q[o+3]*w0<0)s=-s;a+=Q[o]*s;e+=Q[o+1]*s;f+=Q[o+2]*s;g+=Q[o+3]*s;h+=Q[o+4]*s;k+=Q[o+5]*s;l+=Q[o+6]*s;m+=Q[o+7]*s}
      const r=1/(a*a+e*e+f*f+g*g),X=p[v*3],Y=p[v*3+1],V=p[v*3+2],tx=e*V-f*Y+g*X,ty=f*X-a*V+g*Y,tz=a*Y-e*X+g*V;
      P[v*3]=X+2*r*(e*tz-f*ty+g*h-m*a+e*l-f*k);P[v*3+1]=Y+2*r*(f*tx-a*tz+g*k-m*e+f*h-a*l);P[v*3+2]=V+2*r*(a*ty-e*tx+g*l-m*f+a*k-e*h);
      }
    cuffs(P);normals(P,N);if(press(P,N))normals(P,N);
  }
  function normals(P,N){
    N.fill(0,0,n*3);
    for(let t=0;t<I.length;t+=3){const a=I[t]*3,e=I[t+1]*3,f=I[t+2]*3,ux=P[e]-P[a],uy=P[e+1]-P[a+1],uz=P[e+2]-P[a+2],vx=P[f]-P[a],vy=P[f+1]-P[a+1],vz=P[f+2]-P[a+2],x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;N[a]+=x;N[a+1]+=y;N[a+2]+=z;N[e]+=x;N[e+1]+=y;N[e+2]+=z;N[f]+=x;N[f+1]+=y;N[f+2]+=z}
    for(let v=0;v<n;v++){const i=v*3,l=1/(Math.hypot(N[i],N[i+1],N[i+2])||1);N[i]*=l;N[i+1]*=l;N[i+2]*=l}
  }
  // the last inches of the forearm turn with the hand and narrow, so the cut end stays inside the glove or cuff when the wrist is bent far
  const ends=[];for(let v=0;v<n;v++)if(kind[v]===5&&u[v]>1.72)ends.push([v,R.p[v*3]<0?'F':'B',ss(u[v],1.72,2.02)]);
  function cuffs(P){const T={};for(const s of['F','B']){const w0=joints['wr'+s],g=unit(sub(w0,joints['elb'+s])),h=unit(sub(joints['hand'+s],w0)),l=len(cross(g,h)),t=l<1e-3?0:Math.atan2(l,dot(g,h));T[s]=[w0,l<1e-3?g:unit(cross(g,h)),Math.min(t,1.6)*.6,ss(t,.5,1.2)]}
    for(const[v,s,f]of ends){const[w0,x,t,far]=T[s],q=qr(qa(x,t*f),[P[v*3]-w0[0],P[v*3+1]-w0[1],P[v*3+2]-w0[2]]),m=1-.18*f*far;for(let j=0;j<3;j++)P[v*3+j]=w0[j]+q[j]*m}}
  // an arm held against the body presses the shirt and the side in: every trunk point under the arm moves straight inward until it clears the arm, at most SQUASH inches, coming and going smoothly
  const arms=['F','B'].map((_,k)=>{const at=[[.3,.55],[.55,.85],[.9,1.1],[1.3,1.7]].map(([lo,hi])=>{let r=0,c=0;for(let v=0;v<n;v++)if((kind[v]===5||kind[v]===2)&&u[v]>=lo&&u[v]<hi&&(R.p[v*3]<0?0:1)===k){const o=B.J[k?'B':'F'],a=u[v]<1?o.sh:o.elb,d=unit(u[v]<1?sub(o.elb,o.sh):sub(o.wr,o.elb)),q=[p[v*3]-a[0],p[v*3+1]-a[1],p[v*3+2]-a[2]],h=dot(q,d);r+=Math.sqrt(Math.max(0,dot(q,q)-h*h));c++}return c?r/c:2});return at}),trunk=[];
  for(let v=0;v<n;v++)if(kind[v]===2&&part[v]===4&&R.p[v*3+2]<18)trunk.push(v);
  let joints;
  function press(P,N){let any=false;const S=[];
    ['F','B'].forEach((s,k)=>{const r=arms[k],J=joints;for(const[a,b,r0,r1,lo]of[[J['sh'+s],J['elb'+s],r[0],(r[1]+r[2])/2,.3],[J['elb'+s],J['wr'+s],r[2],r[3],-.1]]){const d=sub(b,a),L=len(d);S.push([a,d.map(x=>x/L),L,r0,r1,lo])}});
    for(const v of trunk){const i=v*3,ex=-N[i],ey=-N[i+1],ez=-N[i+2];let m=0;
      for(const[a,d,L,r0,r1,lo]of S){const x=P[i]-a[0],y=P[i+1]-a[1],z=P[i+2]-a[2],h=x*d[0]+y*d[1]+z*d[2],t=h/L;if(t<lo||t>1.12||x*x+y*y+z*z>400)continue;const g=ex*d[0]+ey*d[1]+ez*d[2],px=x-d[0]*h,py=y-d[1]*h,pz=z-d[2]*h,qx=ex-d[0]*g,qy=ey-d[1]*g,qz=ez-d[2]*g,rr=r0+(r1-r0)*clamp(t,0,1),A=qx*qx+qy*qy+qz*qz,b2=px*qx+py*qy+pz*qz,C=px*px+py*py+pz*pz-rr*rr,D2=b2*b2-A*C;if(A<.2||D2<=0)continue;
        const q=Math.sqrt(D2),near=(-b2-q)/A;let e=(-b2+q)/A;if(e<=0||near>3)continue;e*=ss(A,.2,.8)*(1-ss(near,0,3))*ss(t,lo,lo+.2)*(1-ss(t,1,1.12));if(e>m)m=e}
      if(m>0){m=m*m/(m+.3);m=SQUASH*Math.tanh(m/SQUASH)*(1-ss(R.p[i+2],10,14))*ss(R.p[i+2],4.8,6.5);P[i]+=ex*m;P[i+1]+=ey*m;P[i+2]+=ez*m;any=true}}
    return any}
  return M;
}
window.LIVE.sculpt={make,tip};
})();
