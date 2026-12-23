// One player as a solid figure: joint places in, a mesh out. No drawing here. Inches, in the motion's own frame (right-handed, front side toward +y, facing +x).
// Limbs and torso are tubes re-shaped every picture; head, hat, hands, glove, bat are stiff parts made once. Sizes follow player/body.py.
(function(){
'use strict';
const D=Math.PI/180, add=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k], sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]], dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
 cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], len=a=>Math.hypot(a[0],a[1],a[2]), unit=a=>{const l=len(a)||1e-9;return[a[0]/l,a[1]/l,a[2]/l]}, mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],
 flatTo=(a,n)=>unit(add(a,n,-dot(a,n))), clamp=(x,a,b)=>Math.min(b,Math.max(a,x)), ss=(t,a,b)=>{const x=clamp((t-a)/(b-a),0,1);return x*x*(3-2*x)}, Z=[0,0,1], face=a=>[Math.cos(a*D),Math.sin(a*D),0];
const interp=(x,X,Y)=>{if(x<=X[0])return Y[0];for(let i=1;i<X.length;i++)if(x<=X[i])return Y[i-1]+(Y[i]-Y[i-1])*(x-X[i-1])/(X[i]-X[i-1]);return Y[Y.length-1]};
const even=(u,R)=>{const x=clamp(u,0,1)*(R.length-1),i=Math.min(R.length-2,Math.floor(x));return R[i]+(R[i+1]-R[i])*(x-i)};

// ---- the motion table: a smooth curve between its rows (the same one export.py checks)
function track(b64,T){
  const s=atob(b64),n=s.length/2,q=new Int16Array(n); for(let i=0;i<n;i++)q[i]=s.charCodeAt(2*i)|s.charCodeAt(2*i+1)<<8;
  const N=T.length,W=n/N,V=Float32Array.from(q),G=new Float32Array(n);
  for(let i=0;i<N;i++)for(let j=0;j<W;j++){const k=i*W+j; if(i===0)G[k]=(V[k+W]-V[k])/(T[1]-T[0]); else if(i===N-1)G[k]=(V[k]-V[k-W])/(T[i]-T[i-1]); else{const a=T[i]-T[i-1],b=T[i+1]-T[i];G[k]=(a*a*V[k+W]+(b*b-a*a)*V[k]-b*b*V[k-W])/(a*b*(a+b))}}
  const o=new Float32Array(W);
  return t=>{t=clamp(t,T[0],T[N-1]);let lo=0,hi=N-1;while(hi-lo>1){const m=(lo+hi)>>1;T[m]<=t?lo=m:hi=m} const h=T[hi]-T[lo],x=(t-T[lo])/h,x2=x*x,x3=x2*x,a=2*x3-3*x2+1,b=(x3-2*x2+x)*h,c=1-a,d=(x3-x2)*h,p=lo*W,r=hi*W; for(let j=0;j<W;j++)o[j]=a*V[p+j]+b*G[p+j]+c*V[r+j]+d*G[r+j]; return o};
}
function joints(row,names,move){
  const J={};let i=0;const v=(k)=>{const r=[row[i]*k,row[i+1]*k,row[i+2]*k];i+=3;return r}; for(const n of names)J[n]=v(.01);
  for(const s of['F','B']){J['foot'+s]=v(.01);J['yaw'+s]=row[i++]/50;J['pit'+s]=row[i++]/50}
  J.look=unit(v(1));J.sl=unit(v(1));J.hl=unit(v(1)); if(move==='swing'){J.knob=v(.01);J.bat=unit(v(1));J.letgo=row[i++]/1e4}else{J.palmB=unit(v(1));J.palmF=unit(v(1))}
  J.up=unit(sub(J.sc,J.pc)); J.neck=unit(sub(J.head,J.sc)); J.sf=unit(cross(J.sl,J.up)); J.hf=unit(cross(J.hl,Z)); return J;
}

// ---- stiff parts: soft unions of balls and bars, cast outward from a middle point
const smin=(a,b,k)=>{const h=clamp(.5+.5*(a-b)/k,0,1);return a*(1-h)+b*h-k*h*(1-h)}, smax=(a,b,k)=>-smin(-a,-b,k);
const ball=(c,r,k)=>[k,p=>(Math.hypot((p[0]-c[0])/r[0],(p[1]-c[1])/r[1],(p[2]-c[2])/r[2])-1)*Math.min(r[0],r[1],r[2])];
const bar=(a,b,R,k)=>{const d=sub(b,a),L2=dot(d,d);return[k,p=>{const u=clamp(dot(sub(p,a),d)/L2,0,1);return len(sub(p,add(a,d,u)))-even(u,R)}]};
const all=S=>p=>{let d=50;for(const[k,f]of S)d=smin(d,f(p),k);return d};
function star(f,c,nu,nv,ax,col,warp=1){      // ax: the axis its poles sit on; warp above 1 puts more detail near the first pole
  const e1=unit(cross(ax,[.31,.52,.79])),e2=cross(ax,e1),P=[],N=[],I=[];
  for(let i=0;i<=nu;i++)for(let j=0;j<nv;j++){const a=Math.PI*Math.pow(Math.min(nu-.02,Math.max(.02,i))/nu,warp),b=2*Math.PI*j/nv,d=add(add([ax[0]*Math.cos(a),ax[1]*Math.cos(a),ax[2]*Math.cos(a)],e1,Math.sin(a)*Math.cos(b)),e2,Math.sin(a)*Math.sin(b)); let lo=0,hi=.1; while(hi<14){const q=f(add(c,d,hi));if(q>0)break;lo=hi;hi+=Math.max(.05,-q*.7)} for(let q=0;q<8;q++){const m=(lo+hi)/2;f(add(c,d,m))>0?hi=m:lo=m} const p=add(c,d,lo),h=.05; P.push(p);N.push(unit([f(add(p,[h,0,0]))-f(add(p,[-h,0,0])),f(add(p,[0,h,0]))-f(add(p,[0,-h,0])),f(add(p,[0,0,h]))-f(add(p,[0,0,-h]))]))}
  for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const k=(j+1)%nv;I.push(i*nv+j,(i+1)*nv+j,(i+1)*nv+k,i*nv+j,(i+1)*nv+k,i*nv+k)} return{P,N,I,C:P.map(()=>col)};
}
function sheet(f,nu,nv,wrap,col,out){         // a surface p=f(u,v); out: a point its outside faces away from
  const P=[],N=[],I=[],e=1e-3; for(let i=0;i<=nu;i++)for(let j=0;j<nv+(wrap?0:1);j++){const u=i/nu,v=j/nv,p=f(u,v),ua=Math.max(0,u-e),ub=Math.min(1,u+e); let n=cross(sub(f(ub,v),f(ua,v)),sub(f(u,wrap||v<1?v+e:v),f(u,wrap||v>0?v-e:v))); n=len(n)<1e-9?unit(sub(p,out)):unit(n); if(dot(n,sub(p,out))<0)n=n.map(x=>-x); P.push(p);N.push(n)}
  const m=nv+(wrap?0:1); for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const k=wrap?(j+1)%nv:j+1;I.push(i*m+j,(i+1)*m+j,(i+1)*m+k,i*m+j,(i+1)*m+k,i*m+k)} return{P,N,I,C:P.map(()=>col)};
}
const join=(...m)=>{const o={P:[],N:[],I:[],C:[]};for(const a of m){const k=o.P.length;o.P.push(...a.P);o.N.push(...a.N);o.C.push(...a.C);for(const i of a.I)o.I.push(i+k)}return o};
const CR=[2.95,3.75,3.45],CC=[0,-.45,1];
function headMesh(L,C){
  const W=1+.05*L.build,two=(f)=>[f(1),f(-1)],s=[ball([0,-.45,1],CR,.6),ball([0,.85,-1.5],[2.42*W,2.5,2.7],1.0),ball([0,2.5,-3.72],[.82*W,.72,.68],.7),
   ...two(q=>bar([q*2.05*W,.05,-2.25],[q*.5,2.5,-3.9],[.52,.5],.7)),...two(q=>ball([q*1.85,1.88,-.7],[.75,.66,.62],1.0)),...two(q=>bar([q*.35,3.12,.86],[q*2.0,2.3,.86],[.30,.34,.26],.42)),
   bar([0,3.12,.5],[0,3.92,-.92],[.24,.27,.33],.32),ball([0,3.92,-1.0],[.36,.36,.33],.16),...two(q=>ball([q*.4,3.62,-1.12],[.27,.36,.26],.14)),ball([0,2.95,-2.1],[1.05,.42,.72],.4),
   ...two(q=>bar([q*.98,2.78,-2.12],[q*.12,3.35,-1.93],[.10,.17],.1)),...two(q=>bar([q*.90,2.80,-2.18],[q*.02,3.31,-2.37],[.12,.21],.1))];
  const hole=[...two(q=>[.36,ball([q*1.2,3.62,.12],[.80,.86,.46],1)[1]]),...two(q=>[.08,ball([q*.19,3.8,-1.36],[.12,.2,.13],1)[1]]),[.08,bar([-.8,3.08,-2.13],[.8,3.08,-2.13],[.03,.07,.03],1)[1]],[.3,ball([0,3.42,-2.86],[.7,.34,.2],1)[1]]];
  const eyes=[...two(q=>ball([q*1.2,2.62,.12],[.5,.5,.5],.05)),...two(q=>bar([q*.74,2.98,.12],[q*1.18,3.14,.36],[.09,.11],.08)),...two(q=>bar([q*1.18,3.14,.36],[q*1.74,2.72,.16],[.11,.09],.08)),...two(q=>bar([q*.76,2.98,.05],[q*1.2,3.06,-.14],[.07,.08],.08)),...two(q=>bar([q*1.2,3.06,-.14],[q*1.7,2.72,.08],[.08,.07],.08))];
  const a=all(s),f=p=>{let d=a(p);for(const[k,h]of hole)d=smax(d,-h(p),k);for(const[k,h]of eyes)d=smin(d,h(p),k);return d};
  const ears=[-1,1].map(q=>{const o=all([ball([q*2.98,-.35,.1],[.22,.62,.78],.3),ball([q*2.95,-.05,-.75],[.2,.36,.42],.3)]),h=ball([q*3.25,-.15,-.05],[.22,.34,.5],1)[1];return star(p=>smax(o(p),-h(p),.12),[q*2.9,-.3,-.2],12,14,[0,0,1],C.skin)}), g=.12+.5*L.hairlen;
  const dome=(gr,top,rim,col,lip,sq=1)=>sheet((u,v)=>{const b=2*Math.PI*v,cx=Math.cos(b),sy=Math.sin(b),r=[CR[0]+gr,CR[1]+gr,CR[2]+gr+top],z=rim(cx,sy),A=Math.acos(clamp((z-1)/r[2],-1,1)),q=u<=.9?u/.9:1,a=A*q,k=u<=.9?1:1-(u-.9)*10*lip;return[CC[0]+r[0]*Math.pow(Math.sin(a),sy>0?1-(1-sq)*sy:1)*cx*k,CC[1]+r[1]*Math.pow(Math.sin(a),sy>0?1-(1-sq)*sy:1)*sy*k,CC[2]+r[2]*Math.cos(a)]},14,32,true,col,[0,-.45,0]);
  const parts=[star(f,[0,.2,-.6],50,46,[0,1,0],C.skin,1.5),...ears,dome(g,0,(x,y)=>1.35-(ss(-y,-.45,.35))*(1.9+1.9*L.hairlen),C.hair,.12)], big=C.helmet;
  parts.push(big?dome(Math.max(.62,g+.22),.25,(x,y)=>{const back=1.3-1.7*ss(-y,.05,.5),ear=x<0?3.6*(1-ss(Math.abs(y+.02),.3,.62)):0;return Math.min(back,1.3-ear)},C.hat,.1):dome(Math.max(.34,g+.14),.0,(x,y)=>1.2-.35*ss(-y,0,1),C.hat,.09,.62));
  const R=3.3,w=big?1:1.12,brim=(sg)=>sheet((u,v)=>{const x=(2*v-1)*R*.97,ye=3.0+2.95*w*Math.sqrt(Math.max(0,1-(x/R)**2)),y0=2.55-.09*x*x,y=y0+(Math.max(ye,y0+.05)-y0)*u;return[x,y,1.5-(big?.06:.115)*x*x-(big?.12:.17)*Math.max(0,y-3)+sg*.11*(1-u*u*u)]},6,12,false,C.brim,[0,4,sg>0?-9:12]); parts.push(brim(1),brim(-1));
  if(big){const guard=o=>sheet((u,v)=>{const k=v*2-1,h=1.15-.35*u;return[-(3.42+o-.62*u*u),.5+2.0*u,-1.0-.55*u+k*(1.2-.35*u)*Math.sqrt(1-.97*Math.pow(u,5))]},8,8,false,C.hat,[0,1,-1.5]);parts.push(guard(.12),guard(-.05))}
  if(L.beard){const g2=.05+.28*L.beard,a2=all([ball([0,.85,-1.5],[2.42+g2,2.5+g2,2.7+g2],1),ball([0,2.5,-3.72],[.82+g2,.72+g2,.68+g2],.7),bar([-2.2,0,-2.2],[-.5,2.55,-3.95],[.62+g2,.5+g2],.6),bar([2.2,0,-2.2],[.5,2.55,-3.95],[.62+g2,.5+g2],.6)]); parts.push(star(p=>Math.max(a2(p),p[2]+1.35+.3*clamp(p[1],0,3)),[0,.9,-2.9],12,20,[0,1,0],C.hair))}
  return join(...parts);
}
const cap=(a,b,r,c)=>star(bar(a,b,r,1)[1],mix(a,b,.5),8,10,unit(sub(b,a)),c), chain=(P,R,c)=>P.slice(1).map((p,i)=>cap(P[i],p,[R[i],R[i+1]],c));
const fist=c=>star(all([ball([-.05,.1,0],[.8,.8,1.5],.3),bar([-.1,-3.2,0],[-.25,-.7,0],[1.02,1.3],.6),...[-1.38,-.48,.42,1.28].map((z,i)=>[.12,p=>Math.hypot(Math.hypot(p[0]*.97,p[1]-.12)-1.02,p[2]-z*(p[1]<-.4?.92:1))-[.45,.49,.49,.44][i]]),bar([.45,-2.2,.9],[1.15,-.7,1.45],[.6,.52],.25),bar([1.15,-.7,1.45],[.75,.35,1.75],[.48,.42],.12)]),[0,0,0],30,30,[0,1,0],c);
const throwHand=c=>join(cap([-.1,-3,0],[-.2,.3,0],[1.0,1.35],c),...[[-1.25,0],[-.42,1],[.42,1],[1.2,0]].flatMap(([z,l])=>chain(l?[[-.3,.4,z],[-.2,1.7,z*.9],[.1,2.9,z*.85],[.95,3.8,z*.8]]:[[-.3,.4,z],[.1,1.5,z*1.1],[.9,2.3,z*1.05],[1.7,2.1,z]],l?[.5,.46,.42,.36]:[.48,.45,.41,.35],c)),...chain([[.2,-2,1],[1.1,-.7,1.6],[1.9,.4,1.4],[2.3,1.2,.8]],[.64,.52,.46,.38],c));
const mitt=(c,lace)=>{const o=[star(ball([-.15,1.3,.4],[1.25,3.1,4.0],1)[1],[-.15,1.3,.4],14,18,[0,1,0],c),cap([-.1,-1.7,-1.9],[-.1,-1.6,2.3],[1.0,1.05],c),cap([.2,-.3,-2.9],[.3,1.2,-3.6],[1.1,1.0],c)];
 for(const z of[-3.15,-1.5,.12,1.7])o.push(...chain([[-.2,1.4,z*.82],[-.25,4.2,z],[.35,6.9,z*1.12],[1.55,8.8,z*1.08]],[.98,.95,.85,.62],c));
 o.push(...chain([[.1,.1,3.0],[.45,2.6,4.9],[1.2,5.2,5.4],[2.0,6.9,5.1]],[1.15,1.08,.95,.62],c)); for(const y of[3.6,4.6,5.6,6.6])o.push(cap([.25+.12*y,y,2.3],[.35+.16*y,y-.3,4.8],[.26,.26],c)); for(const z of[3.1,4.0])o.push(cap([.7,3.2,z],[1.35,7.0,z],[.24,.24],c));
 for(const[a,b]of[[-3.45,-1.7],[-1.7,.1],[.1,1.9]])o.push(cap([.75,7.5,a],[.75,7.5,b],[.13,.13],lace)); o.push(cap([-1.05,-1.2,-1.4],[-1.05,-1.1,1.8],[.14,.14],lace),cap([1.0,7.1,1.9],[1.7,6.9,4.9],[.17,.17],lace),cap([.2,-1.9,-2.3],[-.9,-3.3,-2.9],[.1,.07],lace),cap([1.7,9.0,.2],[2.1,10.0,.6],[.09,.06],lace)); return join(...o)};
const BZ=[0,.05,.35,.6,.9,2,7,9.5,9.6,12,17,21,25,29,32,33,33.4,33.5],BR=[0,.75,.98,.85,.58,.52,.52,.56,.53,.57,.8,1.03,1.24,1.32,1.31,1.16,.76,0];
const batMesh=(wood,grip)=>{const m=sheet((u,v)=>{const x=u*(BZ.length-1),i=Math.min(BZ.length-2,Math.floor(x)),z=BZ[i]+(BZ[i+1]-BZ[i])*(x-i),r=BR[i]+(BR[i+1]-BR[i])*(x-i);return[r*Math.cos(v*2*Math.PI),r*Math.sin(v*2*Math.PI),z]},BZ.length-1,14,true,wood,[0,0,16]);m.N=m.P.map((p,i)=>p[2]<.01?[0,0,-1]:p[2]>33.45?[0,0,1]:unit([p[0],p[1],p[2]>32?(p[2]-32)*.7:0]));m.C=m.P.map(p=>p[2]<9.55?grip:wood);return m};

// ---- the figure
const M=28,TA=[-.30,-.12,0,.12,.22,.45,.7,.88,1.0,1.08,1.14,1.2], ring=q=>Array.from({length:M},(_,j)=>{const a=2*Math.PI*j/M,c=Math.cos(a),s=Math.sin(a),k=2/q;return[Math.sign(c)*Math.abs(c)**k,Math.sign(s)*Math.abs(s)**k]}), ROUND=ring(2),BOX=ring(2.4),SHOE=ring(2.9);
const swell=(B,u,o)=>{for(let j=0;j<M;j++){const a=360*j/M;let s=1;for(const b of B){let d=Math.abs(a-b[2]);if(d>180)d=360-d;const p=(u-b[0])/b[1],q=d/b[3],e=p*p+q*q;if(e<9)s+=b[4]*Math.exp(-e*.5)}o[j]=s}return o};
const side=(B,m)=>m>0?B:B.map(b=>[b[0],b[1],(540-b[2])%360,b[3],b[4]]);
function Figure(L,C,move){
  L=Object.assign({height:74,build:0,belly:0,legs:0,hairlen:.3,beard:0,highsocks:0,sleeves:0},L);
  const b=L.build,g=L.legs+.5*b,head=headMesh(L,C),ballM=star(ball([0,0,0],[1.45,1.45,1.45],1)[1],[0,0,0],8,12,[0,0,1],C.ball), stiff=move==='swing'?{bat:batMesh(C.bat,C.grip),h1:fist(C.glove),h2:fist(C.glove)}:{h1:throwHand(C.skin),h2:mitt(C.mitt,C.lace)};
  let P=null,N=null,n=0,first=true; const col=[],idx=[],rest=[]; const pts=[],nrm=[];
  const put=(x,y,z)=>{if(first)pts.push(x,y,z);else{P[n*3]=x;P[n*3+1]=y;P[n*3+2]=z}}, putN=(k,x,y,z)=>{if(first){nrm[k*3]=x;nrm[k*3+1]=y;nrm[k*3+2]=z}else{N[k*3]=x;N[k*3+1]=y;N[k*3+2]=z}};
  // a tube through rings {c, x, y, f}: middle, the two half-axes, and how much deeper its front half is
  function tube(R,shape,color,part=0){
    const s0=n,k=R.length; for(let i=0;i<k;i++){const r=R[i],c=r.c,x=r.x,y=r.y,f=r.f||0;for(let j=0;j<M;j++){const k=r.s?r.s[j]:1,u=shape[j][0]*k,w=shape[j][1]*(shape[j][1]>0?1+f:1)*k;put(c[0]+x[0]*u+y[0]*w,c[1]+x[1]*u+y[1]*w,c[2]+x[2]*u+y[2]*w);if(first){col.push(color[0],color[1],color[2]);rest.push(u*len(x),w*len(y),r.v||0,part)}n++}}
    const Q=first?pts:P; for(let i=0;i<k;i++){const a=s0+Math.max(0,i-1)*M,d=s0+Math.min(k-1,i+1)*M,c=R[i].c,o=i===0?sub(c,R[1].c):i===k-1?sub(c,R[k-2].c):null; for(let j=0;j<M;j++){const v=s0+i*M+j,p=(a+j)*3,q=(d+j)*3,l=(s0+i*M+(j+M-1)%M)*3,r=(s0+i*M+(j+1)%M)*3; const ux=Q[q]-Q[p],uy=Q[q+1]-Q[p+1],uz=Q[q+2]-Q[p+2],vx=Q[r]-Q[l],vy=Q[r+1]-Q[l+1],vz=Q[r+2]-Q[l+2]; let x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx,m=Math.hypot(x,y,z); if(m<1e-3&&o){x=o[0];y=o[1];z=o[2];m=Math.hypot(x,y,z)||1} const e=(Q[v*3]-c[0])*x+(Q[v*3+1]-c[1])*y+(Q[v*3+2]-c[2])*z;m=(m||1)*(e<0?-1:1);putN(v,x/m,y/m,z/m)}}
    if(first)for(let i=0;i<k-1;i++)for(let j=0;j<M;j++){const q=(j+1)%M,a=s0+i*M;idx.push(a+j,a+M+j,a+M+q,a+j,a+M+q,a+q)}
  }
  function place(m,x,y,z,o,k=1,part=0){ const s0=n,A=m.P,B=m.N; for(let i=0;i<A.length;i++){const p=A[i],q=B[i];put(o[0]+k*(x[0]*p[0]+y[0]*p[1]+z[0]*p[2]),o[1]+k*(x[1]*p[0]+y[1]*p[1]+z[1]*p[2]),o[2]+k*(x[2]*p[0]+y[2]*p[1]+z[2]*p[2]));putN(n,x[0]*q[0]+y[0]*q[1]+z[0]*q[2],x[1]*q[0]+y[1]*q[1]+z[1]*q[2],x[2]*q[0]+y[2]*q[1]+z[2]*q[2]);if(first){col.push(...m.C[i]);rest.push(p[0],p[1],p[2],part)}n++} if(first)for(const i of m.I)idx.push(i+s0) }
  // a limb a-k-e bent round its middle joint. r(u): thickness, u 0..1 to the joint, 1..2 past it; side: an axis it never lines up with; off: pushed toward the back (a calf)
  function limb(a,k,e,r,o){
    const d1=sub(k,a),d2=sub(e,k),L1=len(d1),L2=len(d2),t1=unit(d1),t2=unit(d2),h=Math.min(o.h||2.8,L1*.45,L2*.45),out=sub(t1,t2),kk=add(k,out,(o.push||.3)*h*.5),R=[],end=o.end||2,st=o.start||0; let ref=o.side;
    const go=(c,t,u,s=1)=>{ref=o.fix?flatTo(o.side,t):flatTo(ref,t);const y=cross(t,ref),q=r(u)*s;let m=c;if(o.off){m=add(c,y,o.off(u))}if(o.sag){const h=o.sag(u)*Math.sqrt(Math.max(0,1-t[2]*t[2]));m=add(m,Z,-h)}if(o.lag)m=add(m,o.lag[0],o.lag[1](u));R.push({s:o.fat?swell(o.fat,u,new Float32Array(M)):null,v:u*17,c:m,x:[ref[0]*q*(o.wide||1),ref[1]*q*(o.wide||1),ref[2]*q*(o.wide||1)],y:[y[0]*q*(o.deep?o.deep(u):1),y[1]*q*(o.deep?o.deep(u):1),y[2]*q*(o.deep?o.deep(u):1)]})};
    if(o.cap){go(add(a,t1,-r(0)*.85),t1,0,.02);for(const x of[.95,.8,.55,.27])go(add(a,t1,-r(0)*.85*x),t1,0,Math.sqrt(1-x*x))}
    const c1=1-h/L1,n1=o.n1||5; for(let i=0;i<n1;i++){const u=st+(c1-st)*i/(n1-1);go(add(a,d1,u),t1,u)}
    const p=add(k,t1,-h),q=add(k,t2,h),u2=1+h/L2; for(let i=1;i<6;i++){const x=i/6,w=1-x,c=[0,1,2].map(j=>w*w*p[j]+2*w*x*kk[j]+x*x*q[j]),t=unit(mix(sub(kk,p),sub(q,kk),x));go(c,t,c1+(u2-c1)*x)}
    const n2=o.n2||6; for(let i=0;i<n2;i++){const u=u2+(end-u2)*i/(n2-1);go(add(k,d2,u-1),t2,u)} if(o.hem){const c=add(k,d2,end-1);go(c,t2,end,.97);go(add(c,t2,-.3),t2,end,.8)} return R;
  }
  function torsoAt(J,t,puff){
    const s=sub(J.sc,J.pc),H=len(s),u=J.up,w=ss(t,.1,.85),l0=flatTo(J.hl,u),l1=flatTo(J.sl,u); let an=Math.acos(clamp(dot(l0,l1),-1,1)); if(dot(cross(l0,l1),u)<0)an=-an;
    const m=cross(u,l0),c=Math.cos(an*w),q=Math.sin(an*w),l=[l0[0]*c+m[0]*q,l0[1]*c+m[1]*q,l0[2]*c+m[2]*q],f=cross(l,u);
    const wd=interp(t,TA,[4.6,6.7,7.0,6.75,6.45+.6*b,6.15+.5*b,6.3+.55*b,6.9+.5*b,7.3+.3*b,5.7,3.9,2.7])+puff,dp=interp(t,TA,[3.4,4.8,4.95,4.6,4.5+.4*b,4.6+.35*b,4.95+.4*b,4.6+.35*b,3.8,3.2,2.9,2.6])+puff,be=interp(t,TA,[0,0,.3,1,1.5,1,.2,0,0,0,0,0])*L.belly,cv=-.45*Math.sin(clamp(t,0,1)*Math.PI);
    const lg=ss(t,.26,.32)*(1-ss(t,.45,.8))*(puff>.3&&J.lagS?1:0);return{s:swell(TORSO,t,new Float32Array(M)),v:t*H,c:add(add(add(J.pc,s,t),f,cv),J.lagS||[0,0,0],lg),x:[l[0]*wd,l[1]*wd,l[2]*wd],y:[f[0]*dp,f[1]*dp,f[2]*dp],f:be/dp};
  }
  // where cloth parts of one color meet, move both skins onto one soft surface, so no seam shows. S: the parts as distances; from: the first vertex to look at
  function weld(S,from,k,near){           // near(x,y,z): 0..1, how much this place may be moved
    if(first)return; const m=S.length,p=[0,0,0]; const f=(x,y,z)=>{p[0]=x;p[1]=y;p[2]=z;let d=S[0](p),e=99;for(let i=1;i<m;i++){const q=S[i](p);if(q<d){e=d;d=q}else if(q<e)e=q}weld.gap=e-d;const h=Math.max(0,k-(e-d))/k;return d-h*h*k*.25};
    for(let v=from;v<n;v++){const i=v*3,x=P[i],y=P[i+1],z=P[i+2],q=near(x,y,z);if(q<=0)continue;const d=f(x,y,z); if(weld.gap>k||d<-2.2)continue; const w=q*ss(k-weld.gap,0,k*.35),h=.1; let a=f(x+h,y,z)-d,b=f(x,y+h,z)-d,c=f(x,y,z+h)-d;const l=Math.hypot(a,b,c)||1;a/=l;b/=l;c/=l; const mv=q*d*ss(d,-2.2,-1.2);P[i]-=a*mv;P[i+1]-=b*mv;P[i+2]-=c*mv; const X=N[i]*(1-w)+a*w,Y=N[i+1]*(1-w)+b*w,U=N[i+2]*(1-w)+c*w,L=Math.hypot(X,Y,U)||1;N[i]=X/L;N[i+1]=Y/L;N[i+2]=U/L}
  }
  const rod=(a,b,R)=>{const d=sub(b,a),L=dot(d,d),m=R.length-1;return p=>{const x=p[0]-a[0],y=p[1]-a[1],z=p[2]-a[2],u=clamp((x*d[0]+y*d[1]+z*d[2])/L,0,1),q=u*m,i=Math.min(m-1,q|0);return Math.hypot(x-d[0]*u,y-d[1]*u,z-d[2]*u)-R[i]-(R[i+1]-R[i])*(q-i)}};
  const orb=(c,r)=>p=>Math.hypot(p[0]-c[0],p[1]-c[1],p[2]-c[2])-r;
  function trunk(J,lo,hi,puff){                // the torso as a distance, from rings laid out once a picture
    const K=12,R=[];for(let i=0;i<=K;i++){const q=torsoAt(J,lo+(hi-lo)*i/K,puff),a=len(q.x),b=len(q.y);R.push([q.c,unit(q.x),unit(q.y),a,b,b*(1+q.f)])} const o=J.pc,u=J.up,H=len(sub(J.sc,J.pc));
    return p=>{const t=((p[0]-o[0])*u[0]+(p[1]-o[1])*u[1]+(p[2]-o[2])*u[2])/H,x=clamp((t-lo)/(hi-lo),0,1)*K,i=Math.min(K-1,x|0),w=x-i,A=R[i],B=R[i+1]; const g=(Q)=>{const c=Q[0],X=p[0]-c[0],Y=p[1]-c[1],V=p[2]-c[2],a=Math.abs(X*Q[1][0]+Y*Q[1][1]+V*Q[1][2])/Q[3],e=X*Q[2][0]+Y*Q[2][1]+V*Q[2][2],b=Math.abs(e)/(e>0?Q[5]:Q[4]);return(Math.pow(Math.pow(a,2.4)+Math.pow(b,2.4),1/2.4)-1)*Math.min(Q[3],Q[4])*.95}; return Math.max(g(A)*(1-w)+g(B)*w,(lo-t)*H,(t-hi)*H)};
  }
  const fat=.5+.5*Math.max(-.6,b)+.8*L.belly,TORSO=[[.80,.10,55,24,.085],[.80,.10,125,24,.085],[.66,.05,90,60,-.03],[.80,.25,90,12,-.045],[.86,.13,235,26,.07],[.86,.13,305,26,.07],[.6,.4,270,14,-.08],[.36,.12,90,55,.05*fat],[.25,.07,10,30,.04*fat],[.25,.07,170,30,.04*fat]];
  const tiny=(r,k)=>({s:r.s,v:r.v,c:r.c,x:r.x.map(v=>v*k),y:r.y.map(v=>v*k),f:r.f});
  function blob(c,x,y,z,color,part){ const R=[];for(let i=0;i<=6;i++){const a=Math.PI*i/6,s=Math.max(.01,Math.sin(a));R.push({c:add(c,z,-Math.cos(a)),x:x.map(v=>v*s),y:y.map(v=>v*s)})}tube(R,ROUND,color,part) }
  function build(J,ballAt,was){
    n=0; const trail=k=>{if(!was)return[0,0,0];const d=sub(was[k],J[k]),l=len(d);return d.map(v=>v*1.5/(l+5))}; J.lagS=mix(trail('sc'),trail('pc'),.5); const sl=J.sl,up=J.up;
    // pants
    const hips=[trunk(J,-.2,.27,.27)],legsV=[]; const LEG=[[.45,.24,270,45,.10],[.84,.09,235,28,.07],[.84,.09,305,28,.05],[.52,.22,90,40,.09],[1.0,.06,270,30,.09],[1.13,.06,270,25,-.04],[1.30,.14,65,32,.13],[1.33,.14,125,32,.10],[1.6,.2,270,30,-.03]]; const T=[-.21,-.17,-.12,-.06,0,.07,.14,.2,.25].map(t=>torsoAt(J,t,.27)); tube([tiny(T[0],.02),tiny(T[0],.6),...T],BOX,C.pants,1);
    for(const[s,q]of[['F',1],['B',-1]]){
      const f=unit(add([face(J['yaw'+s])[0]*.6,face(J['yaw'+s])[1]*.6,0],J.hf,.4)),side=unit(cross(f,Z)),hp=J['hip'+s],kn=J['knee'+s],an=J['ank'+s],r0=4.05+.3*g;
      blob(add(add(add(J.pc,J.hl,q*2.9),J.hf,-1.7),Z,-.8),J.hl.map(v=>v*r0),J.hf.map(v=>v*r0),[0,0,r0],C.pants,1);
      const TH=[4.5+.4*g,4.45+.45*g,3.95+.35*g,3.3+.2*g,2.8+.2*g],SH=L.highsocks?[2.85+.2*g,2.95+.2*g,3+.2*g,2.95,2.9]:[2.7+.2*g,2.72+.2*g,2.75+.2*g,2.35+.1*g,2.0,2.05],calf=[.1,-.3,-.45,-.25,0,.1],end=L.highsocks?1.34:2.03;
      hips.push(rod(hp,kn,TH),orb(add(add(add(J.pc,J.hl,q*2.9),J.hf,-1.7),Z,-.8),r0));
      tube(limb(hp,kn,an,u=>u<1?even(u,TH):even((u-1)*(L.highsocks?3:1),SH),{side,fix:1,h:3.4,push:.6,cap:1,end,hem:1,fat:LEG,sag:u=>.55*Math.exp(-(((u-.6)/.3)**2))+.35*Math.exp(-(((u-1.5)/.3)**2)),lag:[trail('knee'+s),u=>.5*ss(u,.3,.8)*(1-ss(u,1.7,2))],n1:9,n2:12,off:u=>u<1?0:-even(u-1,calf)*(dot(cross(unit(sub(an,kn)),side),f)<0?1:-1)}),ROUND,C.pants,s==='F'?2:3);
    }
    {const o=J.pc,u=J.up;weld(hips,0,3.2,(x,y,z)=>{x-=o[0];y-=o[1];z-=o[2];const h=x*u[0]+y*u[1]+z*u[2];return(1-ss(Math.hypot(x,y,z),9,13))*(1-ss(h,2.2,4))})};
    for(const s of['F','B']){
      const f=unit(add([face(J['yaw'+s])[0]*.6,face(J['yaw'+s])[1]*.6,0],J.hf,.4)),side=unit(cross(f,Z)),kn=J['knee'+s],an=J['ank'+s];
      if(L.highsocks)tube(limb(mix(kn,an,.24),mix(kn,an,.55),an,u=>even(u/2,[1.9,2.3,2.15,1.75,1.5,1.55]),{side,fix:1,n1:4,n2:5}),ROUND,C.sock);
      // shoe: a path along the foot that bends at the ball when the heel is up
      const yaw=face(J['yaw'+s]),c=Math.cos(J['pit'+s]*D),w=Math.sin(J['pit'+s]*D),d=[yaw[0]*c,yaw[1]*c,-w],nn=[yaw[0]*w,yaw[1]*w,c],ft=J['foot'+s],gz=move==='pitch'?-Math.max(0,ft[1]-6)/12:0,hi=clamp((ft[2]-gz)/2.5,0,1),d2=unit(mix(yaw,d,hi)),n2=unit(mix(Z,nn,hi)),sd=cross(d,Z),sx=unit(len(sd)<.05?side:sd);
      const X=[[-7.55,.1,1.2],[-7.4,1.05,2.6],[-6.7,1.45,3.7],[-5.4,1.55,4.1],[-4.1,1.5,3.5],[-2.6,1.6,2.75],[-1.2,1.8,2.35],[0,1.92,2.1],[1.2,1.88,1.85],[2.5,1.62,1.5],[3.8,1.05,1.05],[4.1,.08,.65]],on=(x,h)=>x<-.9?add(add(ft,d,x),nn,h):x<.9?add(add(ft,unit(add(d,d2)),x),unit(add(nn,n2)),h):add(add(ft,d2,x),n2,h),nx=x=>x<-.9?nn:x<.9?unit(add(nn,n2)):n2;
      tube(X.map(([x,a,h])=>({v:x,c:on(x,h/2),x:sx.map(v=>v*a),y:nx(x).map(v=>v*h/2)})),ROUND,C.shoe,9); tube(X.map(([x,a],i)=>({c:on(x*1.02+.06,.27),x:sx.map(v=>v*(i%11?a+.09:.01)),y:nx(x).map(v=>v*.3)})),SHOE,C.sole);
    }
    // jersey, belt, neck
    const tops=[trunk(J,.45,1.19,.45)],v0=n; const T2=[.25,.262,.268,.285,.315,.36,.42,.5,.6,.7,.8,.88,.94,.985,1.03,1.07,1.11,1.15,1.19].map((t,i)=>torsoAt(J,t,i?interp(t,[.262,.268,.285,.315,.38,.5,.62,.8],[.3,.85,1.25,1.3,1.05,.75,.5,.42]):.2)); tube([...T2,tiny(T2[T2.length-1],.8)],BOX,C.jersey,4); 
    for(const[s,q]of[['F',1],['B',-1]]){
      const a=J['sh'+s],e=J['elb'+s],w=J['wr'+s],ro=.35*b,out=sl.map(v=>v*q),zz=0;
      const q2=add(mix(a,e,.86),Z,-.5),a0=add(add(a,out,-3),up,-.5),a1=add(a,up,-.95); tops.push(rod(a0,a1,[2.4+ro,2.25+ro]),rod(a1,q2,[2.3+ro,2.6+ro,2.85+ro,3.1+ro])); tube(limb(a0,a1,q2,u=>u<1?even(u,[2.4+ro,2.25+ro]):even(u-1,[2.3+ro,2.6+ro,2.85+ro,3.1+ro]),{side:J.sf,h:2.2,push:.5,cap:1,n1:3,n2:6,hem:1,sag:u=>.55*ss(u,.6,2),lag:[trail('elb'+s),u=>.8*ss(u,1,2)]}),ROUND,C.jersey,s==='F'?5:6);
    }
    {const o=J.pc,u=J.up,H=len(sub(J.sc,J.pc));weld(tops,v0,5.5,(x,y,z)=>ss(((x-o[0])*u[0]+(y-o[1])*u[1]+(z-o[2])*u[2])/H,.5,.64))};
    tube([.185,.19,.196,.258,.266,.27].map((t,i)=>torsoAt(J,t,i%5?(i===1||i===4?.5:.56):.2)),BOX,C.belt,13);
    {const U=[.78,.86,.94,1.0,1.05,1.09,1.12,1.15,1.165].map((t,i)=>torsoAt(J,t,i<8?.12:-.1));tube(U,BOX,C.under)}
    const nb=add(add(J.sc,up,-1),J.sf,-.3),ne=add(add(J.head,J.neck,-1.6),J.look,-.7); {const nx=flatTo(sl,J.neck),ny=cross(nx,J.neck),NK=[[.55,.4,52,16,.05],[.55,.4,128,16,.05],[.62,.12,90,14,.06],[.3,.3,250,40,.06],[.3,.3,290,40,.06]];tube([0,.15,.3,.45,.6,.75,.9,1].map(t=>{const k=interp(t,[0,.25,.5,1],[3.3,2.75,2.5,2.45])+.4*b;return{s:swell(NK,t,new Float32Array(M)),v:t*9,c:mix(nb,ne,t),x:nx.map(v=>v*k*.98),y:ny.map(v=>v*k)}}),ROUND,C.skin,7)}
    for(const s of['F','B']){const a=J['sh'+s],e=J['elb'+s],w=J['wr'+s],ro=.35*b,d1=unit(sub(e,a)),d2=unit(sub(w,e)),fold=Math.acos(clamp(dot(d1,d2),-1,1)),ant=flatTo(add(add(d2,d1,-dot(d1,d2)),flatTo(add(J.sf,up,.4),d1),.12),d1),hinge=cross(ant,d1),lat=dot(hinge,sl)*(s==='F'?1:-1)>0?1:-1,flex=ss(fold,.4,2);
      const mus=side([[.55,.17,90,38,.10+.15*flex],[.40,.20,232,34,.15],[.45,.22,305,34,.12],[.80,.06,270,40,-.05],[1.0,.045,270,24,.20],[1.0,.06,90,40,-.06*(1-flex)],[1.17,.17,20,32,.20],[1.26,.19,165,42,.17],[1.32,.2,262,30,.07],[1.6,.25,215,18,.04],[1.95,.05,195,24,.10]],lat);
      tube(limb(add(a,up,-.8),e,w,u=>u<1?even(u,[1.5+ro,1.95+ro,2.0+ro,1.82+.8*ro,1.6+.6*ro,1.6+.6*ro]):even(u-1,[1.6+.6*ro,1.78+.6*ro,1.74+.5*ro,1.5+.3*ro,1.22,1.08,1.1]),{side:hinge,fix:1,h:1.8,push:.95,cap:1,n1:9,n2:12,fat:mus,wide:1,deep:u=>u<1?1:1-.26*ss(u,1.35,1.95)}),ROUND,L.sleeves?C.under:C.skin,L.sleeves?0:7);const wd=unit(sub(w,e));blob(add(w,wd,.3),[1.22,0,0],[0,1.22,0],[0,0,1.22],move==='swing'?C.glove:C.skin,move==='swing'?0:7);}
    // head and hat
    const y=J.look,z=flatTo(add(J.neck.map(v=>v*.8),Z,.4),y),x=cross(y,z); place(head,x,y,z,J.head,1.02,8);
    // what the hands hold
    if(move==='swing'){
      const B=J.bat,k=unit(cross(B,[.2,.3,.9])); place(stiff.bat,k,cross(B,k),B,J.knob,1,11);
      for(const[s,m]of[['F',stiff.h1],['B',stiff.h2]]){const r=sub(J['hand'+s],J['wr'+s]); let yy=flatTo(r,B),zz=B; if(s==='B'&&J.letgo>0){const y2=unit(r),z2=unit(cross(y2,sl)),k=ss(J.letgo,0,.5);yy=unit(mix(yy,y2,k));zz=flatTo(mix(B,z2,k),yy)} place(m,cross(yy,zz),yy,zz,J['hand'+s],1,14)}
    }else{
      const d=unit(sub(J.handB,J.wrB)),p=flatTo(J.palmB,d); place(stiff.h1,p,d,cross(p,d),J.handB,1,7); const e=unit(sub(J.handF,J.wrF)),pf=flatTo(J.palmF,e); place(stiff.h2,pf,e,cross(pf,e),add(J.handF,e,.6),1,10); if(!ballAt)ballAt=add(add(J.handB,d,2.2),p,1.5);
    }
    place(ballM,[1,0,0],[0,1,0],[0,0,1],ballAt||[0,0,-900]);
    if(first){P=new Float32Array(pts);N=new Float32Array(nrm);first=false;build(J,ballAt,was)}
  }
  return{L,k:L.height/74,build,get pos(){return P},get nrm(){return N},get col(){return new Float32Array(col)},get rest(){return new Float32Array(rest)},get idx(){return new Uint16Array(idx)},get verts(){return n}};
}
window.LIVE.make={Figure,track,joints,unit,add,sub,dot,cross,mix,ss};
})();
