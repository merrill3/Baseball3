// 7b2h3 (563): seconds to given feet for many ground rules at once.   node secs.js COPY IN.f32 RULES.json OUT.f32 PART PARTS    IN rows: ev la climb feet; RULES: a list of words for BALL.ground on top of g3's; OUT: rows x rules (99: never there)
const path=require('path'),fs=require('fs'),[C,inn,R,out,part,parts]=process.argv.slice(2),B3=require(path.resolve(C,'tools/lib/load.js')).loadCore(),J=JSON.parse(fs.readFileSync(path.join(__dirname,'arms/g3.json')));
for(const k in J){const p=k.split('.'),l=p.pop();let o=B3.tune;for(const x of p)o=o[x];o[l]=J[k];}
const b=fs.readFileSync(inn),X=new Float32Array(b.buffer,b.byteOffset,b.length/4),n=X.length/4,L=JSON.parse(fs.readFileSync(R)),G=J['BALL.ground'],O=[];
for(let j=+part;j<L.length;j+=+parts){B3.tune.BALL.ground=Object.assign({},G,L[j]);const o=new Float32Array(n);
 for(let i=0;i<n;i++){const [ev,la,aa,d]=X.subarray(4*i,4*i+4),p=B3.ball.flight({ev,la,sp:0,pull:0,L:false,aa,spinZ:0,cutZ:0,dragZ:0,airZ:0}).pts;let t=99;for(let k=1;k<p.length;k++)if(p[k][4]>=d){t=p[k-1][0]+(d-p[k-1][4])/(p[k][4]-p[k-1][4]||1)*(p[k][0]-p[k-1][0]);break;}o[i]=t;}
 fs.writeFileSync(out+'.'+j,Buffer.from(o.buffer));}
