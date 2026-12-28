// 7b2h (553): seconds for each arm's ball to reach given feet, no luck, straight away.   node when.js COPY IN.f32 OUT.f32 ARM ..    IN rows: ev la climb feet; OUT: one column an arm (99: it never gets there)
const path=require('path'),fs=require('fs'),[C,inn,out,...N]=process.argv.slice(2),{loadCore}=require(path.resolve(C,'tools/lib/load.js'));
const b=fs.readFileSync(inn),X=new Float32Array(b.buffer,b.byteOffset,b.length/4),n=X.length/4,O=new Float32Array(n*N.length);
N.forEach((a,j)=>{const B3=loadCore(),J=JSON.parse(fs.readFileSync(path.join(__dirname,'arms',a+'.json')));for(const k in J){const p=k.split('.'),l=p.pop();let o=B3.tune;for(const x of p)o=o[x];o[l]=J[k];}
 for(let i=0;i<n;i++){const [ev,la,aa,d]=X.subarray(4*i,4*i+4),p=B3.ball.flight({ev,la,sp:0,pull:0,L:false,aa,spinZ:0,cutZ:0,dragZ:0,airZ:0}).pts;let t=99;for(let k=1;k<p.length;k++)if(p[k][4]>=d){t=p[k-1][0]+(d-p[k-1][4])/(p[k][4]-p[k-1][4]||1)*(p[k][0]-p[k-1][0]);break;}O[i*N.length+j]=t;}});
fs.writeFileSync(out,Buffer.from(O.buffer));
