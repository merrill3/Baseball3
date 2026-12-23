// Close pictures of the live player from four sides at nine moments: node tools/poses.js OUTDIR (about 20 s; needs Playwright's Chromium)
const{chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:480,height:560},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/../live/index.html');await p.addStyleTag({content:'#pad,#read{display:none!important}'});await p.waitForTimeout(1500);
for(const m of ['swing','pitch'])for(const [n,y] of [['side',0],['front',66],['behind',-76],['back',180]])for(const t of m=='swing'?[-1.0,-.5,-.15,0,.3]:[-1.2,-.15,0,.4]){
await p.evaluate(([m,y,t])=>{const S=LIVE.S;S.play=false;S.show='one';S.move=m;S.who='plain';S.t=t;S.yaw=y;S.tilt=2;S.zoom=1.25;LIVE.draw()},[m,y,t]);await p.waitForTimeout(250);await p.screenshot({path:`${process.argv[2]}/h_${m}_${n}_${t}.png`})}await b.close()})()
