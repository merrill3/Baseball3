// Season totals from a root (a salted copy for 901 up): node totals.js ROOT SEED
const [root,seed]=process.argv.slice(2);const B3=require(root+'/tools/lib/load').loadCore();if(+seed>900)B3.SALT='loose21b:'+seed+'-';
const c={g:0,bip:0,fair:0,H:0,HR:0,d2:0,d3:0,gb:0,gbh:0,dp:0,foul:0,err:0,r:0,k:0,bb:0};const ip=B3.ball.inPlay;
B3.ball.inPlay=function(g,x,s){const p=ip(g,x,s);c.bip++;if(p.foul){c.foul++;return p;}const h={'1B':1,'2B':1,'3B':1,HR:1}[p.code];c.fair++;if(h)c.H++;if(p.code==='HR')c.HR++;if(p.code==='2B')c.d2++;if(p.code==='3B')c.d3++;if(p.code==='E')c.err++;if(x.la<10){c.gb++;if(h)c.gbh++;}
 const o=(p.batter===0?1:0)+p.runners.filter(v=>v===0).length;if(o>1)c.dp++;return p;};
let F=0,X=0;const sim=B3.game.sim;B3.game.sim=function(){const g=sim.apply(this,arguments);c.g++;for(const e of g.log){if(e.r==='F')F++;else if(e.r==='X')X++;}c.r+=g.teams[0].runs+g.teams[1].runs||0;return g;};
const L=B3.league.create(+seed>900?'loose21b:'+seed:seed),Sn=B3.season.create(L,{user:null});B3.season.sim(L,Sn,undefined);const t=2*c.g,f=(x)=>(x/t).toFixed(3);
let AB=0,H=0,K=0,PA=0,R=0;try{const b=B3.stats.constants(L,Sn).bat;AB=b.AB;H=b.H;K=b.K;PA=b.PA;R=b.R;}catch(e){}
console.log(require('path').basename(root),seed,'games',c.g,'fouls in play code',c.foul,'fair',c.fair,'HR',f(c.HR),'2B',f(c.d2),'3B',f(c.d3),'1B',f(c.H-c.HR-c.d2-c.d3),'H',f(c.H),'fouls % of contact',(100*F/(F+X)).toFixed(2),'gbH',(c.gbh/c.gb).toFixed(4),'multi-out',f(c.dp),'R',f(R),'AVG',(H/AB).toFixed(4),'K%',(100*K/PA).toFixed(2));
