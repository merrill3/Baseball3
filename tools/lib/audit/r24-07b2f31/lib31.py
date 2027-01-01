# 7b2f31 (700): shared. 696's MLB and ours, ours with rec31.js's rows (the race at second, his feet run, his speed away from second, the flat failure); each ball's choice replayed with a bar. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f27')); from lib27 import *
SC='inf T0_ up_ rdy td2 fl cv tb2 s0 go run spd going car2 ran_ lost_ xf X Z ft tbat away f31 cb cm flat'.split()
def ours31(m,arm):
    o=ours26(arm,m); a=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.s'%(arm,s),'f4').reshape(-1,26) for s in SE]).astype(float); assert len(a)==len(o); o=o.join(pd.DataFrame(a,columns=SC)); r=np.random.default_rng(4); G=lambda v,b:np.round((v-b)/15)*15+b+r.uniform(-7.5,7.5,len(v))
    o['d2']=np.hypot(G(o.x,7)-B2[0],G(o.z,-6.5)-B2[1]); o['chose']=(o.inf==1)&(o.cb==2); o['wild']=o.chose&(o.code==7)&(o.el!=1); o['went']=o.chose&(o.code!=7); o['out2']=o.chose&o.code.isin([5,6])&(o.flat==0); o['turn']=o.code==5; o['out1']=o.code.isin([1,2,3,4]); o['mar']=o.run-o.tb2; o['lostrace']=o.went&~o.out2&(o.flat==0); return o
F1=lambda d:d[(d.bases==1)&(d.outs<2)&d.end.between(1,6)].copy()
def ask(o,k,x):   # each ball's bar under a form, seconds
    return {'a':lambda:x[0]+0*o.td2,'b':lambda:x[0]+x[1]*o.td2/10,'c':lambda:x[0]+x[1]*o.away,'d':lambda:x[0]+0*o.td2}[k]().values
def replay(o,k=None,x=None):   # chance he throws to second
    a=o.mar.values; g=o.went.values*1.; q=(o.f31==1).values&(o.inf==1).values
    w=~o.wild.values*1.
    if k: n=(norm.cdf((a-x[0])/max(x[1],1e-3)) if k=='d' else (a>ask(o,k,x))*1.)*w; g=np.where(q,n,g)
    return g
def race(o): return 1/(1+np.exp(-np.clip(o.mar.values/.07,-30,30)))
