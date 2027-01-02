// Levers for a scratch copy of the engine: LEVERS='{"SWING.x":1}' B3_TWEAK=<this file> node tools/audit.js engine-cache .. (run in the copy; tools/lib/load.js).
// A lever's last name must appear in the copy's js/ or in a hook loaded with -r: an unknown one stops the run, where the engine would silently ignore it (state.md 496l).
const fs=require('fs'),path=require('path'); let text='';
function known(n){ if(!text){const d=path.join(process.cwd(),'js/core'); for(const f of fs.readdirSync(d)) text+=fs.readFileSync(path.join(d,f),'utf8'); for(const f of Object.keys(require.cache)) if(/[\\/]r24-[^\\/]+[\\/][^\\/]+\.js$/.test(f)) text+=fs.readFileSync(f,'utf8');} return new RegExp('\\b'+n+'\\b').test(text); }
// A malformed ERR.bases or ERR.steal is refused (step 7b2y3d3): the engine reads one silently (shares under 1 go to the last entry, a missing chance is no chance). The message names the lever and the place.
const isP=(x)=>typeof x==='number'&&x>=0&&x<=1, isMap=(x)=>!!x&&typeof x==='object'&&!Array.isArray(x), sum=(v)=>v.reduce((s,x)=>s+x,0);
function bases(W){
  const no=(at,why)=>{throw new Error('ERR.bases'+at+': '+why);};
  if(!isMap(W))no('','not a map of kinds');
  for(const q in W){
    if(['fumble','wild','catch','dropOut','dropIn'].indexOf(q)<0)throw new Error('no kind '+q+' under ERR.bases');
    if(!Array.isArray(W[q])||W[q].length!==2)no('.'+q,'not two out states (under two out, two out)');
    for(let o=0;o<2;o++){
      const S=W[q][o]; if(!Array.isArray(S)||S.length!==8)no('.'+q+'['+o+']','not eight base states');
      for(let occ=0;occ<8;occ++){
        const L=S[occ], at='.'+q+'['+o+']['+occ+']'; if(!Array.isArray(L)||!L.length)no(at,'no endings');
        L.forEach((r,i)=>{
          const a=at+'['+i+']'; if(!Array.isArray(r)||r.length!==5)no(a,'not [share, batter, from first, from second, from third]');
          if(!isP(r[0]))no(a,'the share is '+r[0]);
          if([1,2,3,4].indexOf(r[1])<0)no(a,'the batter ends at '+r[1]);
          let last=r[1]; // where the nearest player behind ended
          for(let b=1;b<=3;b++){
            const e=r[b+1]; if(!(occ>>(b-1)&1)){if(e!==null)no(a,'a runner from base '+b+', where nobody was');continue;}
            if([1,2,3,4].indexOf(e)<0)no(a,'the runner on base '+b+' ends at '+e);
            if(e<b)no(a,'the runner on base '+b+' goes back to '+e);
            if(e<last)no(a,'the runner on base '+b+' ends at '+e+', passed by the player behind at '+last);
            if(e===last&&e<4)no(a,'two players end on base '+e);
            last=e;
          }
        });
        const s=sum(L.map((r)=>r[0])); if(Math.abs(s-1)>1e-6)no(at,'the shares sum to '+s);
      }
    }
  }
}
function steal(W){
  const no=(at,why)=>{throw new Error('ERR.steal'+at+': '+why);};
  const list=(v,n,at)=>{if(!Array.isArray(v)||v.length!==n||!v.every(isP))no(at,'not '+n+' shares');if(Math.abs(sum(v)-1)>1e-3)no(at,'the shares sum to '+sum(v));};
  if(!isMap(W))no('','not a map');
  if(!Array.isArray(W.p)||W.p.length!==3||!W.p.every(isP))no('.p','not three chances (second with third empty, second with third taken, third)');
  list(W.alone,2,'.alone'); list(W.third,3,'.third');
  if(!Array.isArray(W.who)||W.who.length!==2||!W.who.every(isMap))no('.who','not two maps (second, third)');
  W.who.forEach((m,i)=>{const K=Object.keys(m);for(const q of K)if(['C','P','2B','3B','SS'].indexOf(q)<0)no('.who['+i+']','no position '+q);list(K.map((q)=>m[q]),Math.max(1,K.length),'.who['+i+']');});
}
module.exports=function(B3){const l=JSON.parse(process.env.LEVERS||'{}');for(const k in l){const p=k.split('.'),z=p.pop();let o=B3.tune;for(const x of p)o=o&&o[x];if(!o||typeof o!=='object'||!known(z))throw new Error('no lever '+k);if(k==='ERR.bases'&&l[k])bases(l[k]);if(k==='ERR.steal'&&l[k])steal(l[k]);o[z]=l[k];}if(B3.tune.moveClear)B3.tune.moveClear();};
