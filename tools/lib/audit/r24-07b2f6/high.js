// 7b2f6b (573), 4: for each MLB chop an infielder had: the lowest the ball is within 8 ft of Savant's point, and the seconds then, at each dirt number.   node high.js COPY IN.f32 OUT.f32 D1 D2 ..   IN rows of 5: ev la climb deg ft; OUT rows of 2 a number (height, seconds)
const path=require('path'),fs=require('fs'),[copy,inn,out,...E]=process.argv.slice(2),{loadCore}=require(path.resolve(copy,'tools/lib/load.js')),B3=loadCore(),J=JSON.parse(fs.readFileSync(__dirname+'/arms/u0.json'));
for(const k in J){const p=k.split('.'),l=p.pop();let o=B3.tune;for(const x of p)o=o[x];o[l]=J[k];}
const b=fs.readFileSync(inn),X=new Float32Array(b.buffer.slice(b.byteOffset,b.byteOffset+b.length)),n=X.length/5,R=new Float32Array(n*E.length*2);
E.forEach((e,j)=>{B3.tune.BALL.way={up:[+e,.33]};for(let i=0;i<n;i++){const[ev,la,aa,sp,r]=X.subarray(5*i,5*i+5),f=B3.ball.flight({ev,la,sp,pull:sp,L:false,aa,spinZ:0,cutZ:0,dragZ:0,airZ:0}).pts;let h=99,t=9;for(const p of f)if(Math.abs(p[4]-r)<=8&&p[3]<h){h=p[3];t=p[0];}R[2*(i*E.length+j)]=h;R[2*(i*E.length+j)+1]=t;}});
fs.writeFileSync(out,Buffer.from(R.buffer));
