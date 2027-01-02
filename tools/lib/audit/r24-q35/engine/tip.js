// (1) the tip and the hands by band, our formulas and the working constants. Seeded.
let s=12345; const rnd=()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
const norm=()=>{let u=0;while(u===0)u=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*rnd());};
const SQ=.89, LOSE=.3844, C0=46.56, W0=2.9868, HS=.1174, HF=37.6641, HP=1.82, N=1e6;
const mids=[33,35,36,38,40,44];
const tipF=(x,c,w,h)=>SQ*h/(1+Math.exp(-(x-c)/w)), handF=(x)=>SQ*HS*Math.pow(Math.max(0,HF-x)/10,HP);
function run(sd,c,w,h,label){
  console.log('\n'+label+'  SD '+sd+' centre '+c.toFixed(2)+' width '+w+' height '+h.toFixed(4));
  console.log('band mid | tip mean p50 p90 | hands mean p50 p90 | both mean | P>43 P>46 | share of balls tip>5% | hands>5%');
  const res=[];
  mids.forEach((m,b)=>{
    const t=new Float64Array(N),hd=new Float64Array(N);let st=0,sh=0,sb=0,p43=0,p46=0,t5=0,h5=0,st2=0;
    for(let i=0;i<N;i++){const x=m+sd*norm();const a=tipF(x,c,w,h),g=handF(x);t[i]=a;hd[i]=g;st+=a;st2+=a*a;sh+=g;sb+=1-(1-Math.min(.9,a+g));if(x>43)p43++;if(x>46)p46++;if(a>.05)t5++;if(g>.05)h5++;}
    t.sort();hd.sort();const q=(a,p)=>a[Math.floor(p*N)];
    const se=Math.sqrt((st2/N-(st/N)**2)/N);
    console.log((b+1)+' '+m+' | '+(100*st/N).toFixed(2)+' (se '+(100*se).toFixed(3)+') '+(100*q(t,.5)).toFixed(2)+' '+(100*q(t,.9)).toFixed(2)+' | '+(100*sh/N).toFixed(2)+' '+(100*q(hd,.5)).toFixed(2)+' '+(100*q(hd,.9)).toFixed(2)+' | '+(100*sb/N).toFixed(2)+' | '+(100*p43/N).toFixed(1)+' '+(100*p46/N).toFixed(1)+' | '+(100*t5/N).toFixed(1)+' | '+(100*h5/N).toFixed(1));
    res.push(st/N);
  });
  return res;
}
// mean tip loss for a band, by quadrature (for solving)
const quad=(m,sd,c,w,h)=>{let a=0,n=0;for(let z=-6;z<=6;z+=.002){const p=Math.exp(-z*z/2);a+=p*tipF(m+sd*z,c,w,h);n+=p;}return a/n;};
for(const sd of [5.9263,8]){
  const base=run(sd,C0,W0,LOSE,'AS IT IS');
  const target=quad(44,sd,C0,W0,LOSE);
  // reading A: width 1, same height, centre solved so band 6's mean is kept
  let lo=40,hi=55;for(let i=0;i<60;i++){const c=(lo+hi)/2;if(quad(44,sd,c,1,LOSE)>target)lo=c;else hi=c;}
  run(sd,(lo+hi)/2,1,LOSE,'NARROW A: width 1, centre moved, band 6 mean kept');
  // reading B: width 1, centre kept, height solved
  const hB=LOSE*target/quad(44,sd,C0,1,LOSE);
  run(sd,C0,1,hB,'NARROW B: width 1, centre kept, height solved');
  // reading C: width 1 and scatter too narrow cannot be done here; a step (width .01) as the limit
  lo=40;hi=55;for(let i=0;i<60;i++){const c=(lo+hi)/2;if(quad(44,sd,c,.01,LOSE)>target)lo=c;else hi=c;}
  run(sd,(lo+hi)/2,.01,LOSE,'LIMIT: a cliff (width .01), centre moved, band 6 mean kept');
}
// the answer's own proposal: scatter 3, width 1: centre so band 6 keeps its mean
{const target=quad(44,5.9263,C0,W0,LOSE);let lo=40,hi=55;for(let i=0;i<60;i++){const c=(lo+hi)/2;if(quad(44,3,c,1,LOSE)>target)lo=c;else hi=c;}
 run(3,(lo+hi)/2,1,LOSE,"ANSWER'S PROPOSAL: scatter 3, width 1, centre moved, band 6 mean kept (as-is value)");}
// curve values
console.log('\ncurve (x sq .89 / bare): tip at 38,40,42,43,44,46.56,50:',[38,40,42,43,44,46.56,50].map(x=>(100*tipF(x,C0,W0,LOSE)).toFixed(1)+'/'+(100*tipF(x,C0,W0,LOSE)/SQ).toFixed(1)).join('  '));
console.log('hands at 5,10,15 short (x sq / bare):',[5,10,15].map(d=>(100*handF(HF-d)).toFixed(1)+'/'+(100*handF(HF-d)/SQ).toFixed(1)).join('  '));
