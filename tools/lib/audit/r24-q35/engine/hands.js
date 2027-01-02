// (2) the hands: the answer's own arithmetic, and an ORDER-OF-MAGNITUDE bound on the spread of place on the bat. The curve below is MY reading of the
// answer's words (chosen before numbers): gradient 2.4 mph of bat an inch both ways; q flat from -2 to +3.5; past -2 an extra g an inch so that the
// whole loss at -5 is 20 or 27 of 100; past +3.5 a cliff rising linearly to .40 at +5.5 and staying.
const K=1.027566*1.2242, TOP=109, GR=2.4*K/TOP; // share of exit speed an inch
console.log('2.4 mph an inch = '+(2.4*17.6).toFixed(1)+' rad/s; x5 in = 12 mph of bat = '+(12*K).toFixed(1)+' mph of exit speed by our top formula = '+(100*12*K/TOP).toFixed(1)+' of 100 of a '+TOP+' top; an inch: '+(100*GR).toFixed(2)+' of 100');
console.log('sweet spot at 72 mph turns about a point '+(72*17.6/(2.4*17.6)).toFixed(0)+' in away (bat 34 in, sweet spot 28 from the knob)');
const L=(z,at5)=>{const g=(at5-5*GR)/3;let l=-GR*z;if(z<-2)l+=g*(-2-z);if(z>3.5)l+=Math.min(.4,.4*(z-3.5)/2);return Math.min(.9,l);};
for(const at5 of [.20,.27]) console.log('answer curve (at -5: '+at5+'): z -8,-6,-5,-4,-3,-2,-1,0,2,3.5,4.5,5.5: '+[-8,-6,-5,-4,-3,-2,-1,0,2,3.5,4.5,5.5].map(z=>(100*L(z,at5)).toFixed(1)).join(' '));
const ours=(d)=>.1174*Math.pow(d/10,1.82);
// (b) if our 5.9263 latent = place on the bat (SD sb) + the hands' reach (the rest, free of loss), independent: mean loss the answer's curve gives at a latent shortfall d
const gauss=(f,m,s)=>{let a=0,n=0;for(let u=-6;u<=6;u+=.01){const p=Math.exp(-u*u/2);a+=p*f(m+s*u);n+=p;}return a/n;};
console.log('\n(b) mean loss by the answer\'s curve at a LATENT shortfall d, if place on the bat has SD sb inside our 5.93 (against its own mean loss at d=0), beside ours (bare)');
for(const at5 of [.20,.27]) for(const sb of [2.5,3,3.5,5.9263]){const r=sb*sb/(5.9263*5.9263),sc=sb*Math.sqrt(Math.max(0,1-r));
  console.log(' at5 '+at5+' sb '+sb+': '+[0,5,10,15].map(d=>'d'+d+' '+(100*(gauss(z=>L(z,at5),-d*r,sc)-gauss(z=>L(z,at5),0,sc))).toFixed(1)).join('  ')+'   | ours: d5 '+(100*ours(5)).toFixed(1)+' d10 '+(100*ours(10)).toFixed(1)+' d15 '+(100*ours(15)).toFixed(1));}
// (c) order of magnitude: what SD of place on the bat the answer's curve allows. z ~ N(mu, s).
// MLB, launch 10 to 25, bands 4 and 5: mean speed lost .113 and .112 (ALL causes), hard 61.7 and 63.3 of 100. Hard needs loss under 1 - 95/top; top ~ N(108, 6).
let sd=99;const rnd=()=>{sd|=0;sd=sd+0x6D2B79F5|0;let t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
const norm=()=>{let u=0;while(u===0)u=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*rnd());};
console.log('\n(c) place alone, the answer\'s curve: s | mu | mean loss of 100 | hard of 100 with NO other loss | hard with another loss, exponential mean .05');
for(const at5 of [.20,.27]) for(const s of [1.5,2,2.5,3,3.5,4,5,5.9263]) for(const mu of [0,1]){const N=2e5;let m=0,h=0,h2=0;for(let i=0;i<N;i++){const l=L(mu+s*norm(),at5),top=108+6*norm();m+=l;if(top*(1-l)>=95)h++;if(top*(1-l)*(1+.05*Math.log(1-rnd()))>=95)h2++;}
  console.log(' at5 '+at5+' s '+s+' mu '+mu+' | '+(100*m/N).toFixed(1)+' | '+(100*h/N).toFixed(1)+' | '+(100*h2/N).toFixed(1));}
