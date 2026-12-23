// The page: draws the figures with the graphics chip (WebGL 2), runs the clock, the camera and the buttons, and counts how fast it goes.
(function(){
'use strict';
const{Figure,track,joints,unit,add,sub,dot,cross}=window.LIVE.make,LV=window.LIVE,$=i=>document.getElementById(i),cv=$('cv');
const gl=cv.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'high-performance'}); if(!gl){$('sorry').hidden=false;return}
// ---- colors (sRGB 0..1). Two flat uniform colors a side; the skin, hair and bat are each player's own
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255),lin=c=>c.map(v=>Math.pow(v,1/2.2)),HX=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,hex(v)]));
const KIT={swing:HX({jersey:'#d9d5ca',pants:'#d9d5ca',hat:'#1d3b2c',brim:'#1d3b2c',belt:'#1b1a19',shoe:'#1d1c1b',sole:'#cfcabd',glove:'#262422',sock:'#1d3b2c',under:'#1d3b2c',trim:'#1d3b2c'}),pitch:HX({jersey:'#989da3',pants:'#989da3',hat:'#1a2540',brim:'#1a2540',belt:'#15171c',shoe:'#191a1e',sole:'#cfd0d2',glove:'#262422',sock:'#1a2540',under:'#1a2540',trim:'#1a2540'})};
const NAMES=Object.keys(LV.players),figs={};
function figure(who,move){
  const id=who+move; if(figs[id])return figs[id]; const p=LV.players[who],L=p.look,C=Object.assign({helmet:move==='swing',skin:lin(L.skin||[.40,.205,.125]),hair:lin(L.hair||[.012,.009,.008]),bat:lin(L.bat||[.62,.38,.17]),grip:hex('#2b2725'),mitt:hex('#8a5230'),ball:hex('#fbf8f0')},KIT[move]);
  const F=Figure(L,C,move),f=figs[id]={F,move,who,flip:(move==='swing'?p.bats:p.throws)==='L'?-1:1,at:track(p[move],LV.moves[move]),hit:p.contact,rel:p.release}; pose(f,0);
  f.vao=gl.createVertexArray();gl.bindVertexArray(f.vao);f.vp=buf(gl.ARRAY_BUFFER,F.pos,gl.DYNAMIC_DRAW);attr(0);f.vn=buf(gl.ARRAY_BUFFER,F.nrm,gl.DYNAMIC_DRAW);attr(1);buf(gl.ARRAY_BUFFER,F.col,gl.STATIC_DRAW);attr(2);buf(gl.ARRAY_BUFFER,F.rest,gl.STATIC_DRAW);attr(3,4);f.trim=C.trim;f.hair=C.hair;f.seed=NAMES.indexOf(who)*7.3+(move==='swing'?0:3.1);const ix=F.idx;buf(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW);f.n=ix.length;gl.bindVertexArray(null);return f;
}
function buf(t,d,u){const b=gl.createBuffer();gl.bindBuffer(t,b);gl.bufferData(t,d,u);return b} function attr(i,k=3){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,k,gl.FLOAT,false,0,0)}
function pose(f,t){                            // the ball: in the hand until release, then about 90 mph; about 90 in to the bat, 100 off it
  let b=null; const k=f.F.k; if(f.move==='swing'){const v=t<0?[-10,-1500,-150]:[-150,1650,560];b=[f.hit[0]+v[0]*t/k,f.hit[1]+1.5+v[1]*t/k,f.hit[2]+1.2+v[2]*t/k];if(b[1]>900)b=[0,0,-900]}else if(t>0){b=[f.rel[0]-15*t/k,f.rel[1]+1580*t/k,f.rel[2]-60*t/k];if(b[1]>900)b=[0,0,-900]}
  f.J=joints(f.at(t),LV.points,f.move); f.F.build(f.J,b);
}
// ---- shaders
const LIGHT=`uniform mat4 VP,SP;uniform vec4 tile;uniform vec3 eye,sun;uniform float K;`;
const prog=(v,f)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const o=gl.createShader(t);gl.shaderSource(o,'#version 300 es\nprecision highp float;precision highp sampler2DShadow;\n'+s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));gl.attachShader(p,o)}gl.linkProgram(p);const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n]=gl.getUniformLocation(p,n)}return{p,u}};
const SHADE=`uniform sampler2DShadow map; in vec3 w; out vec4 o; uniform vec3 eye,sun,back; uniform vec4 tile;uniform mat4 SP;
float lit(vec3 p){vec3 s=(SP*vec4(p,1.)).xyz*.5+.5;if(s.x<.01||s.y<.01||s.x>.99||s.y>.99)return 1.;s.xy=s.xy*tile.z+tile.xy;float a=0.;const float e=1.8/2048.;for(int i=0;i<12;i++){float q=float(i)*2.39996,r=sqrt((float(i)+.5)/12.)*2.;a+=texture(map,vec3(s.xy+vec2(cos(q),sin(q))*r*e,s.z-.0012));}return a/12.;}
vec3 show(vec3 c){c*=.82;c=clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.);return pow(c,vec3(1./2.2));}`;
// creases, dirt and the face are worked out here for every dot, from where it sits on the unmoved cloth: nothing is stored
const NOISE=`float hs(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*f*(f*(f*6.-15.)+10.);vec2 e=vec2(0,1);return mix(mix(mix(hs(i),hs(i+e.yxx),f.x),mix(hs(i+e.xyx),hs(i+e.yyx),f.x),f.y),mix(mix(hs(i+e.xxy),hs(i+e.yxy),f.x),mix(hs(i+e.xyy),hs(i+e.yyy),f.x),f.y),f.z);}`;
const CLOTH=NOISE+`uniform vec4 bend;uniform float seed; // front knee, back knee, twist of the trunk, 
float rd(vec3 p){float n=ns(p)*2.-1.;return 1.-sqrt(n*n+.012);}                       // rounded folds with narrow tops
float fan(vec3 p,vec3 c,float k,float s){vec3 d=p-c;float l=length(d);return rd(d/max(l,.5)*k+vec3(l*.10)+s)*smoothstep(1.6,4.6,l);}   // creases that run out from a pinch: crotch, back of the knee, armpit
float seat(vec3 h){float a=fan(vec3(abs(h.x),h.yz),vec3(0.,1.2,-3.6),3.1,seed);return .34*a*smoothstep(12.,3.,length(h-vec3(0,2,-3.)))+.10*rd(h*vec3(.75,.75,.22)+seed);}
float leg(vec3 r,float b){float k=r.z-17.;vec3 q=vec3(r.x,-r.y,k);float w=exp(-k*k/38.);float a=fan(q,vec3(0.,-2.2,0.),3.,seed+2.)*w*(.2+.65*b);
 float t=k/17.;a+=.24*rd(vec3(r.xy*.42,r.z*.13)+seed+r.x*.05)*(1.-w*b);a+=.22*rd(vec3(r.xy*.22,r.z*.62+r.x*.25)+seed)*smoothstep(.45,.95,t);return a;}
float shirt(vec3 c){float z=c.z+19.5,tw=bend.z;float a=.34*rd(vec3(c.x*.30+z*.20*tw,c.y*.30-z*.16*tw,z*.10)*1.25+seed);a+=.30*rd(vec3(c.xy*.55,z*.13)+seed+4.)*smoothstep(12.5,5.,z);
 vec3 m=vec3(abs(c.x),c.yz);a+=.34*fan(m,vec3(7.0,0.,-4.6),3.,seed+1.)*smoothstep(8.5,1.5,length(m-vec3(7.6,1.,-4.)));return a;}
float slv(vec3 r){return .22*rd(vec3(r.xy*.36,r.z*.16+r.x*.1)+seed+9.)+.14*rd(vec3(r.xy*.3,r.z*.5)+seed);}
float cloth(float part,vec3 r,vec3 h,vec3 c){if(part<.5||part>6.5)return 0.; if(part<3.5){float s=seat(h),w=smoothstep(8.,13.,length(h));return part<1.5?s:mix(s,leg(r,part<2.5?bend.x:bend.y),w);} float s=shirt(c),d=length(vec3(abs(c.x),c.yz)-vec3(9.,0.,-1.));return part<4.5?s:mix(s,slv(r),smoothstep(2.,5.5,abs(c.x)-7.+max(0.,-c.z-2.)+max(0.,abs(c.y)-3.)));}`;
const body=prog(CLOTH+LIGHT+`uniform mat4 hipF,chestF;layout(location=0)in vec3 p;layout(location=1)in vec3 n;layout(location=2)in vec3 c;layout(location=3)in vec4 rest;out vec3 w,N,C,R,H,T;flat out float part;
void main(){part=rest.w;R=rest.xyz;H=(hipF*vec4(p,1.)).xyz;T=(chestF*vec4(p,1.)).xyz;vec3 q=p+n*(cloth(part,R,H,T)-.12)*(part>.5&&part<6.5?.9:0.);w=q*K;N=n;C=pow(c,vec3(2.2));gl_Position=VP*vec4(w,1.);}`,
 CLOTH+SHADE+`in vec3 N,C,R,H,T;flat in float part;uniform vec3 trim,hair;
 float dot2(vec2 p,vec2 c,vec2 r){return length((p-c)/r);}
 void main(){vec3 n=normalize(N),v=normalize(eye-w),c=C;float gloss=.05,pw=22.,fold=0.,ao=1.;
 if(part>.5&&part<6.5){ fold=cloth(part,R,H,T);vec3 sx=dFdx(w),sy=dFdy(w),a=cross(sy,n),b=cross(n,sx);float det=dot(sx,a),hx=cloth(part,R+dFdx(R),H+dFdx(H),T+dFdx(T))-fold,hy=cloth(part,R+dFdy(R),H+dFdy(H),T+dFdy(T))-fold;n=normalize(abs(det)*n-sign(det)*(hx*a+hy*b)*1.9);ao=mix(.66,1.02,smoothstep(.05,.5,fold));gloss=.02;
  vec3 clay=vec3(.30,.155,.075);float g=ns(R*.42+seed)*.55+ns(R*1.3+seed)*.3+ns(R*4.)*.15,d=0.;
  if(part<3.5){float w2=part<1.5?0.:smoothstep(8.,13.,length(H));float kn=smoothstep(6.5,1.,length(vec3(R.x,(R.y+2.2)*.8,(R.z-18.5)*.62)));d=mix(0.,kn*(part>2.5?1.15:.65)+smoothstep(26.,35.,R.z)*.55,w2);float gs=ns(H*.42+seed)*.55+ns(H*1.3+seed)*.3+ns(H*4.)*.15;g=mix(gs,g,w2);d=max(d,(1.-w2)*smoothstep(7.5,2.,length((H-vec3(-5.5,-2.5,-3.))*vec3(1.,1.,.75)))*.95);
   float sm=abs(H.x)-7.;}
  else{g=ns(T*.42+seed)*.55+ns(T*1.3+seed)*.3+ns(T*4.)*.15;d=smoothstep(6.5,1.,length((T-vec3(-3.,4.5,-13.))*vec3(.8,.6,.8)))*.6;
   if(part<4.5&&T.y>0.){float x=abs(T.x),e=fwidth(T.x)+.02;c=mix(c,trim,(1.-smoothstep(.09,.09+e,abs(x-.75)))*.9);float by=mod(T.z+1.6,3.3)-1.65;c*=1.-.45*(1.-smoothstep(.2,.2+e,length(vec2(T.x,by))));}
   if(part>4.5){float e=fwidth(R.z)+.02;c=mix(c,trim,(1.-smoothstep(.22,.22+e,abs(R.z-32.6)))*step(28.,R.z));}}
  float k=clamp(smoothstep(.50,.72,g+d*.42-.12)*min(1.,d*1.6),0.,1.);c=mix(c,mix(clay,c*clay*2.6,.45),k*.8);c*=.94+.12*ns(R*9.)*.5;}
 else if(part>6.5&&part<7.5){c*=.93+.14*ns(R*1.5+seed);gloss=.10;pw=18.;}
 else if(part>7.5&&part<8.5){gloss=length(C-trim)<.02?.22:.09;pw=length(C-trim)<.02?60.:16.; float sk=step(.03,C.r-C.b)*step(1.2,R.y)*step(-4.2,R.z);if(sk>.5){vec2 f=vec2(abs(R.x),R.z);float e=fwidth(R.x)+.05;
   float ey=dot2(f,vec2(1.2,.14),vec2(.50,.17));c=mix(c,c*.45,1.-smoothstep(.8,2.1,ey));c=mix(c,vec3(.34,.31,.28),1.-smoothstep(1.-e,1.+e,ey));c=mix(c,vec3(.018,.012,.01),1.-smoothstep(1.-e*2.,1.+e*2.,dot2(f,vec2(1.17,.16),vec2(.21,.21))));
   float br=dot2(f-vec2(0.,(f.x-1.2)*-.08),vec2(1.22,.92),vec2(.82,.17));c=mix(c,hair,(1.-smoothstep(.75,1.25,br))*.85);
   float mo=abs(R.z+2.12-.05*f.x*f.x);c=mix(c,c*vec3(.78,.55,.52),(1.-smoothstep(.12,.42,mo))*(1.-smoothstep(.75,1.1,f.x)));c=mix(c,c*.35,(1.-smoothstep(.02,.07+e*.5,mo))*(1.-smoothstep(.8,1.,f.x)));
   c=mix(c,mix(c,hair,.22),smoothstep(-1.3,-2.2,R.z)*smoothstep(.45,.65,ns(R*11.)*.4+.45));}}
 else if(part>8.5&&part<9.5){c=mix(c,vec3(.24,.13,.07),smoothstep(.35,.8,ns(w*.9)*.5+.25-n.z*.35)*.5);gloss=.12;}
 else if(part>9.5&&part<10.5){c*=.38+.38*ns(R*vec3(1.1,.35,1.1));gloss=.09;}
 else if(part>10.5){c*=.86+.28*ns(vec3(R.xy*2.4,R.z*.12));gloss=.22;pw=50.;}
 float d=dot(n,sun),l=smoothstep(-.12,1.,d)*lit(w+normalize(N)*.7),h=n.z*.5+.5,r=pow(1.-max(0.,dot(n,v)),4.);
 float gr=smoothstep(-6.,34.,w.z);vec3 a=mix(vec3(.17,.125,.09),vec3(.34,.40,.50),h)*mix(.72,1.,gr);
 vec3 o3=c*(a+vec3(1.30,1.20,1.04)*l)*ao+(c*.35+.012)*r*h*vec3(.7,.8,1.)+pow(max(0.,dot(n,normalize(sun+v))),pw)*gloss*l;o=vec4(show(o3),1.);}`);
const ground=prog(LIGHT+`layout(location=0)in vec3 p;out vec3 w;void main(){w=p;gl_Position=VP*vec4(p,1.);}`,
 NOISE+SHADE+`uniform float mv;float bx(vec2 p,vec2 a,vec2 b){vec2 d=max(a-p,p-b);return max(d.x,d.y);} float ln(float d,float f){return 1.-smoothstep(-f,f,d);}
 void main(){vec2 p=w.xy;float f=fwidth(length(p))*.7+.05,R=mv<.5?length(p-vec2(16.,-4.)):length(p-vec2(0.,24.)),rad=mv<.5?92.:98.;vec3 g=mix(vec3(.060,.125,.040),vec3(.072,.148,.048),smoothstep(-.1,.1,sin(p.x*.0436+.6)));vec3 c;float far=smoothstep(260.,60.,length(eye-w)*.25);float n1=ns(vec3(p*.09,1.)),n2=ns(vec3(p*.5,2.)),n3=ns(vec3(p*2.1,3.)); g*=.72+.35*n1+.30*n2*far+.35*n3*far;vec3 dt=vec3(.40,.215,.115)*(.70+.25*n1+.22*n2+.22*n3*far);R+=(n2-.5)*5.+(n1-.5)*5.;c=mix(dt,g,smoothstep(rad-f-.6,rad+f+.6,R));
 if(mv<.5){float x=18.5,b=max(bx(p,vec2(x-48.,-36.),vec2(x,36.)),-bx(p,vec2(x-45.,-33.),vec2(x-3.,33.)));c=mix(c,vec3(.74,.70,.62),ln(b+(n2-.5)*1.,f+.2)*(.45+.6*n2));vec2 q=p-vec2(33.,9.);float h=max(max(abs(q.x)-8.5,q.y),max(-17.-q.y,(abs(q.x)-q.y-17.)*.7071));c=mix(c,vec3(.86,.85,.82),ln(h,f));}
 else c=mix(c,vec3(.86,.85,.82),ln(bx(p,vec2(-12.,-6.),vec2(12.,0.)),f));
 c*=vec3(.30,.33,.39)+vec3(1.1,1.02,.88)*lit(w+vec3(0,0,.1))*sun.z; float d=length(p-vec2(8.,10.));o=vec4(mix(show(c),back,smoothstep(150.,520.,d)),1.);}`);
const deep=prog(`uniform mat4 VP;uniform float K;layout(location=0)in vec3 p;void main(){gl_Position=VP*vec4(p*K,1.);}`,`out vec4 o;void main(){o=vec4(1.);}`);
// the ground: flat for the batter, a mound that falls an inch a foot for the pitcher
const gv=y=>{const P=[],I=[];y.forEach(([a,z],i)=>{P.push(-700,a,z,700,a,z);if(i)I.push(2*i-2,2*i-1,2*i+1,2*i-2,2*i+1,2*i)});const v=gl.createVertexArray();gl.bindVertexArray(v);buf(gl.ARRAY_BUFFER,new Float32Array(P),gl.STATIC_DRAW);attr(0);buf(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(I),gl.STATIC_DRAW);gl.bindVertexArray(null);return{v,n:I.length}},GR={swing:gv([[-700,0],[700,0]]),pitch:gv([[-700,-10],[-60,-6],[-30,0],[6,0],[84,-6.5],[140,-10],[700,-10]])};
const SZ=2048,tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex);gl.texImage2D(gl.TEXTURE_2D,0,gl.DEPTH_COMPONENT24,SZ,SZ,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL]])gl.texParameteri(gl.TEXTURE_2D,a,b);
const fb=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,tex,0);gl.drawBuffers([gl.NONE]);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
// ---- matrices, column by column
const mul=(a,b)=>{const o=new Float32Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+j]*b[i*4+k];o[i*4+j]=s}return o},
 look=(e,t)=>{const z=unit(sub(e,t)),x=unit(cross(Math.abs(z[2])>.999?[0,1,0]:[0,0,1],z)),y=cross(z,x);return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,e),-dot(y,e),-dot(z,e),1]},
 lens=(f,a,n,r,flip)=>{const q=1/Math.tan(f/2);return[q/a*flip,0,0,0,0,q,0,0,0,0,(r+n)/(n-r),-1,0,0,2*r*n/(n-r),0]},box=(w,n,f)=>[1/w,0,0,0,0,1/w,0,0,0,0,-2/(f-n),0,0,0,-(f+n)/(f-n),1];
const SUN=unit([.62,-.42,.80]),BACK=[.075,.150,.125],FRAME={swing:{t:[4,3,41],w:47,h:52,r:60},pitch:{t:[0,30,34],w:56,h:50,r:78}};
const inv=(x,y,z,o)=>[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,o),-dot(y,o),-dot(z,o),1];
function cloth(f,u){const J=f.J,b=s=>{const a=unit(sub(J['knee'+s],J['hip'+s])),c=unit(sub(J['ank'+s],J['knee'+s]));return Math.min(1,Math.acos(Math.max(-1,Math.min(1,dot(a,c))))/1.5)},U=J.up,fl=(a)=>unit(add(a,U,-dot(a,U))),hx=fl(J.hl),cx=fl(J.sl),tw=Math.asin(Math.max(-1,Math.min(1,dot(cross(hx,cx),U))));
  gl.uniform4f(u.bend,b('F'),b('B'),Math.max(-1,Math.min(1,tw*1.6)),0);gl.uniform1f(u.seed,f.seed);gl.uniform3fv(u.trim,f.trim.map(v=>Math.pow(v,2.2)));gl.uniform3fv(u.hair,f.hair.map(v=>Math.pow(v,2.2)));gl.uniformMatrix4fv(u.hipF,false,inv(hx,cross(hx,U),U,J.pc));gl.uniformMatrix4fv(u.chestF,false,inv(cx,cross(cx,U),U,J.sc))}
// ---- state
const S={show:'one',move:'swing',who:'plain',speed:1,play:true,t:-1.05,yaw:0,tilt:9}; const VIEW={side:[0,9],front:[72,9],behind:[-78,12],top:[-10,80]}; [S.yaw,S.tilt]=VIEW.side; const LAG=.42;
const list=()=>S.show==='one'?[figure(S.who,S.move)]:S.show==='two'?[figure(S.who,'swing'),figure(S.who,'pitch')]:NAMES.map(n=>figure(n,S.move));
const span=()=>S.show==='two'?[-2.9,LAG+.8]:[LV.moves[S.move][0],LV.moves[S.move].at(-1)], own=(f,t)=>S.show==='two'&&f.move==='swing'?t-(S.LAG||LAG):t;
let W=0,H=0; function size(){const r=Math.min(window.devicePixelRatio||1,S.dpr||2),w=Math.round(cv.clientWidth*r),h=Math.round(cv.clientHeight*r);if(w!==W||h!==H){cv.width=W=w;cv.height=H=h}}
function draw(){ if(S.cam)[S.yaw,S.tilt]=S.cam;
  size(); const F=list(),n=F.length,cols=n===1?1:n===2?(W>H*1.1?2:1):(W>H*2.4?4:2),rows=Math.ceil(n/cols),vw=W/cols,vh=H/rows;
  for(const f of F){pose(f,own(f,S.t));gl.bindBuffer(gl.ARRAY_BUFFER,f.vp);gl.bufferSubData(gl.ARRAY_BUFFER,0,f.F.pos);gl.bindBuffer(gl.ARRAY_BUFFER,f.vn);gl.bufferSubData(gl.ARRAY_BUFFER,0,f.F.nrm)}
  gl.enable(gl.DEPTH_TEST); gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,SZ,SZ);gl.disable(gl.SCISSOR_TEST);gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(deep.p);
  F.forEach((f,i)=>{const q=FRAME[f.move];f.sp=mul(box(q.r,10,400),look(add(q.t,SUN,200),q.t));gl.viewport((i%2)*SZ/2,(i>>1)*SZ/2,SZ/2,SZ/2);gl.uniformMatrix4fv(deep.u.VP,false,f.sp);gl.uniform1f(deep.u.K,f.F.k);gl.bindVertexArray(f.vao);gl.drawElements(gl.TRIANGLES,f.n,gl.UNSIGNED_SHORT,0)});
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,W,H);gl.clearColor(...BACK,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.SCISSOR_TEST);
  F.forEach((f,i)=>{
    const x=Math.round((i%cols)*vw),y=Math.round((rows-1-Math.floor(i/cols))*vh),w=Math.round(vw),h=Math.round(vh);gl.viewport(x,y,w,h);gl.scissor(x,y,w,h);
    const q=FRAME[f.move],fov=.34/(S.zoom||1),q0=0,a=w/h,ya=S.yaw*Math.PI/180,ti=S.tilt*Math.PI/180,sd=Math.abs(Math.cos(ya)),qw=q.w*(f.move==='pitch'?.72+.28*sd:1),dist=Math.max(q.h,qw/a)/Math.tan(.17),e=add(q.t,[Math.cos(ya)*Math.cos(ti),Math.sin(ya)*Math.cos(ti),Math.sin(ti)],dist),VP=mul(lens(fov,a,dist*.3,dist+900,f.flip),look(e,S.aim||q.t)),tile=[(i%2)/2,(i>>1)/2,.5,0];
    for(const[P,vao,cnt,m]of[[ground,GR[f.move].v,GR[f.move].n,0],[body,f.vao,f.n,1]]){gl.useProgram(P.p);const u=P.u;gl.uniformMatrix4fv(u.VP,false,VP);gl.uniformMatrix4fv(u.SP,false,f.sp);gl.uniform4fv(u.tile,tile);gl.uniform3fv(u.eye,e);gl.uniform3fv(u.sun,SUN);if(m){gl.uniform1f(u.K,f.F.k);cloth(f,u)}else{gl.uniform1f(u.mv,f.move==='swing'?0:1);gl.uniform3fv(u.back,BACK)}gl.bindVertexArray(vao);gl.drawElements(gl.TRIANGLES,cnt,gl.UNSIGNED_SHORT,0)}
  }); gl.bindVertexArray(null);
  const names=n===4?NAMES:n===2?['Batter','Pitcher']:[],lb=$('labels'); const key=names.join()+cols; if(lb.dataset.k!==key){lb.dataset.k=key;lb.style.gridTemplateColumns=`repeat(${cols},1fr)`;lb.replaceChildren(...names.map(s=>{const d=document.createElement('span');d.textContent=s;return d}))}
}
// ---- the clock and the counter
let last=0,hold=0,acc={n:0,ms:0,gap:0,t0:0};
function tick(now){
  const dt=Math.min(.1,(now-last)/1000||0),gap=now-last;last=now; const[a,b]=span();
  if(S.play){if(S.t>=b){hold+=dt;if(hold>.7){S.t=a;hold=0}}else S.t=Math.min(b,S.t+dt*S.speed);stamp()}
  const t0=performance.now();draw();const ms=performance.now()-t0;acc.n++;acc.ms+=ms;acc.gap=Math.max(acc.gap,gap); if(!acc.t0||now-acc.t0>2500){acc={n:0,ms:0,gap:0,t0:now}}
  else if(now-acc.t0>1000){S.stat={fps:acc.n*1000/(now-acc.t0),ms:acc.ms/acc.n,gap:acc.gap};$('fps').textContent=Math.round(S.stat.fps);$('ms').textContent=S.stat.ms.toFixed(1);$('gap').textContent=Math.round(S.stat.gap);acc={n:0,ms:0,gap:0,t0:now}}
  requestAnimationFrame(tick);
}
const stamp=()=>{const[a,b]=span(),z=S.show==='two'||S.move==='pitch'?'release':'contact',m=Math.round(S.t*1000);$('bar').value=Math.round((S.t-a)/(b-a)*1000);$('when').textContent=m===0?z:Math.abs(m)+' ms '+(m<0?'before ':'after ')+z};
// ---- buttons
function set(k,v){S[k]=v;if(k==='show'||k==='move'){S.t=span()[0];hold=0}if(k==='view')[S.yaw,S.tilt]=VIEW[v];paint();stamp()}
function paint(){for(const b of document.querySelectorAll('[data-k]')){const k=b.dataset.k;b.setAttribute('aria-pressed',String(String(S[k])===b.dataset.v));b.disabled=(k==='move'&&S.show==='two')||(k==='who'&&S.show==='four')}$('play').textContent=S.play?'Pause':'Play'}
for(const b of document.querySelectorAll('[data-k]'))b.onclick=()=>set(b.dataset.k,b.dataset.k==='speed'?+b.dataset.v:b.dataset.v);
const step=d=>{S.play=false;const[a,b]=span();S.t=Math.max(a,Math.min(b,(Math.round(S.t*60)+d)/60));paint();stamp()};
$('play').onclick=()=>{S.play=!S.play;paint()};$('prev').onclick=()=>step(-1);$('next').onclick=()=>step(1);$('bar').oninput=e=>{S.play=false;const[a,b]=span();S.t=a+(b-a)*e.target.value/1000;paint();stamp()};
let drag=null;cv.onpointerdown=e=>{drag=[e.clientX,e.clientY];cv.setPointerCapture(e.pointerId)};cv.onpointermove=e=>{if(!drag)return;const f=list(),s=f.length===1?f[0].flip:1;S.yaw-=(e.clientX-drag[0])*.5*s;S.tilt=Math.max(1,Math.min(88,S.tilt+(e.clientY-drag[1])*.35));drag=[e.clientX,e.clientY];S.view='';paint()};cv.onpointerup=cv.onpointercancel=()=>drag=null;
addEventListener('keydown',e=>{if(e.target.tagName==='INPUT')return;if(e.key===' '&&e.target.tagName!=='BUTTON'){e.preventDefault();$('play').click()}if(e.key==='ArrowLeft')step(-1);if(e.key==='ArrowRight')step(1)});
document.addEventListener('visibilitychange',()=>{acc.t0=0;last=performance.now()});
S.view='side';paint();stamp();LV.S=S;LV.draw=draw;LV.gl=gl;LV.list=list;LV.stats=()=>list().map(f=>[f.F.verts,f.n/3]);requestAnimationFrame(tick);
})();
