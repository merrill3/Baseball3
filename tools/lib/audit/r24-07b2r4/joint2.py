# 7b2r4 (561): joint61.py's fit again with the published turn at a base (.33 a base), and the recovery test: MLB's plays given made-up runners whose clocks are known; the same fit must give them back.   python3 -W ignore joint2.py
from joint61 import *
T0=np.array([.40,.05,.45,.30,.30,np.log(.5),np.log(.65),np.log(.33),np.log(.17),-6,.1,-.05,.3,.55,-.15,.5])
def one(a):
    n,ys,eff,sim=a; P=dict(P0,one=True,ramp=(30.,120.,0.),tau=.74,turn=.33,eff=eff); D=load(ys,P)
    if sim is not None:
        g=np.random.default_rng(sim); S=np.exp(T0[5:7]); E=np.exp(T0[7:9])
        for i,(k,o,d,m0,r) in enumerate(D):
            hm=TO[k]==4; h=k[0]!='f'; m=m0+(T0[0] if hm else T0[1])+T0[2]*r+T0[3]*h; ix=np.arange(len(d.w)); key=d.inv+0.; u=g.random(len(ix))**(1/np.maximum(d.w,1e-9)); od=np.lexsort((u,key)); last=np.r_[key[od][1:]!=key[od][:-1],True]; pick=od[last]
            M=m[pick]+S[int(h)]*g.standard_normal(d.n); go=M+E[int(hm)]*g.standard_normal(d.n)>T0[10+i]; ou=g.random(d.n)>1/(1+np.exp(-np.clip(M/.07,-60,60))); d.t=go*1.; d.o=(go&ou)*1.
    return say(*fit(D,'one'),n)
if __name__=='__main__':
    A,B=(2024,2025),(2026,); J=[('24-25, full arm on hits',A,1.,None),('24-25, our pace on hits',A,.55,None),('2026, full arm',B,1.,None),('2026, our pace',B,.55,None)]+[('MADE UP %d (true +.40 +.05 .45 | +.30 | .50 .65 | .33 .17)'%i,A,1.,i) for i in range(4)]
    with Pool(4) as p:
        for r in p.imap(one,J,1): print(r,flush=True)
