// The page: draws the figures with the graphics chip (WebGL 2), runs the clock, the camera and the buttons, and counts how fast it goes.
(function(){
'use strict';
const{Figure,track,joints,unit,add,sub,dot,cross}=window.LIVE.make,LV=window.LIVE,$=i=>document.getElementById(i),cv=$('cv');
const gl=cv.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'high-performance'}); if(!gl){$('sorry').hidden=false;return}
// ---- colors (sRGB 0..1). Two flat uniform colors a side; the skin, hair and bat are each player's own
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255),lin=c=>c.map(v=>Math.pow(v,1/2.2)),HX=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,hex(v)]));
const KIT={swing:HX({jersey:'#d9d5ca',pants:'#d9d5ca',hat:'#1d3b2c',brim:'#1d3b2c',belt:'#1b1a19',shoe:'#1d1c1b',sole:'#cfcabc',glove:'#262422',sock:'#1d3b2c',under:'#1d3b2c',trim:'#1d3b2c'}),pitch:HX({jersey:'#989da3',pants:'#989da3',hat:'#1a2540',brim:'#1a2540',belt:'#15171c',shoe:'#191a1e',sole:'#c9c8c2',glove:'#262422',sock:'#1a2540',under:'#1a2540',trim:'#1a2540'})};
// each invented player's face: dials over the one sculpted head (face.py names them; 0 is the plain head, 1 a clear change)
const FACES={plain:{square:.45,hollow:.45,jaw:.25,brow:.12},slugger:{a:.6,fat:.55,chin:.35,square:.4,noseW:.4,brow:.15},sparkplug:{a:-.8,b:-.8,oval:.35,hump:.35,cheek:.3,noseL:.2,brow:.1},kicker:{a:.45,b:.2,long:.45,cheek:.55,hollow:.8,noseW:-.3,brow:.12}},EYES={plain:[.075,.038,.018],slugger:[.045,.022,.011],sparkplug:[.10,.15,.13],kicker:[.05,.026,.012]};
// each player's build: dials over the one sculpted body (body.py names them; 0 is the plain one). hips and shoulders are set so a standing player is as wide as measured men of that height and weight, plus .3 in of cloth
const BUILD={plain:{neck:2.46,hips:.09,shoulders:-.33,thighs:-.83},slugger:{neck:2.54,big:.8,belly:.7,hips:.16,shoulders:-1.16,thighs:-1.73},sparkplug:{neck:2.63,legs:.2,hips:.26,shoulders:.44,thighs:-.9},kicker:{neck:2.39,thin:.6,hips:-.07,shoulders:-.99,thighs:-.45}};
const NAMES=Object.keys(LV.players).filter(k=>!LV.players[k].of),figs={};
function figure(who,move){
  const id=who+move+S.body; if(figs[id])return figs[id]; const p=LV.players[who],as=p.of||who,L=Object.assign({face:FACES[as]},p.look),C=Object.assign({helmet:move==='swing',skin:lin(L.skin||[.40,.205,.125]),hair:lin(L.hair||[.012,.009,.008]),bat:lin(L.bat||[.62,.38,.17]),grip:hex('#2b2725'),mitt:hex('#4a3222'),lace:hex('#c79a5e'),ball:hex('#fbf8f0')},KIT[move]);
  if(S.body==='new'||S.body==='grey')L.sculpt=BUILD[as]; if(S.body==='old'||S.body==='grey'){L.plain=1;for(const k of['jersey','pants','belt','under'])C[k]=hex('#a3a6aa')}   // 'old' and 'grey': the first body and the sculpted one in plain grey, to judge the shape
  const F=Figure(L,C,move),f=figs[id]={F,move,who,flip:(move==='swing'?p.bats:p.throws)==='L'?-1:1,at:track(p[move],LV.moves[move]),hit:p.contact,rel:p.release}; pose(f,0);
  f.vao=gl.createVertexArray();gl.bindVertexArray(f.vao);f.vp=buf(gl.ARRAY_BUFFER,F.pos,gl.DYNAMIC_DRAW);attr(0);f.vn=buf(gl.ARRAY_BUFFER,F.nrm,gl.DYNAMIC_DRAW);attr(1);buf(gl.ARRAY_BUFFER,F.col,gl.STATIC_DRAW);attr(2);buf(gl.ARRAY_BUFFER,F.rest,gl.STATIC_DRAW);attr(3,4);buf(gl.ARRAY_BUFFER,F.sewn,gl.STATIC_DRAW);attr(5);f.trim=C.trim;f.pants=C.pants;f.soil=[[0,0,.95,0],[0,.9,0,0],[0,0,0,0],[.9,0,0,0]][(NAMES.indexOf(as)+(move==='swing'?0:2))%4];f.hair=C.hair;f.skin=C.skin;f.beard=F.L.beard;f.eye=EYES[as]||EYES.plain;f.seed=NAMES.indexOf(as)*7.3+(move==='swing'?0:3.1);const ix=F.idx;buf(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW);f.n=ix.length;const h=F.hard,A=a=>new Float32Array(a);f.hao=gl.createVertexArray();gl.bindVertexArray(f.hao);[h.P,h.N,h.C,h.R,h.B].forEach((a,i)=>{buf(gl.ARRAY_BUFFER,A(a),gl.STATIC_DRAW);attr(i,[3,3,3,4,1][i])});buf(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(h.I),gl.STATIC_DRAW);f.hn=h.I.length;gl.bindVertexArray(null);return f;
}
const drawFig=(f,u)=>{gl.uniformMatrix4fv(u['B[0]'],false,f.F.mats);gl.uniform3fv(u.tuck,f.F.tuck);gl.bindVertexArray(f.vao);gl.vertexAttrib1f(4,0);gl.drawElements(gl.TRIANGLES,f.n,gl.UNSIGNED_SHORT,0);gl.bindVertexArray(f.hao);gl.drawElements(gl.TRIANGLES,f.hn,gl.UNSIGNED_SHORT,0)};
function buf(t,d,u){const b=gl.createBuffer();gl.bindBuffer(t,b);gl.bufferData(t,d,u);return b} function attr(i,k=3){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,k,gl.FLOAT,false,0,0)}
function pose(f,t){                            // the ball: in the hand until release, then about 90 mph; about 90 in to the bat, 100 off it
  let b=null; const k=f.F.k; if(f.move==='swing'){const v=t<0?[-10,-1500,-150]:[-150,1650,560];b=[f.hit[0]+v[0]*t/k,f.hit[1]+1.5+v[1]*t/k,f.hit[2]+1.2+v[2]*t/k];if(b[1]>900)b=[0,0,-900]}else if(t>0){b=[f.rel[0]-15*t/k,f.rel[1]+1580*t/k,f.rel[2]-60*t/k];if(b[1]>900)b=[0,0,-900]}
  const was=joints(f.at(t-.045),LV.points,f.move);f.J=S.stand||joints(f.at(t),LV.points,f.move);f.F.build(f.J,b,was,window.LIVE.sculpt.tip(f.J,f.move,t));
}
// ---- shaders
const LIGHT=`uniform mat4 VP,SP;uniform vec4 tile;uniform vec3 eye,sun;uniform float K;`;
const prog=(v,f)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const o=gl.createShader(t);gl.shaderSource(o,'#version 300 es\nprecision highp float;precision highp sampler2DShadow;\n'+s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));gl.attachShader(p,o)}gl.linkProgram(p);const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n]=gl.getUniformLocation(p,n)}return{p,u}};
const SHADE=`uniform sampler2DShadow map; in vec3 w; out vec4 o; uniform vec3 eye,sun,back; uniform vec4 tile;uniform mat4 SP;
float lit(vec3 p){vec3 s=(SP*vec4(p,1.)).xyz*.5+.5;if(s.x<.01||s.y<.01||s.x>.99||s.y>.99)return 1.;s.xy=s.xy*tile.z+tile.xy;float a=0.;const float e=1.8/2048.;for(int i=0;i<12;i++){float q=float(i)*2.39996,r=sqrt((float(i)+.5)/12.)*2.;a+=texture(map,vec3(s.xy+vec2(cos(q),sin(q))*r*e,s.z-.0012));}return a/12.;}
vec3 show(vec3 c){c*=.62*(1.+.05*(fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))-.5));c=clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.);return pow(c,vec3(1./2.2));}`;
// creases, dirt and the face are worked out here for every dot, from where it sits on the unmoved cloth: nothing is stored
const NOISE=`float hs(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*f*(f*(f*6.-15.)+10.);vec2 e=vec2(0,1);return mix(mix(mix(hs(i),hs(i+e.yxx),f.x),mix(hs(i+e.xyx),hs(i+e.yyx),f.x),f.y),mix(mix(hs(i+e.xxy),hs(i+e.yxy),f.x),mix(hs(i+e.xyy),hs(i+e.yyy),f.x),f.y),f.z);}`;
const SHADY=`uniform vec4 ca[13],cb[13];float dark(vec3 p,vec3 n){float o=1.;for(int i=0;i<13;i++){vec3 a=ca[i].xyz,d=cb[i].xyz-a,c=a+d*clamp(dot(p-a,d)/dot(d,d),0.,1.)-p;float r=ca[i].w,l=max(length(c),r*.8);o*=1.-.85*clamp(dot(n,c)/l+.12,0.,1.)*pow(r/l,1.7);}return o;}`;
const CLOTH=NOISE+`uniform vec4 bend;uniform float seed; // front knee, back knee, twist of the trunk, 
float h1(float i,float s){return fract(sin(i*12.9898+s*78.233)*43758.5453);}
// one set of folds running out from a pinch: a the direction 0..1, l how far out, n how many could be there (about half are), L how long
float ray(float a,float l,float n,float s,float L){float k=(a+.012*sin(l*.55+s))*n,i=floor(k),j=mod(i,n),f=k-i-.5-(h1(j,s)-.5)*.35,w=.13+.10*h1(j,s+3.),e=L*(.45+.55*h1(j,s+5.));return step(.45,h1(j,s+7.))*(1.-smoothstep(.3,.5,abs(k-i-.5)))*exp(-f*f/(w*w))*smoothstep(.8,2.6,l)*(1.-smoothstep(e*.35,e,l));}
float row(float x,float s,float w,float n){float i=floor(x),f=x-i;i=mod(i,n);float g=1.-smoothstep(.3,.5,abs(f-.5));f-=.5+(h1(i,s)-.5)*.3;return step(.4,h1(i,s+7.))*g*exp(-f*f/(w*w));}      // folds side by side
const float PI2=6.2832;
float seat(vec3 h){vec2 e=vec2(h.x,h.z+6.);float a=atan(e.x,e.y)/PI2+.5,l=length(e),f=smoothstep(-1.5,1.5,h.y);return ray(a,l,13.,seed,14.)*mix(.20,.36,f)*smoothstep(2.,5.5,l)+.07*ns(h*.3+seed);}
float leg(vec3 r,float b){float k=r.z-17.,t=k/17.,an=atan(r.x,r.y);vec2 e=vec2(an*2.7,k);float a=ray(atan(e.y,e.x)/PI2+.5,length(e),11.,seed+2.,10.)*(.12+.55*b)*(1.-smoothstep(5.8,8.2,abs(e.x)));
 a+=.12*row(an/PI2*5.+.04*r.z+9.,seed+4.,.24,5.)*smoothstep(.1,.45,t)*(1.-b*.6)*(1.-smoothstep(.8,1.,t));a+=.17*row((r.z+1.1*sin(an+seed))/1.9,seed+6.,.26,97.)*smoothstep(.68,.9,t);return a+.06*ns(r*.3+seed);}
float shirt(vec3 c){float z=c.z+14.3,tw=bend.z,an=atan(c.x,c.y)/PI2+.5;vec2 e=vec2(abs(c.x)-6.4,c.z+4.4);float s2=c.x>0.?0.:21.;float a=.33*ray(atan(e.x,-e.y)/PI2+.5,length(e),12.,seed+1.+s2+(c.y>0.?0.:5.),11.)*smoothstep(0.,2.5,abs(c.x));
 float i=floor(an*19.),hi=2.5+5.*h1(i,seed+8.);a+=.31*row(an*19.,seed+4.,.27,19.)*(1.-smoothstep(hi*.3,hi,z))*smoothstep(-.4,.6,z);
 a+=.26*abs(tw)*row((c.x*.75+c.z*.62*sign(tw)+1.2*sin(c.z*.25))/3.3+20.,seed+9.,.22,97.)*smoothstep(2.,-3.,c.z)*smoothstep(0.,4.,z);return a+.12*ns(c*.24+seed);}
float slv(vec3 r){float an=atan(r.x,r.y)/PI2+.5;return .17*row(an*6.+.03*r.z,seed+11.,.25,6.)*smoothstep(12.,24.,r.z)+.10*row((r.z+1.4*sin(an*PI2+seed))/3.1,seed+12.,.24,97.)+.05*ns(r*.3);}
float cloth(float part,vec3 r,vec3 h,vec3 c){if(part<.5||part>6.5)return 0.; if(part<3.5){float s=seat(h),w=smoothstep(8.,13.,length(h));return part<1.5?s:mix(s,leg(r,part<2.5?bend.x:bend.y),w);} float s=shirt(c);return part<4.5?s:mix(s,slv(r),smoothstep(2.,5.5,abs(c.x)-7.+max(0.,-c.z-2.)+max(0.,abs(c.y)-3.)));}`;
const BONE=`layout(location=4)in float bone;uniform mat4 B[8];uniform vec3 tuck;
vec3 at(vec3 p,vec4 rest){vec3 q=(B[int(bone+.5)]*vec4(p,1.)).xyz;if(rest.w>14.5)q+=tuck*smoothstep(2.4,5.3,-rest.z)*(1.-smoothstep(.2,1.6,rest.y)*(1.-smoothstep(4.4,5.,-rest.z)))*step(rest.z,-2.4)*step(rest.y,1.6);return q;}
`;
const body=prog(CLOTH+SHADY+LIGHT+BONE+`uniform mat4 hipF,chestF;layout(location=0)in vec3 p0;layout(location=1)in vec3 n0;layout(location=2)in vec3 c;layout(location=3)in vec4 rest;layout(location=5)in vec3 sewn;out vec3 w,N,C,R,H,T;flat out float sc;out float occ;flat out float part;
void main(){vec3 p=at(p0,rest),n=bone<.5?n0:normalize(mat3(B[int(bone+.5)])*n0);part=rest.w;R=rest.xyz;H=(hipF*vec4(p,1.)).xyz;T=(chestF*vec4(p,1.)).xyz;sc=0.;if(bone<.5&&sewn.x<900.){sc=1.;H=vec3(-sewn.x,sewn.yz);T=vec3(-sewn.x,sewn.y,sewn.z-18.6);}vec3 q=p+n*(cloth(part,R,H,T)-.05)*(part>.5&&part<6.5?.9:0.)*(sc>.5&&part>3.5?smoothstep(-13.2,-11.8,T.z):1.);w=q*K;N=n;occ=dark(p,n);C=part>14.5?c:pow(c,vec3(2.2));gl_Position=VP*vec4(w,1.);}`,
 CLOTH+SHADE+`in vec3 N,C,R,H,T;in float occ;flat in float part,sc;uniform vec3 trim,hair,pants,skinC,eyeC;uniform float beard;const float EX=1.15,EY=2.55,EZ=.10;uniform vec4 soil;uniform float mvh;
 float dot2(vec2 p,vec2 c,vec2 r){return length((p-c)/r);}
 void main(){vec3 n=normalize(N),v=normalize(eye-w),c=C;float C2=0.,furry=0.,gloss=.05,pw=22.,fold=0.,ao=1.;
 if(part>.5&&part<6.5){ fold=cloth(part,R,H,T);vec3 sx=dFdx(w),sy=dFdy(w),a=cross(sy,n),b=cross(n,sx);float det=dot(sx,a),hx=cloth(part,R+dFdx(R),H+dFdx(H),T+dFdx(T))-fold,hy=cloth(part,R+dFdy(R),H+dFdy(H),T+dFdy(T))-fold;n=normalize(abs(det)*n-sign(det)*(hx*a+hy*b)*1.35);n=normalize(mix(normalize(N),n,smoothstep(.02,.35,dot(normalize(N),v))));ao=1.;gloss=.02;
  vec3 clay=vec3(.30,.155,.075);float g=ns(R*.42+seed)*.55+ns(R*1.3+seed)*.3+ns(R*4.)*.15,d=0.;
  if(part<3.5){float w2=part<1.5?0.:smoothstep(8.,13.,length(H));float kn=smoothstep(6.5,1.,length(vec3(R.x,(R.y+2.2)*.8,(R.z-18.5)*.62)));d=mix(0.,kn*(part>2.5?soil.y:soil.x),w2);float gs=ns(H*.42+seed)*.55+ns(H*1.3+seed)*.3+ns(H*4.)*.15;g=mix(gs,g,w2);d=max(d,(1.-w2)*smoothstep(7.5,2.,length((H-vec3(-5.5,-2.5,-3.))*vec3(1.,1.,.5)))*soil.z);
   float so=part<2.5?-R.x:R.x,l1=abs(R.y+.1),l2=abs(H.y+.1),pl=sc>.5?(so>0.?l1:9.):w2>.5?(so>0.?l1:9.):l2,pe=min(fwidth(pl),.12)+.02;if(pl<3.)c=mix(c,trim,1.-smoothstep(.13,.13+pe,pl));}
  else{g=ns(T*.42+seed)*.55+ns(T*1.3+seed)*.3+ns(T*4.)*.15;d=smoothstep(6.5,1.,length((T-vec3(-3.,4.5,-13.))*vec3(.8,.6,.8)))*soil.w;
   if(part<4.5&&dot(normalize(N),v)<-.02&&T.z>-7.)c=trim*.45;if(part<4.5){float cy=sc>.5?23.2+T.z+18.6+.42*(T.y-1.2)-(.15+.35*smoothstep(-.5,1.5,T.y))*sqrt(T.x*T.x+.3)-21.7:R.z,cz=smoothstep(22.75,22.75+fwidth(cy),cy);c=mix(c,trim,cz);}if(T.y>0.&&abs(T.x)<4.5&&(part<4.5||abs(T.x)<3.)){float x=abs(T.x),e=fwidth(T.x)+.02,vv=x-(T.z-.7)*.46;if(vv<0.)discard;c=mix(c,trim,(1.-smoothstep(.24,.24+e,vv))*step(.4,T.z));c=mix(c,trim,(1.-smoothstep(.07,.07+e,abs(x-.75)))*.85*step(T.z,.6));float by=mod(T.z+1.6,3.3)-1.65;if(T.z<-.6)c*=1.-.45*(1.-smoothstep(.2,.2+e,length(vec2(T.x,by))));}
   if(part>4.5){float e=fwidth(R.z)+.02;c=mix(c,trim,(1.-smoothstep(.22,.22+e,abs(R.z-32.6)))*step(28.,R.z));}}
  float k=smoothstep(.35,1.05,d*(.45+1.1*g));c=mix(c,mix(clay,c*clay*2.6,.6),k*.62);c*=.94+.12*ns(R*9.)*.5;}
 else if(part>6.5&&part<7.5){c*=.93+.14*ns(R*1.5+seed);gloss=.10;pw=18.;}
 else if(part>7.5&&part<8.5){gloss=length(C-trim)<.02?.22:.09;pw=length(C-trim)<.02?60.:16.;}
 else if(part>8.5&&part<9.5){c=mix(c,vec3(.24,.13,.07),smoothstep(.35,.8,ns(w*.9)*.5+.25-n.z*.35)*.5);gloss=.10;if(R.y>0.&&R.z<-.6&&R.z>-4.4){float e=fwidth(R.z)+.03,la=abs(fract(R.z/.72+abs(R.x)*.25)-.5);c=mix(c,vec3(.55,.54,.50),(1.-smoothstep(.13,.13+e,la))*(1.-smoothstep(.62,.72,abs(R.x))));}}
 else if(part>9.5&&part<10.5){c*=.75+.5*ns(R*vec3(1.6,.5,1.6));gloss=.10;pw=26.;}
 else if(part>10.5){c*=.86+.28*ns(vec3(R.xy*2.4,R.z*.12));gloss=.22;pw=50.;}
 if(part>12.5&&part<13.5){float an=abs(atan(R.x,R.y));float lp=min(min(abs(an-.45),abs(an-1.15)),min(abs(an-1.9),abs(an-2.75)));if(lp<.034){c=pants*(.62+.38*smoothstep(.034,.018,lp));C2=1.;}float e=fwidth(R.z)+.02;if(C2<.5){c*=.8+.5*ns(R*6.);gloss=.10;pw=30.;}if(abs(R.x)<.95&&R.y>0.){float b=max(abs(R.x)-.8,abs(R.z-4.4)-.62);c=mix(c,vec3(.42,.40,.36),step(b,0.)*step(-.22,b));}}
 if(part>14.5){c=skinC;vec2 f=vec2(abs(R.x),R.z);float e=fwidth(R.x)*.7+.012,op=clamp(C.r*1.12,0.,1.),fine=1.-smoothstep(.03,.12,e);ao=mix(.42,1.,op*op);
  if(C.b>.8){vec3 q=vec3(f.x-EX,R.y-EY,R.z-EZ);float ir=length(q.xz-vec2(-.015,.0));c=vec3(.40,.36,.33)*mix(vec3(.78,.55,.50),vec3(1.),smoothstep(.50,.25,ir));vec3 iris=mix(eyeC*1.7,eyeC*.7,smoothstep(.10,.22,ir))*(.8+.5*ns(vec3(atan(q.x,q.z)*5.,ir*6.,1.)));c=mix(c,iris,1.-smoothstep(.235-e,.235+e,ir));c=mix(c,eyeC*.25,smoothstep(.19,.225,ir)*(1.-smoothstep(.235,.25+e,ir)));c=mix(c,vec3(.004),1.-smoothstep(.085-e,.095+e,ir));c*=mix(.35,1.,smoothstep(.33,.10,q.z));gloss=.16;pw=220.;ao=mix(.5,1.,op);}
  else{float lid=C.g*step(-1.,R.z),lips=C.g*step(R.z,-1.);float ear=smoothstep(.24,.34,C.b);
   c=mix(c,c*vec3(1.10,.88,.85),clamp(.55*exp(-dot(f-vec2(1.75,-1.15),f-vec2(1.75,-1.15))*.9)+.7*exp(-dot(f-vec2(.15,-1.55),f-vec2(.15,-1.55))*3.)+.5*ear,0.,1.));
   c=mix(c,c*vec3(.74,.66,.68),.55*exp(-pow(length((f-vec2(1.15,-.12))/vec2(.75,.42)),2.)));
   c=mix(c,mix(c*vec3(.95,.60,.58),vec3(.36,.13,.11),.25),smoothstep(.40,.9,lips)*.62);
   float ld=smoothstep(.35,.85,lid);c=mix(c,hair*.5+.004,ld*(R.z>EZ?.92:.38));
   float bx=clamp((f.x-.42)/1.62,0.,1.),bz=.62+.30*sin(min(1.,bx*1.25)*1.75)-.16*bx*bx,bw=mix(.17,.055,bx*bx),bd=abs(R.z-bz)/bw,st=ns(vec3(R.x*5.+R.z*7.*sign(R.x),R.z*9.-f.x*3.,1.)*2.4);float br=(1.-smoothstep(.45,1.25,bd))*smoothstep(-.02,.10,bx)*(1.-smoothstep(.86,1.,bx))*step(1.2,R.y);c=mix(c,hair*1.3+.006,br*mix(.80,clamp(.58+.5*st,0.,1.),fine));
   float jag=.22*(ns(R*6.)-.5)+.12*(ns(R*19.)-.5)*fine,yy=R.y+jag;float side=mix(-.95,1.15,smoothstep(.45,.98,yy+.12*R.z)),nape=mix(-.25,-2.75,smoothstep(-1.45,-2.9,R.y));float hl=R.y>-.35?side:nape;float hr=smoothstep(hl-(R.y>-.35?.35:1.1),hl+.35,R.z+jag)*(1.-ear)*smoothstep(1.5,1.9,f.x+step(R.y,.3)*3.);c=mix(c,hair*(.9+.9*ns(vec3(R.xy*7.,R.z*3.)))+.002,hr*mix(.80,.95,smoothstep(hl,hl+1.2,R.z)));gloss=mix(gloss,.03,hr);
   float ch=-1.05-.75*smoothstep(2.5,1.0,f.x),mu=(1.-smoothstep(.70,1.25,f.x+jag))*smoothstep(-1.60,-2.0,R.z+.35*f.x*f.x*0.+jag*.8)*smoothstep(-.02,.22,f.x+max(0.,-1.85-R.z)),bm=max(smoothstep(ch,ch-.95,R.z+jag*1.6),mu)*(1.-smoothstep(.1,.5,lips))*smoothstep(-.7,.7,R.y+.3*R.z)*smoothstep(-5.3,-4.4,R.z)*(1.-ear);float sb=ns(R*26.),cur=ns(R*vec3(9.,9.,6.));
   c=mix(c,mix(c,hair,.55)*vec3(.95,.98,1.03),bm*(.10+.30*mix(.5,sb,fine))*(1.-beard));c=mix(c,hair*(.7+1.3*cur)+.003,bm*bm*smoothstep(0.,.5,beard)*clamp(beard*1.5+.7*(cur-.5),0.,.96));furry=max(hr,bm*smoothstep(.2,.6,beard));gloss=mix(gloss,.012,smoothstep(.3,.7,furry));}}
 else if(part>13.5){gloss=.05;pw=16.;c*=.85+.3*ns(R*3.);float st=smoothstep(-2.95,-2.9,R.y)*(1.-smoothstep(-2.15,-2.1,R.y));c=mix(c,vec3(.62,.61,.58),st);}
 bool skin=(part>6.5&&part<7.5)||(part>14.5&&C.b<.5&&furry<.5),hat=part>7.5&&part<8.5&&length(C-trim)<.02;
 if(hat){if(mvh<.5){gloss=.10;pw=90.;float eh=length((R-vec3(-3.4,-.1,-.4)).yz);if(R.x<0.)c*=mix(.12,1.,smoothstep(.55,.75,eh));c*=.92+.16*ns(R*2.);}
  else{gloss=.012;pw=8.;float an=atan(R.x,R.y+.45)/1.0472,se=abs(fract(an)-.5);float st=length(R.xy+vec2(0.,.45));if(R.z>1.6&&st>.5)c*=1.-.35*smoothstep(.485,.5,1.-se-.0+(.0));c*=.82+.3*ns(R*vec3(9.,9.,14.));if(R.z<1.7&&R.y>3.){float q=fract(length(vec2(R.x*.9,R.y-1.2))*1.9);c*=1.-.18*smoothstep(.78,.9,q);}}}
 float sheen=0.,occ2=occ;if(skin&&gloss<.4){float px=1.-smoothstep(.02,.12,length(fwidth(R)));vec3 g3=vec3(ns(R*17.),ns(R*17.+5.),ns(R*17.+8.))-.5;n=normalize(n+g3*(part>14.5?.07:.16)*px);float bl=0.;if(part<7.6){bl=.5*exp(-pow((R.z-17.)/2.2,2.));float ve=1.-abs(ns(vec3(R.xy*.75,R.z*.22)+seed)*2.-1.);ve=smoothstep(.90,1.,ve)*smoothstep(18.,22.,R.z);c=mix(c,c*vec3(.80,.90,.98),ve*.5);n=normalize(n+vec3(dFdx(ve),dFdy(ve),0.)*-.0);
   c*=1.-.16*px*smoothstep(.60,.85,ns(vec3(R.xy*9.,R.z*1.6)+R.z))*smoothstep(17.,20.,R.z);}
  c*=mix(vec3(1.),vec3(1.10,.86,.82),bl);c*=.90+.20*mix(.5,ns(R*2.3+seed),part>14.5?.3:.6);c*=1.+.10*(ns(R*30.)-.5)*px;c=mix(c,vec3(dot(c,vec3(.3,.5,.2))),.10);gloss=.05;pw=11.;sheen=.10+.14*smoothstep(.35,.75,ns(R*1.1+4.));}
 float d=dot(n,sun),sh=lit(w+normalize(N)*.7)*(part>7.5&&part<8.5?.62:1.)+(part>7.5&&part<8.5?.38:0.),h=n.z*.5+.5,r=pow(1.-max(0.,dot(n,v)),5.);
 vec3 l=skin?clamp((vec3(d)+vec3(.15,.10,.08))/vec3(1.15,1.10,1.08),0.,1.):vec3(clamp((d+.05)/1.05,0.,1.));l*=mix(vec3(sh),pow(vec3(sh),vec3(.88,1.02,1.04)),skin?1.:0.);
 if(part>14.5)occ2=mix(occ,1.,.55);float oc=occ2*occ2*.55+occ2*.45,lo=smoothstep(30.,0.,w.z);vec3 a=mix((skin?vec3(.36,.30,.27):vec3(.27,.21,.155))*(.7+.6*lo),vec3(.42,.49,.60),smoothstep(.15,.95,h))*oc;
 vec3 sky=mix(vec3(.10,.12,.09),vec3(.45,.55,.68),smoothstep(-.1,.5,reflect(-v,n).z));
 vec3 o3=c*(a+vec3(1.72,1.56,1.30)*l*mix(.75,1.,oc))*ao+sky*(gloss*.35+r*(hat&&mvh<.5?.22:.05))*oc+vec3(1.9,1.7,1.4)*pow(max(0.,dot(n,normalize(sun+v))),pw)*gloss*sh+vec3(1.9,1.75,1.5)*pow(max(0.,dot(n,normalize(sun+v))),46.)*sheen*(.25+.75*r)*sh*1.6+sky*sheen*(.10+.9*r)*oc*.5;o=vec4(show(o3),1.);}`);
const ground=prog(LIGHT+`layout(location=0)in vec3 p;out vec3 w;void main(){w=p;gl_Position=VP*vec4(p,1.);}`,
 NOISE+SHADY+SHADE+`uniform float mv,gk;float bx(vec2 p,vec2 a,vec2 b){vec2 d=max(a-p,p-b);return max(d.x,d.y);} float ln(float d,float f){return 1.-smoothstep(-f,f,d);}
 void main(){vec2 p=w.xy;float f=fwidth(length(p))*.7+.05,R=mv<.5?length(p-vec2(16.,-4.)):length(p-vec2(0.,24.)),rad=mv<.5?150.:108.;vec3 g=mix(vec3(.060,.125,.040),vec3(.072,.148,.048),smoothstep(-.1,.1,sin(p.x*.0436+.6)));vec3 c;float far=smoothstep(520.,150.,length(eye-w));float n1=ns(vec3(p*.09,1.)),n2=ns(vec3(p*.5,2.)),n3=ns(vec3(p*2.1,3.)); g*=.72+.35*n1+.30*n2*far+.35*n3*far;vec3 dt=vec3(.40,.215,.115)*(.70+.25*n1+.22*n2+.22*n3*far);R+=(n2-.5)*5.+(n1-.5)*5.;c=mix(dt,g,smoothstep(rad-f-.6,rad+f+.6,R));
 if(mv<.5){p.y-=20.;p.x+=1.8;float x=18.5,b=max(bx(p,vec2(x-48.,-36.),vec2(x,36.)),-bx(p,vec2(x-45.,-33.),vec2(x-3.,33.)));c=mix(c,vec3(.74,.70,.62),ln(b+(n2-.5)*1.,f+.2)*(.45+.6*n2));vec2 q=p-vec2(33.,9.);float h=max(max(abs(q.x)-8.5,q.y),max(-17.-q.y,(abs(q.x)-q.y-17.)*.7071));c=mix(c,vec3(.86,.85,.82),ln(h,f));}
 else c=mix(c,vec3(.86,.85,.82),ln(bx(p,vec2(-12.,-6.),vec2(12.,0.)),f));
 c*=vec3(.30,.33,.39)+vec3(1.1,1.02,.88)*lit(w+vec3(0,0,.1))*sun.z*1.7;c*=mix(.30,1.,dark(w/gk,vec3(0,0,1))); float d=length(p-vec2(8.,10.));if(length(p)>1500.)discard;o=vec4(show(c),1.);}`);
const RIM='const float R=1500.;',crowd=prog(`out vec2 q;void main(){q=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);gl_Position=vec4(q*2.-1.,0.,1.);}`,
 NOISE+RIM+`in vec2 q;out vec4 o;void main(){float an=(q.x-.5)*6.2831853;float z=q.y*720.-4.;vec3 p=vec3(R*cos(an),R*sin(an),z);
 vec3 wall=vec3(.030,.075,.050)*(.8+.3*ns(vec3(p.xy*.01,z*.02)));vec3 cr=vec3(0.);for(int i=0;i<5;i++){float k=.021+.007*float(i);vec3 e=vec3(p.xy*k,z*k*1.2)+float(i)*9.;{float a=.6+float(i)*1.1;e.xz=mat2(cos(a),sin(a),-sin(a),cos(a))*e.xz;e.yz=mat2(cos(a),sin(a),-sin(a),cos(a))*e.yz;}float b=ns(e);cr+=mix(vec3(.05,.055,.07),mix(vec3(.52,.50,.47),mix(vec3(.42,.17,.12),vec3(.12,.20,.36),step(.5,ns(e+40.))),smoothstep(.55,.75,ns(e*.8+80.))),smoothstep(.42,.80,b));}cr=mix(vec3(.15,.15,.16),cr*.17,.62);cr*=.75+.25*sin(z*.055);cr*=mix(1.,.22,smoothstep(330.,520.,z));
 vec3 c=mix(wall,cr,smoothstep(88.,118.,z));c=mix(c,vec3(.055,.06,.065),smoothstep(560.,590.,z));c=mix(c,vec3(.6,.42,.10),smoothstep(84.,94.,z)*smoothstep(106.,96.,z)*.55);o=vec4(sqrt(max(c,0.)*.5),1.);}`);
const far=prog(`uniform mat4 IV;out vec3 q;void main(){vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);vec4 a=IV*vec4(p,1.,1.);q=a.xyz/a.w;gl_Position=vec4(p,.99999,1.);}`,
 SHADE+RIM+`in vec3 q;uniform sampler2D wrap;void main(){vec3 d=normalize(q-eye);float a=dot(d.xy,d.xy),b=dot(eye.xy,d.xy),t=(-b+sqrt(b*b-a*(dot(eye.xy,eye.xy)-R*R)))/a;vec3 p=eye+d*t;float z=p.z;
 vec3 sk=mix(vec3(.72,.78,.86),vec3(.33,.50,.75),smoothstep(.25,.9,d.z));vec3 c=sk*1.35;if(z<700.){vec3 e=textureLod(wrap,vec2(atan(p.y,p.x)/6.2831853+.5,(z+4.)/720.),0.).rgb;c=mix(e*e*2.,c,smoothstep(660.,700.,z));}o=vec4(show(c*1.25),1.);}`);
const deep=prog(BONE+`uniform mat4 VP;uniform float K;layout(location=0)in vec3 p;layout(location=3)in vec4 rest;void main(){gl_Position=VP*vec4(at(p,rest)*K,1.);}`,`out vec4 o;void main(){o=vec4(1.);}`);
// the ground: flat for the batter, a mound that falls an inch a foot for the pitcher
const gv=y=>{const P=[],I=[];y.forEach(([a,z],i)=>{P.push(-1600,a,z,1600,a,z);if(i)I.push(2*i-2,2*i-1,2*i+1,2*i-2,2*i+1,2*i)});const v=gl.createVertexArray();gl.bindVertexArray(v);buf(gl.ARRAY_BUFFER,new Float32Array(P),gl.STATIC_DRAW);attr(0);buf(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(I),gl.STATIC_DRAW);gl.bindVertexArray(null);return{v,n:I.length}},GR={swing:gv([[-1600,0],[1600,0]]),pitch:gv([[-1600,-10],[-60,-6],[-30,0],[6,0],[84,-6.5],[140,-10],[1600,-10]])};
const WR=gl.createTexture(),PW=Math.min(4096,gl.getParameter(gl.MAX_TEXTURE_SIZE)),PH=512;gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,WR);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,PW,PH,0,gl.RGBA,gl.UNSIGNED_BYTE,null);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.REPEAT],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);
{const b=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,b);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,WR,0);gl.viewport(0,0,PW,PH);gl.useProgram(crowd.p);gl.bindVertexArray(gl.createVertexArray());gl.drawArrays(gl.TRIANGLES,0,3);gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.useProgram(far.p);gl.uniform1i(far.u.wrap,1);gl.activeTexture(gl.TEXTURE0)}
const SZ=2048,tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex);gl.texImage2D(gl.TEXTURE_2D,0,gl.DEPTH_COMPONENT24,SZ,SZ,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL]])gl.texParameteri(gl.TEXTURE_2D,a,b);
const fb=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,tex,0);gl.drawBuffers([gl.NONE]);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
// ---- matrices, column by column
const mul=(a,b)=>{const o=new Float32Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+j]*b[i*4+k];o[i*4+j]=s}return o},
 look=(e,t)=>{const z=unit(sub(e,t)),x=unit(cross(Math.abs(z[2])>.999?[0,1,0]:[0,0,1],z)),y=cross(z,x);return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,e),-dot(y,e),-dot(z,e),1]},
 lens=(f,a,n,r,flip)=>{const q=1/Math.tan(f/2);return[q/a*flip,0,0,0,0,q,0,0,0,0,(r+n)/(n-r),-1,0,0,2*r*n/(n-r),0]},box=(w,n,f)=>[1/w,0,0,0,0,1/w,0,0,0,0,-2/(f-n),0,0,0,-(f+n)/(f-n),1];
const SUN=unit([.50,-.62,.66]),BACK=[.075,.150,.125],FRAME={swing:{t:[4,9,41],w:47,h:52,r:60},pitch:{t:[0,37,33],w:62,h:52,r:84}};
const inv=(x,y,z,o)=>[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,o),-dot(y,o),-dot(z,o),1];
const NONE=gl.createVertexArray(),farInv=(fov,a,flip,e,t)=>{const z=unit(sub(e,t)),x=unit(cross([0,0,1],z)),y=cross(z,x),h=Math.tan(fov/2),X=x.map(v=>v*h*a*flip),Y=y.map(v=>v*h);return[...X,0,...Y,0,0,0,0,0,...e.map((v,i)=>v-z[i]),1]};
function capsules(f){const J=f.J,b=f.F.L.build*.4||0,mid=add(J.pc,sub(J.sc,J.pc),.5),A=[],B=[],c=(p,q,r)=>{A.push(...p,r);B.push(...add(q,[.01,0,.01]),r)};for(const s of['F','B']){c(J['hip'+s],J['knee'+s],3.4+b);c(J['knee'+s],J['ank'+s],2.5);c(J['sh'+s],J['elb'+s],2.3+b);c(J['elb'+s],J['wr'+s],1.7);c(J['foot'+s],J['ank'+s],2)}c(add(mid,J.hl,3),add(mid,J.hl,-3),4.6+b);c(add(J.sc,J.sl,4.5),add(J.sc,J.sl,-4.5),4.4+b);c(J.head,add(J.head,J.look,3),3.6);return[A,B]}
function cloth(f,u){const J=f.J,b=s=>{const a=unit(sub(J['knee'+s],J['hip'+s])),c=unit(sub(J['ank'+s],J['knee'+s]));return Math.min(1,Math.acos(Math.max(-1,Math.min(1,dot(a,c))))/1.5)},U=J.up,fl=(a)=>unit(add(a,U,-dot(a,U))),hx=fl(J.hl),cx=fl(J.sl),tw=Math.asin(Math.max(-1,Math.min(1,dot(cross(hx,cx),U))));
  gl.uniform4f(u.bend,b('F'),b('B'),Math.max(-1,Math.min(1,tw*1.6)),0);gl.uniform1f(u.seed,f.seed);gl.uniform4fv(u.soil,f.soil);gl.uniform3fv(u.pants,f.pants.map(v=>Math.pow(v,2.2)));gl.uniform3fv(u.trim,f.trim.map(v=>Math.pow(v,2.2)));gl.uniform3fv(u.eyeC,f.eye);gl.uniform1f(u.beard,f.beard);gl.uniform3fv(u.skinC,f.skin.map(v=>Math.pow(v,2.2)));gl.uniform3fv(u.hair,f.hair.map(v=>Math.pow(v,2.2)));gl.uniformMatrix4fv(u.hipF,false,inv(hx,cross(hx,U),U,J.pc));gl.uniformMatrix4fv(u.chestF,false,inv(cx,cross(cx,U),U,J.sc))}
// ---- state
const S={body:'new',show:'one',move:'swing',who:'plain',speed:1,play:true,t:-1.05,yaw:0,tilt:1.5}; const VIEW={side:[0,1.5],front:[66,1.5],behind:[-76,3],top:[-10,75]}; [S.yaw,S.tilt]=VIEW.side; const LAG=.42;
const list=()=>S.show==='pair'?[figure('before',S.move),figure(S.who,S.move)]:S.show==='one'?[figure(S.who,S.move)]:S.show==='two'?[figure(S.who,'swing'),figure(S.who,'pitch')]:NAMES.map(n=>figure(n,S.move));
const span=()=>S.show==='two'?[Math.min(LV.moves.pitch[0],LV.moves.swing[0]+LAG),LAG+.8]:[LV.moves[S.move][0],LV.moves[S.move].at(-1)], own=(f,t)=>S.show==='two'&&f.move==='swing'?t-(S.LAG||LAG):t;
// how sharp: up to 2 dots a point; when pictures come too slowly it steps down, never under 1, and says so
let W=0,H=0,sharp=1,slow=0,before=0,fixed=false; function size(){const r=Math.max(Math.min(1,window.devicePixelRatio||1),Math.min(window.devicePixelRatio||1,S.dpr||2)*sharp),w=Math.round(cv.clientWidth*r),h=Math.round(cv.clientHeight*r);if(w!==W||h!==H){cv.width=W=w;cv.height=H=h}}
function draw(){ if(S.cam)[S.yaw,S.tilt]=S.cam;
  size(); const F=list(),n=F.length,cols=n===1?1:n===2?(W>H*1.1?2:1):(W>H*2.4?4:2),rows=Math.ceil(n/cols),vw=W/cols,vh=H/rows;
  for(const f of F){pose(f,own(f,S.t));gl.bindBuffer(gl.ARRAY_BUFFER,f.vp);gl.bufferSubData(gl.ARRAY_BUFFER,0,f.F.pos);gl.bindBuffer(gl.ARRAY_BUFFER,f.vn);gl.bufferSubData(gl.ARRAY_BUFFER,0,f.F.nrm)}
  gl.enable(gl.DEPTH_TEST); gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,SZ,SZ);gl.disable(gl.SCISSOR_TEST);gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(deep.p);
  F.forEach((f,i)=>{const q=FRAME[f.move];f.sp=mul(box(q.r,10,400),look(add(q.t,SUN,200),q.t));gl.viewport((i%2)*SZ/2,(i>>1)*SZ/2,SZ/2,SZ/2);gl.uniformMatrix4fv(deep.u.VP,false,f.sp);gl.uniform1f(deep.u.K,f.F.k);drawFig(f,deep.u)});
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,W,H);gl.clearColor(...BACK,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.SCISSOR_TEST);
  F.forEach((f,i)=>{
    const x=Math.round((i%cols)*vw),y=Math.round((rows-1-Math.floor(i/cols))*vh),w=Math.round(vw),h=Math.round(vh);gl.viewport(x,y,w,h);gl.scissor(x,y,w,h);
    const q=FRAME[f.move],fov=.5/(S.zoom||1),a=w/h,ya=S.yaw*Math.PI/180,ti=S.tilt*Math.PI/180,sd=Math.abs(Math.cos(ya)),qw=q.w*(f.move==='pitch'?.72+.28*sd:1),dist=Math.max(q.h,qw/a)/Math.tan(.25),e=(p=>{p[2]=Math.max(7,p[2]);return p})(add(q.t,[Math.cos(ya)*Math.cos(ti),Math.sin(ya)*Math.cos(ti),Math.sin(ti)],dist)),VP=mul(lens(fov,a,30,4000,f.flip),look(e,S.aim||q.t)),tile=[(i%2)/2,(i>>1)/2,.5,0];
    const caps=capsules(f);for(const[P,vao,cnt,m]of[[body,0,0,1],[ground,GR[f.move].v,GR[f.move].n,0]]){gl.useProgram(P.p);const u=P.u;gl.uniformMatrix4fv(u.VP,false,VP);gl.uniformMatrix4fv(u.SP,false,f.sp);gl.uniform4fv(u.tile,tile);gl.uniform3fv(u.eye,e);gl.uniform3fv(u.sun,SUN);gl.uniform4fv(u['ca[0]'],caps[0]);gl.uniform4fv(u['cb[0]'],caps[1]);if(m){gl.uniform1f(u.K,f.F.k);gl.uniform1f(u.mvh,f.move==='swing'?0:1);cloth(f,u);drawFig(f,u)}else{gl.uniform1f(u.gk,f.F.k);gl.uniform1f(u.mv,f.move==='swing'?0:1);gl.uniform3fv(u.back,BACK);gl.bindVertexArray(vao);gl.drawElements(gl.TRIANGLES,cnt,gl.UNSIGNED_SHORT,0)}}
    {gl.useProgram(far.p);gl.uniformMatrix4fv(far.u.IV,false,farInv(fov,a,f.flip,e,S.aim||q.t));gl.uniform3fv(far.u.eye,e);gl.depthMask(false);gl.bindVertexArray(NONE);gl.drawArrays(gl.TRIANGLES,0,3);gl.depthMask(true)}
  }); gl.bindVertexArray(null);
  const names=n===4?NAMES:n===2?(S.show==='pair'?['Before','Now']:['Batter','Pitcher']):[],lb=$('labels'); const key=names.join()+cols; if(lb.dataset.names!==key){lb.dataset.names=key;lb.style.gridTemplateColumns=`repeat(${cols},1fr)`;lb.replaceChildren(...names.map(s=>{const d=document.createElement('span');d.textContent=s;return d}))}
}
// ---- the clock and the counter
let seen='',last=0,hold=0,acc={n:0,ms:0,gap:0,t0:0};
function tick(now){
  const dt=Math.min(.1,(now-last)/1000||0),gap=now-last;last=now; const[a,b]=span();
  if(S.play){if(S.t>=b){hold+=dt;if(hold>.7){S.t=a;hold=0}}else S.t=Math.min(b,S.t+dt*S.speed);stamp()}
  // paused and nothing changed: leave the picture as it is, to spare the battery
  const key=[S.show,S.move,S.who,S.t,S.yaw,S.tilt,S.zoom,cv.clientWidth,cv.clientHeight,sharp].join();if(!S.play&&key===seen){acc.t0=0;requestAnimationFrame(tick);return}seen=key;
  const t0=performance.now();if(!S.hide)draw();const ms=performance.now()-t0;acc.n++;acc.ms+=ms;acc.gap=Math.max(acc.gap,gap); if(!acc.t0||now-acc.t0>2500){acc={n:0,ms:0,gap:0,t0:now}}
  else if(now-acc.t0>1000){S.stat={fps:acc.n*1000/(now-acc.t0),ms:acc.ms/acc.n,gap:acc.gap};$('fps').textContent=Math.round(S.stat.fps);$('ms').textContent=S.stat.ms.toFixed(1);$('gap').textContent=Math.round(S.stat.gap);if(!S.dpr){tune(S.stat.fps)}$('sharp').textContent=W+' x '+H+' dots'+(sharp<1?', made less sharp to keep up':'');acc={n:0,ms:0,gap:0,t0:now}}
  requestAnimationFrame(tick);
}
// too slow for two seconds: a step less sharp; if that did not help, the graphics chip is not what holds it back (battery saver stops at 30), so go back and leave it
function tune(fps){if(fps>=48||fixed){slow=0;return}if(++slow<2)return;slow=0;if(before&&fps<before*1.1){sharp=Math.min(1,sharp/.82);fixed=true}else if(sharp>.5){before=fps;sharp=Math.max(.5,sharp*.82)}}
const stamp=()=>{const[a,b]=span(),z=S.show==='two'||S.move==='pitch'?'release':'contact',m=Math.round(S.t*1000);$('bar').value=Math.round((S.t-a)/(b-a)*1000);$('when').textContent=m===0?z:Math.abs(m)+' ms '+(m<0?'before ':'after ')+z};
// ---- buttons
function set(k,v){S[k]=v;if(k==='show'){sharp=1;before=slow=0;fixed=false}if(k==='show'||k==='move'){S.t=span()[0];hold=0}if(k==='view')[S.yaw,S.tilt]=VIEW[v];paint();stamp()}
function paint(){for(const b of document.querySelectorAll('[data-k]')){const k=b.dataset.k;b.setAttribute('aria-pressed',String(String(S[k])===b.dataset.v));b.disabled=(k==='move'&&S.show==='two')||(k==='who'&&S.show==='four')}$('play').textContent=S.play?'Pause':'Play'}
for(const b of document.querySelectorAll('[data-k]'))b.onclick=()=>set(b.dataset.k,b.dataset.k==='speed'?+b.dataset.v:b.dataset.v);
const step=d=>{S.play=false;const[a,b]=span();S.t=Math.max(a,Math.min(b,(Math.round(S.t*60)+d)/60));paint();stamp()};
$('play').onclick=()=>{S.play=!S.play;paint()};$('prev').onclick=()=>step(-1);$('next').onclick=()=>step(1);$('bar').oninput=e=>{S.play=false;const[a,b]=span();S.t=a+(b-a)*e.target.value/1000;paint();stamp()};
let drag=null;cv.onpointerdown=e=>{drag=[e.clientX,e.clientY];cv.setPointerCapture(e.pointerId)};cv.onpointermove=e=>{if(!drag)return;const f=list(),s=f.length===1?f[0].flip:1;S.yaw-=(e.clientX-drag[0])*.5*s;S.tilt=Math.max(-4,Math.min(88,S.tilt+(e.clientY-drag[1])*.35));drag=[e.clientX,e.clientY];S.view='';paint()};cv.onpointerup=cv.onpointercancel=()=>drag=null;
addEventListener('keydown',e=>{if(e.target.tagName==='INPUT')return;if(e.key===' '&&e.target.tagName!=='BUTTON'){e.preventDefault();$('play').click()}if(e.key==='ArrowLeft')step(-1);if(e.key==='ArrowRight')step(1)});
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();$('sorry').textContent='The phone took the drawing away. Reload the page to go on.';$('sorry').hidden=false});
document.addEventListener('visibilitychange',()=>{acc.t0=0;last=performance.now()});
S.view='side';paint();stamp();LV.S=S;LV.draw=draw;LV.gl=gl;LV.list=list;LV.stats=()=>list().map(f=>[f.F.verts,f.n/3]);requestAnimationFrame(tick);
})();
