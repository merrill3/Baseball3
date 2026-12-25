# The numbers that say how a met ball leaves and whether it stays fair: g7's beside the arm's.   python3 count15c.py COPY ARM.json   (a value of the engine's own counts when the arm leaves it)
import json,sys,os,subprocess; H=os.path.dirname(os.path.abspath(__file__)); C,A=sys.argv[1:3]; K='BAT.launchK SWING.launchCurve SWING.launchCurveUnder SWING.launchPow SWING.offCore SWING.costLA SWING.heightLA SWING.attack SWING.depthLA SWING.climb SWING.offLoss SWING.offPow SWING.offUnder SWING.chaseOff SWING.foulLoss SWING.launchBase SWING.foulBack SWING.foulPow SWING.foulRef SWING.foulSpeedShare SWING.fairShare SWING.timeFoul SWING.rollOver SWING.pathFade'.split()+['TYPE.%s.lift'%t for t in 'FF SI FC SL ST CU CH FS'.split()]+['SWING.near.by.'+k for k in('lift','core','loss')]
js="global.window=undefined;const fs=require('fs');global.B3={};const v=require('vm');v.runInThisContext(fs.readFileSync(process.argv[1]+'/js/core/tune.js','utf8'));console.log(JSON.stringify(B3.TUNE||B3.tune||B3.T||B3))"
t=json.loads(subprocess.run(['node','-e',js,C],capture_output=True,text=True,check=True).stdout); g=json.load(open(H+'/../r24-04b18b/arms/g7.json')); n=lambda o:sum(n(v) for v in(o.values() if isinstance(o,dict) else o)) if isinstance(o,(dict,list)) else int(o not in(None,False,0) and not isinstance(o,str))
def find(root,path):
    for k in path.split('.'):
        root=root.get(k) if isinstance(root,dict) else None
        if root is None: return None
    return root
def val(arm,k):
    if k in arm: return arm[k]
    if k.startswith('SWING.near.'): return find(arm.get('SWING.near',{}),k[11:])
    return find(t,k)
b={k:n(val(g,k)) for k in K}; print('g7:',sum(b.values()),{k:v for k,v in b.items() if v}); a=json.load(open(A)); h=a['SWING.hit']; print('arm: SWING.hit',n(h),'aim',n(a['SWING.near']['by']['aim']),'loss by type',n(a['SWING.near']['by']['loss']),'launchK (the rating) 1 | total',n(h)+n(a['SWING.near']['by']['aim'])+n(a['SWING.near']['by']['loss'])+1)
