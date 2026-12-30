# 7b2u16: 680's emulator rows with this folder's arms first; the hand's cost (leftCost) in the judged chance; the spread in gain read as the seasons' reader reads it.
import sys,os,json; H9=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H9+'/../r24-07b2u15',H9]
import lib680 as L0; from lib680 import *; H9=os.path.dirname(os.path.abspath(__file__)); _l8=lev8
def lev9(n): f='%s/arms/l%s.json'%(H9,n); return dict(dict(adapt=.8,hold=0.,lead=[12.,18.],path=90.,at=1.),**json.load(open(f))) if os.path.exists(f) else _l8(n)
for m in (L0,E6,rows671,rows671.E0,lib673,read671,sys.modules['lib676']): m.lev=m.lev5=lev9
lev5=lev9; L6=__import__('lib662'); KAP=.602
def goes(c,H,A,l):              # rows of A and their weights in goes; leftCost: seconds off the judged margin alone, second, a left-hander
    k=l.get('leftCost',0.); c.attrs.pop('K10',None); e,w,o=both(c,H,A,l)
    if k:                       # a judged margin sooner by k: the jump is judged k slower, the start itself untouched
        q=1.05-l['hold']*c.hz.values; j=c.copy(); j['cov']=np.maximum(q+c.fl+c.xfer+c.thr,c['cov'])-k*c.left; j['fl']=-9.; w=np.r_[E0.emu(j,l,1)['g0']*mult(l['when'],c,0),w[len(c):]]
    return e,w
def drawn(k,x,w,n=20,seed=682): # noise(), the seasons' reader and MLB's, on tries drawn from the emulator's weights: mean over draws, one draw's scatter
    rng=np.random.default_rng(seed); r=[]
    for _ in range(n):
        t=rng.poisson(w*KAP); i=np.flatnonzero(t); N=np.bincount(k[i],t[i]); q=N>0; m=np.bincount(k[i],t[i]*x[i],len(N)); r.append(noise(m[q]/N[q],N[q])[0])
    return np.mean(r),np.std(r)
