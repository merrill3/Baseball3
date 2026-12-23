// The still picture for look 1: node still.js OUT.png (needs Playwright's Chromium)
const{chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1100,height:640},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/index.html');await p.addStyleTag({content:'#pad,#read{display:none!important}'});await p.waitForTimeout(500);
await p.evaluate(()=>{const S=LIVE.S;S.play=false;S.show='two';S.who='plain';S.t=-.145;S.zoom=1.05;S.LAG=.215;LIVE.draw()});await p.waitForTimeout(800);await p.screenshot({path:process.argv[2]});await b.close()})()
