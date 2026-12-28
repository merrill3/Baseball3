# 7b2r6 part 2: first to third under two out through the built rule, his error E and the throw's unseen luck U free, with start d and ask a.   from airlib import *
from joint import *
B0=dict(d=0.,S=.75,U=.34,E=.23,a=0.); LOW=dict(S=.05,U=.02,E=.05)
def jumped(x,CK=None):   # reader's margin on the built clock, `jump` .16 in it (a ball that clearly drops); CK: turn pick of another clock
    c=start(x,PS)[3]; x=x.copy(); 
    if CK: P=dict(PS,ramp=(30.,120.,CK['turn']),rel=CK['pick']); x['m']=spare(x,P)
    x['m']=x.m+np.where((c==2)&(x.outs<2),.16,0.)+np.where(x.outs==2,.15,0.); return x
def mlbs(CK=None): q=pd.read_pickle('/root/w9/q-g4x.pkl'); return jumped(prep_(q[(q.kind=='s13')&(q.full==0)]),CK)
def ourss(arm,S,D,CK=None):
    O,ab,n=tossed(arm,S,D); O=O[O.kind=='s13']; x=prep_(build(O[['ab','id','kind','outs','occ','pos','L','v','vb','arm','tried','out','tru','est','la','p','seed','goal','nb']].assign(occ=O.occ.astype(int),full=0),tosses(ab,n),r)); return jumped(x,CK)
class A3(D3):
    def ll(s,p): h,sf,o=s.parts(p['d'],p['S'],p['U'],p['E'],p['a']); return np.log(np.clip(np.where(s.t==0,h,np.where(s.o==1,o,sf)),1e-6,1))
def solve2(x,free,hold={},it=25):
    p=dict(B0,**hold); l=x.ll(p); L0=l.sum()
    for k in range(it):
        G=np.empty((len(l),len(free)))
        for i,n in enumerate(free): q=dict(p); q[n]+=.03; a=x.ll(q); u=q[n]; q[n]=max(LOW.get(n,-9),p[n]-.03); G[:,i]=(a-x.ll(q))/(u-q[n])
        A=G.T@G; st=np.linalg.solve(A+1e-3*np.diag(np.diag(A)),G.sum(0)); st=np.clip(st,-.3,.3); t=1.
        while t>.02:
            q=dict(p); 
            for n,v in zip(free,st*t): q[n]=max(LOW.get(n,-9),q[n]+v)
            l2=x.ll(q)
            if l2.sum()>L0: break
            t/=2
        else: break
        dl=l2.sum()-L0; p,l,L0=q,l2,l2.sum()
        if dl<.01: break
    return p,L0,dict(zip(free,np.sqrt(np.diag(np.linalg.pinv(A)))))
KIND2=(('air, under two out',lambda d:(d.la>=10)&(d.outs<2)),('ground, under two out',lambda d:(d.la<10)&(d.outs<2)),('two out',lambda d:d.outs==2))
FITS=(('E',),('U',),('E','U'),('d','a'),('E','U','d','a'),('S','E','U','d','a'))
EDG=(-9,-.4,0,.4,.8,9)
def bands(x,p,say=None):   # by the reader's mean seconds to spare: tries of 100, outs of 100 tries: made, told by p
    h,sf,o=x.parts(p['d'],p['S'],p['U'],p['E'],p['a']); m=x.mm; R=[]
    for a,b in list(zip(EDG[:-1],EDG[1:]))+[(-9,9)]: k=(m>=a)&(m<b); R.append((k.sum(),100*x.t[k].mean(),x.t[k].sum(),x.o[k].sum(),100*x.o[k].sum()/max(1,x.t[k].sum()),100*(1-h[k]).mean(),100*o[k].sum()/(sf+o)[k].sum()))
    return R
def make(d,bt): x=A3(d,bt); w=d.assign(w_=1-d.pc); w['w_']/=w.groupby('id').w_.transform('sum'); x.mm=(w.w_*w.m).groupby(w.id).sum().loc[x.u].values; return x
