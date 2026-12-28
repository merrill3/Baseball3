# 7b2g1: the mend told on our own touched balls: the same swings, places on the bat and draws, with another place in front, bat's direction and climb; the collision and the direction rule as they are (7b2c's replay.py).   from sim46 import *
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2c'); import replay as RP
from rulepy import *; import re,subprocess
R2=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/arms/r2.json')); H_=dict(whole=1,off=R2['SWING.hit.off'],lose=R2['SWING.hit.edge.lose'],over=0.,top=R2['SWING.hit.top'],keep=R2['SWING.hit.keep'],sprO=R2['SWING.hit.slip'][0],sprp=R2['SWING.hit.slip'][1],gam=2.)
SW=json.loads(subprocess.run(['node','-e',"const B=require('%s/../../load.js').loadCore();const S=B.tune.SWING;console.log(JSON.stringify({near:S.near,map:S.depthMap,reach:S.along.reach,along:S.along,hit:S.hit,k:S.pathLA,loft:S.loft,pull:S.pathPull}))"%os.path.dirname(os.path.abspath(__file__))],capture_output=True,text=True).stdout)
NT='FF SI FC SL ST CU CH FS'.split()
def prep(d):   # each pitch's nearness to the eight types (SWING.near), the timing's inches
    N=SW['near']; g=d.pv.values-d.release_speed.values; h=d.hx.values*np.where(d.tR==1,1,-1); D=np.stack([(((g-N['at'][t][0])/N['sd'][0])**2+((d.vz-N['at'][t][1])/N['sd'][1])**2+((h-N['at'][t][2])/N['sd'][2])**2)/(2*N['tau']**2) for t in NT],1); W=np.exp(D.min(1)[:,None]-D); W/=W.sum(1)[:,None]
    d=d.copy(); d.attrs['W']=W; d['ms']=(np.interp(d.tm,SW['map']['tm'],SW['map']['depth'])-30)*SW['reach']['share']; d['zl']=-d.tlean/2.5; d['xo']=d.x; return d
OLD=dict(pow=.8857,G=1.,by=None,per=C['per'],foot=C['foot'],mean=C['mean'],up=0.,sd=0.,own=0.,cper=.806,cat=0.,cw=1.,ct=0.,cup=1.58,cfoot=0.)
def bats(d,q,seed=11):   # -> front, ad, aa under the levers q
    q={**OLD,**q}; r=np.random.default_rng(seed); z=r.normal(0,1,len(d)); v=86/d.release_speed.values; f=d.front.values+d.ms.values*(q['G']*v**q['pow']-v**.8857)
    if q.get('st'): T0=d.ms.values*q['G']*v**q['pow']; f=f+(np.exp(-q['st']*np.clip(d.xo.values,-2,2))-1)*(T0-q.get('st0',0.))   # a ball topped is met farther from his usual place, one under nearer (x: inches off the ball's middle, minus topped)
    if q['by'] is not None: f=f+d.attrs['W']@np.array(q['by'],float)
    if q.get('by2') is not None: f=f+np.where(d.same.values[:,None],d.attrs['W']*np.array(q['by2'][0]),d.attrs['W']*np.array(q['by2'][1])).sum(1)+np.where(d.R.values,0,d.attrs['W']@np.array(q['left'],float))   # same or other hand; left-handers
    if q.get('mph') is not None: W=d.attrs['W']; f=f+(W@np.array(q['mph']))*np.clip(88-d.release_speed.values,-15,15)+(W@np.array(q['high']))*np.clip(d.z.values-2.4,-1.2,1.2)+(W@np.array(q['inch']))*np.clip(d.ins.values,-1.2,1.2)   # within a kind: speed, height, inside
    ad=q['per']*(d.release_speed.values/88)**q.get('ppow',0.)*(f-28.8)+q['foot']*d.ins.values+q['mean']+q['up']*(d.z.values-2.4)+q['own']*d.zl.values+q['sd']*z
    H=SW['hit']; fix=H['at']+H['per']*(d.front.values-30)+H['up']*(d.z.values-2.55)+H['own']*np.clip(d.dv.values,-16,8)+SW['k']*d.path.values+d.loft.values*SW['loft']; own=d.aa.values-fix   # his Launch rating's noise and the pitch's shape
    aa=d.aa.values+(q['cper']*(f-30)-H['per']*(d.front.values-30))+(q['cup']-H['up'])*(d.z.values-2.55)+q['cfoot']*d.ins.values+q['cat']+(q['cw']-1)*own+q['ct']*z; return f,ad,aa
def replay(d,q,seed=5):
    f,ad,aa=bats(d,q); e=d.assign(aa=aa); 
    if q.get('past'): A=SW['along']; g=lambda v:A['climb']['fall']*np.maximum(0,v-A['climb']['from'])-A['climb']['rise']*np.clip(v-30,-20,20); e['pm']=d.pm+q['past']*(g(f+q.get('padd',1.6))-g(d.front.values+1.6))   # the bat passes over the ball by the new place in front, as SWING.along.climb has it
    o=RP.play(e,seed=seed,up=0.,**H_); la=np.where(np.abs(o.la)>89,np.sign(o.la)*89,o.la); r=np.random.default_rng(seed+1); kept=r.random(len(d))<o.kept.values
    p=land(ad,d.ins.values,la,aa,o.ev.values,d.bat_speed.values,d.release_speed.values,d.R.values,lean=d.lean.values,wild=d.wild.values,seed=seed+2); x=d[['k','t','R','ins','z','b','s','release_speed','bat_speed','batter','y','same','path','lean']].copy(); x['front'],x['ad'],x['aa'],x['la'],x['ev'],x['p'],x['kept']=f,ad+(d.lean.values/C['bat'] if q.get('path') else 0),aa,la,o.ev.values,p,kept
    x['fair']=kept&(np.abs(p)<=45); x['fo']=kept&~x.fair; x.attrs={}; return x
