// prints the working constants of the collision: tune.js with the arm joined3.json over it
const fs=require('fs'),vm=require('vm');
global.B3={};
for(const f of ['util','tune']){ try{ vm.runInThisContext(fs.readFileSync('/home/user/Baseball3/js/core/'+f+'.js','utf8')); }catch(e){ console.log('load',f,e.message); } }
const T=B3.tune; const arm=JSON.parse(fs.readFileSync('/home/user/Baseball3/tools/lib/audit/r24-07b2pt1/arms/joined3.json','utf8'));
const keys=Object.keys(arm);
console.log('arm keys n',keys.length);
const want=/^SWING\.(along|hard|hit|evSd|collision|plateShare|barrelCost|barrelSlip|batSd|batCap|foulLine|radius)/;
for(const k of keys) if(want.test(k)) console.log('ARM',k,JSON.stringify(arm[k]).slice(0,600));
const S=T.SWING;
for(const k of ['along','hard','evSd','collision','plateShare','barrelCost','barrelSlip','batSd','batCap','foulLine','radius']) console.log('TUNE SWING.'+k,JSON.stringify(S[k]));
const H=S.hit; for(const k of Object.keys(H)) console.log('TUNE hit.'+k, JSON.stringify(H[k]).slice(0,300));
console.log('BAT.batSpeed',T.BAT&&T.BAT.batSpeed);
