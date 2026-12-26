// A season's errors in the log against the season's fielding lines (state.md 517): node errcount.js SEED
const B3=require('../../load').loadCore(),n={fe:0,E:0,CI:0,err:0,poe:0,sbe:0};let G=0;const sim=B3.game.sim;
B3.game.sim=function(){const g=sim.apply(this,arguments);G++;for(const e of g.log){if(e.fe)n.fe++;if(e.e==='pa'){if(e.res==='E')n.E++;if(e.res==='CI')n.CI++;if(e.err)n.err++;}if(e.e==='poe')n.poe++;if(e.e==='sbe')n.sbe++;}return g;};
const L=B3.league.create(process.argv[2]),Sn=B3.season.create(L,{user:null});B3.season.sim(L,Sn);
let sum=0;
const f=Sn.stats&&Sn.stats.fld?Sn.stats.fld:Sn.fld;const rec=(o)=>{if(Array.isArray(o))return o.forEach(rec);if(o&&typeof o==='object'){if(typeof o.E==='number'&&o.PO!==undefined)sum+=o.E;else Object.values(o).forEach(rec);}};rec(f);
console.log(process.argv[2],'games',G,'log',JSON.stringify(n),'all',Object.values(n).reduce((a,b)=>a+b),'season lines',sum,'keys',Object.keys(Sn).join());
