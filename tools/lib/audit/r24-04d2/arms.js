// 4d2 (743): the lever files: joined2 with one lever more. node arms.js [S]   (S: the size part 2 found; writes pS and pSf)
const fs=require('fs'),path=require('path'),b=JSON.parse(fs.readFileSync(path.join(__dirname,'../r24-07b2pt1/arms/joined2.json')));
const W={unread:0.9577,timingSd:0.9925,square:0.9951},put=(n,p,o,flat)=>{const a=Object.assign({},b,{'PITCH.familiar':Object.assign({points:p},W,o)});if(flat)a['CPU.pitch.times']=[1,1,1];fs.writeFileSync(path.join(__dirname,'arms',n+'.json'),JSON.stringify(a)+'\n');};
const S=process.argv[2]; if(S){put('p'+S,+S);put('p'+S+'f',+S,{},1);}
else{for(const p of [0,1,4,8])put('p'+p,p);put('u4',4,{unread:1});put('t4',4,{timingSd:1});put('q4',4,{square:1});put('p1f',1,{},1);}
