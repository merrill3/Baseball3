# Where each kind of delivery lets go of the ball, beside where the ENGINE lets go for the same arm angle and Extension (B3.tune.releaseOf): python engine_check.py
# The engine's word wins (docs/overhaul/player-model.md, rules 1 and 3): a gap here is the drawing's to close. Feet; side is toward the throwing arm, from the middle of the rubber; the engine's own spread of side is 0.62.
import subprocess,json,os,numpy as np,motion as M,pitching as Q
D=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(D,*['..']*4)
JS='''const fs=require('fs'),vm=require('vm'),R=process.argv[1]+'/';global.window=global;for(const m of fs.readFileSync(R+'index.html','utf8').matchAll(/src="(js\\/core\\/[^"?]+)/g))vm.runInThisContext(fs.readFileSync(R+m[1],'utf8'));
const r=B3.tune.releaseOf,near=(f,v)=>{let b=[9e9];for(let x=1;x<=99;x+=.1){const e=Math.abs(f(x)-v);if(e<b[0])b=[e,x]}return b[1]};
console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,e])=>{const x=near(v=>r(v,50,0).ext,e),s=near(v=>r(50,v,0).armAngle,a);return{...r(x,s,0),rate:x,slot:s}})))'''
def ours(k):
    J=M.pitch(0,kind=k); w=J['wrB']; h=w+M.unit(J['handB']-w)*5.3; s=J['shB']; return np.degrees(np.arctan2(h[2]-s[2],h[0]-s[0])),h[1]/12,(h[2]+10)/12,h[0]/12
def engine(L): return json.loads(subprocess.run(['node','-e',JS,ROOT,json.dumps([[float(a),float(e)] for a,e in L])],capture_output=True,text=True,check=True).stdout)      # [arm angle, Extension] of each pitcher -> what the engine makes of them
if __name__=='__main__':
    K=list(Q.KINDS) if 'plain' in Q.KINDS else ['plain',*Q.KINDS]; O=[ours(k) for k in K]; E=engine([o[:2] for o in O])
    print('kind        angle        out          up           side         (ours/engine)  Extension rating, Arm Slot')
    for k,o,e in zip(K,O,E): print(f"{k:10} {o[0]:4.0f}/{e['armAngle']:4.0f}   {o[1]:5.2f}/{e['ext']:5.2f}  {o[2]:5.2f}/{e['relZ']:5.2f}  {o[3]:5.2f}/{e['relX']:5.2f}   {e['rate']:14.0f}, {e['slot']:.0f}")
