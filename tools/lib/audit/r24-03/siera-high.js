// The highest SIERA after 20 days, any innings: node siera-high.js COPY LEAGUE...
const path=require('path'),d=path.resolve(process.argv[2]),B3=require(d+'/tools/lib/load.js').loadCore();
for(const s of process.argv.slice(3)){const L=B3.league.create(+s),S=B3.season.create(L,{user:'NYB'});B3.season.sim(L,S,{to:20});const tb=B3.library.table(L,S,{kind:'pitching',set:'diagnostics',qualified:false});
const v=tb.rows.filter(r=>r.v.siera!=null).map(r=>[r.v.siera,S.pit[r.id].BF,r.id,S.pit[r.id]]).sort((a,b)=>b[0]-a[0]);console.log(d.slice(-9),'league',s,'pitchers',v.length,'over 12:',v.filter(x=>x[0]>=12).length,'highest',v.slice(0,2).map(x=>x[0].toFixed(2)+' (BF '+x[1]+', BB '+x[3].BB+', K '+(x[3].K??x[3].SO)+')').join(', '));}
