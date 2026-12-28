// 7b2h3 (563): where the first hop of a low ball lands, and how fast it goes in, by exit speed and launch.   node first.js COPY
const path=require('path'),B3=require(path.resolve(process.argv[2],'tools/lib/load.js')).loadCore();B3.tune.BALL.low={spin:true,height:2.4,over:[10,20]};B3.tune.BALL.ground={spin:[-5314,-158,138.8,53.9],spinEnds:[-6000,9000],loss:.15,roll:6};
for(const ev of [50,60,70,85,100,108])console.log(ev+' mph: '+[-60,-45,-30,-25,-20,-15,-10,-5,0,5].map(la=>{const f=B3.ball.flight({ev,la,sp:0},null);return la+': '+(f.land?f.land.r.toFixed(0):'?')+' ft';}).join(', '));
