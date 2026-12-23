// The page: draws the figures with the graphics chip (WebGL 2), runs the clock, the camera and the buttons, and counts how fast it goes.
(function(){
'use strict';
const{Figure,track,joints,unit,add,sub,dot,cross}=window.LIVE.make,LV=window.LIVE,$=i=>document.getElementById(i),cv=$('cv');
const gl=cv.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'high-performance'}); if(!gl){$('sorry').hidden=false;return}
// ---- colors (sRGB 0..1). Two flat uniform colors a side; the skin, hair and bat are each player's own
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255),lin=c=>c.map(v=>Math.pow(v,1/2.2)),HX=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,hex(v)]));
const KIT={swing:HX({jersey:'#cf5330',pants:'#efe9dc',hat:'#8f2f1b',brim:'#8f2f1b',belt:'#2a2523',shoe:'#26221f',sole:'#f1ece0',glove:'#2c2826',sock:'#8f2f1b',under:'#8f2f1b'}),pitch:HX({jersey:'#2b4f8e',pants:'#c9ced4',hat:'#182f5c',brim:'#182f5c',belt:'#1c1f26',shoe:'#20232a',sole:'#eef0f2',glove:'#2c2826',sock:'#182f5c',under:'#182f5c'})};
const NAMES=Object.keys(LV.players),figs={};
function figure(who,move){
  const id=who+move; if(figs[id])return figs[id]; const p=LV.players[who],L=p.look,C=Object.assign({helmet:move==='swing',skin:lin(L.skin||[.40,.205,.125]),hair:lin(L.hair||[.012,.009,.008]),bat:lin(L.bat||[.62,.38,.17]),grip:hex('#2b2725'),mitt:hex('#8a5230'),ball:hex('#fbf8f0')},KIT[move]);
  const F=Figure(L,C,move),f=figs[id]={F,move,who,flip:(move==='swing'?p.bats:p.throws)==='L'?-1:1,at:track(p[move],LV.moves[move]),hit:p.contact,rel:p.release}; pose(f,0);
  f.vao=gl.createVertexArray();gl.bindVertexArray(f.vao);f.vp=buf(gl.ARRAY_BUFFER,F.pos,gl.DYNAMIC_DRAW);attr(0);f.vn=buf(gl.ARRAY_BUFFER,F.nrm,gl.DYNAMIC_DRAW);attr(1);buf(gl.ARRAY_BUFFER,F.col,gl.STATIC_DRAW);attr(2);const ix=F.idx;buf(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW);f.n=ix.length;gl.bindVertexArray(null);return f;
}
function buf(t,d,u){const b=gl.createBuffer();gl.bindBuffer(t,b);gl.bufferData(t,d,u);return b} function attr(i){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,3,gl.FLOAT,false,0,0)}
function pose(f,t){                            // the ball: in the hand until release, then about 90 mph; about 90 in to the bat, 100 off it
  let b=null; const k=f.F.k; if(f.move==='swing'){const v=t<0?[-10,-1500,-150]:[-150,1650,560];b=[f.hit[0]+v[0]*t/k,f.hit[1]+1.5+v[1]*t/k,f.hit[2]+1.2+v[2]*t/k];if(b[1]>900)b=[0,0,-900]}else if(t>0){b=[f.rel[0]-15*t/k,f.rel[1]+1580*t/k,f.rel[2]-60*t/k];if(b[1]>900)b=[0,0,-900]}
  f.J=joints(f.at(t),LV.points,f.move); f.F.build(f.J,b);
}
// ---- shaders
const LIGHT=`uniform mat4 VP,SP;uniform vec4 tile;uniform vec3 eye,sun;uniform float K;`;
const prog=(v,f)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const o=gl.createShader(t);gl.shaderSource(o,'#version 300 es\nprecision highp float;precision highp sampler2DShadow;\n'+s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));gl.attachShader(p,o)}gl.linkProgram(p);const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n]=gl.getUniformLocation(p,n)}return{p,u}};
const SHADE=`uniform sampler2DShadow map; in vec3 w; out vec4 o; uniform vec3 eye,sun,back; uniform vec4 tile;uniform mat4 SP;
float lit(vec3 p){vec3 s=(SP*vec4(p,1.)).xyz*.5+.5;if(s.x<.01||s.y<.01||s.x>.99||s.y>.99)return 1.;s.xy=s.xy*tile.z+tile.xy;float a=0.;const float e=1.8/2048.;for(int i=0;i<12;i++){float q=float(i)*2.39996,r=sqrt((float(i)+.5)/12.)*2.;a+=texture(map,vec3(s.xy+vec2(cos(q),sin(q))*r*e,s.z-.0012));}return a/12.;}
vec3 show(vec3 c){c=c/(1.+c*.18);return pow(c,vec3(1./2.2));}`;
const body=prog(LIGHT+`layout(location=0)in vec3 p;layout(location=1)in vec3 n;layout(location=2)in vec3 c;out vec3 w,N,C;void main(){w=p*K;N=n;C=c*c*mix(c,vec3(1.),.25);gl_Position=VP*vec4(w,1.);}`,
 SHADE+`in vec3 N,C;void main(){vec3 n=normalize(N),v=normalize(eye-w);float d=dot(n,sun),l=smoothstep(-.2,1.,d)*lit(w+n*.6),h=n.z*.5+.5,r=pow(1.-max(0.,dot(n,v)),3.);
 vec3 a=mix(vec3(.30,.23,.17),vec3(.50,.58,.70),h);vec3 c=C*(a*.95+vec3(1.28,1.18,1.02)*l);c+=(C*.6+.05)*r*mix(.15,.75,h)*vec3(.8,.92,1.1);c+=pow(max(0.,dot(n,normalize(sun+v))),38.)*.10*l;o=vec4(show(c),1.);}`);
const ground=prog(LIGHT+`layout(location=0)in vec3 p;out vec3 w;void main(){w=p;gl_Position=VP*vec4(p,1.);}`,
 SHADE+`uniform float mv;float bx(vec2 p,vec2 a,vec2 b){vec2 d=max(a-p,p-b);return max(d.x,d.y);} float ln(float d,float f){return 1.-smoothstep(-f,f,d);}
 void main(){vec2 p=w.xy;float f=fwidth(length(p))*.7+.05,R=mv<.5?length(p-vec2(16.,-4.)):length(p-vec2(0.,24.)),rad=mv<.5?92.:98.;vec3 g=mix(vec3(.105,.235,.085),vec3(.125,.270,.10),smoothstep(-.1,.1,sin(p.x*.0436+.6)));vec3 c=mix(vec3(.50,.29,.165),g,smoothstep(rad-f,rad+f,R));
 if(mv<.5){float x=18.5,b=max(bx(p,vec2(x-48.,-36.),vec2(x,36.)),-bx(p,vec2(x-45.,-33.),vec2(x-3.,33.)));c=mix(c,vec3(.80,.77,.70),ln(b,f)*.9);vec2 q=p-vec2(33.,9.);float h=max(max(abs(q.x)-8.5,q.y),max(-17.-q.y,(abs(q.x)-q.y-17.)*.7071));c=mix(c,vec3(.86,.85,.82),ln(h,f));}
 else c=mix(c,vec3(.86,.85,.82),ln(bx(p,vec2(-12.,-6.),vec2(12.,0.)),f));
 c*=vec3(.42,.44,.50)+vec3(1.0,.93,.82)*lit(w+vec3(0,0,.1))*sun.z; float d=length(p-vec2(8.,10.));o=vec4(mix(show(c),back,smoothstep(150.,520.,d)),1.);}`);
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
    for(const[P,vao,cnt,m]of[[ground,GR[f.move].v,GR[f.move].n,0],[body,f.vao,f.n,1]]){gl.useProgram(P.p);const u=P.u;gl.uniformMatrix4fv(u.VP,false,VP);gl.uniformMatrix4fv(u.SP,false,f.sp);gl.uniform4fv(u.tile,tile);gl.uniform3fv(u.eye,e);gl.uniform3fv(u.sun,SUN);if(m)gl.uniform1f(u.K,f.F.k);else{gl.uniform1f(u.mv,f.move==='swing'?0:1);gl.uniform3fv(u.back,BACK)}gl.bindVertexArray(vao);gl.drawElements(gl.TRIANGLES,cnt,gl.UNSIGNED_SHORT,0)}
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
