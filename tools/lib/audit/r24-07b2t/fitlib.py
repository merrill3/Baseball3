# 7b2t: cells, deviance, the search.   from fitlib import *
from bench import *
from multiprocessing import Pool
D_='/root/w9/t657/'; NM_=('X','E','C','D','T'); LO=np.array([.0,.02,-.4,0.,.4]); HI=np.array([2.,1.5,1.6,1.5,1.6]); ANS=dict(X=(.6,1.),E=(.35,.5),C=(.45,.65),D=(.4,.6),T=(.7,1.05))
FLD=((7,'left'),(8,'center'),(9,'right')); DEP=((0,290,'under 290'),(290,320,'290 to 320'),(320,999,'320 up'))
def cells(f,S1,sing=None):   # name -> (kind, rows)
    o=[]; s2=f.st.isin(['2nd & 3rd','full, from 2nd']).values; r=f.far.values
    for i,n in FLD:
        for a,b,t in DEP: o.append(('second, %s %s'%(n,t),0,s2&(f.pos.values==i)&(r>=a)&(r<b)))
    for st,n in (('1st & 3rd','first, third ahead'),('1st & 2nd','first, second ahead')):
        for a,b,t in DEP: o.append(('%s, %s'%(n,t),0,(f.st==st).values&(r>=a)&(r<b)))
    for tw,t in ((0,'under two'),(1,'two out')):
        for i,n in FLD: o.append(('single, %s, %s'%(t,n),1,((S1.outs==2)==bool(tw)).values&(S1.pos0==i).values&~((S1.full==1)&(S1.outs==2)).values))
    return o
class Data:
    def __init__(s,ys,at=50.,noise=0.,seed=0,out='out2425.pkl',hold=False,draws=4,cond=True):
        s.cond=cond   # singles: only those where the lead scored (the mend after ctl2.txt: under two out in the air the bench sends the lead home on 58 of 100 where MLB does on 46)
        F1,F2=pd.read_pickle(D_+'cov.pkl'); F1=F1[F1.y.isin(ys)&(F1.st!='full, from 1st')].reset_index(drop=True); F2=F2[F2.y.isin(ys)].reset_index(drop=True); F2=F2.assign(pos0=F2.pos)
        if not hold: O1,O2=pd.read_pickle(D_+out); O1,O2=O1.set_index('id').drop(columns='y'),O2.set_index('id').drop(columns='y'); s.o1=O1.loc[F1.id]
        f=flies(F1,at,noise,np.random.default_rng(seed)); s.all=f
        if not hold: k=(s.o1.lead=='made').values; f=f[k].reset_index(drop=True); s.go1,s.out1=s.o1.go.values[k],s.o1.bout.values[k]
        s.f=f; s.h=hits_(F2.drop(columns='pos0'),at,draws); u=np.unique(s.h.id.values); s.S1=F2.set_index('id').loc[u].reset_index()
        if not hold: q=O2.loc[u]; s.o2=q; s.out2=((q.e1==0)&(q.ob1<4)).values*1.; s.go2=((q.e1>=3)|(q.e1==0)).values*1.
        s.c=cells(s.f,s.S1)
        if not hold and s.cond: mk=(s.o2.e2==4).values; s.c=[(n,j,k&mk if j else k) for n,j,k in s.c]
        if not hold: s.n=np.array([k.sum() for _,_,k in s.c]); s.g=np.array([(s.go1,s.go2)[j][k].sum() for _,j,k in s.c]); s.o=np.array([(s.out1,s.out2)[j][k].sum() for _,j,k in s.c])
        s.side=np.array([j for _,j,_ in s.c])
    def pred(s,p): a,b=fly(p,s.f),hit(p,s.h); return np.array([(a['go'],b['cgo' if s.cond else 'go'])[j][k].sum() for _,j,k in s.c]),np.array([(a['o'],b['co' if s.cond else 'o'])[j][k].sum() for _,j,k in s.c])
    def dev(s,p,g=None,o=None,use=None):
        if (p<LO).any() or (p>HI).any(): return 1e6+1e4*np.abs(p-np.clip(p,LO,HI)).sum()
        G,O=s.pred(p); return devs(G,O,s.g if g is None else g,s.o if o is None else o,s.n)[:,slice(None) if use is None else use].sum()
def devs(G,O,g,o,n):
    G=np.clip(G,.02,n-.02); O=np.maximum(O,.02); l=lambda a,b:np.where(a>0,a*np.log(np.maximum(a,1e-9)/b),0.); return np.array([2*(l(g,G)+l(n-g,n-G)),2*(l(o,O)-(o-O))])
ST_=[np.array(x) for x in ((.8,.4,.3,.3,.8),(1.1,.7,.5,.1,.9),(.5,.2,.1,.6,.7),(.9,.3,.0,.0,1.2))]
def search(f,starts=ST_,n=450):   # best of several starts
    b=None
    for x in starts:
        q,v=nm(f,x,n,.15,.01); q,v=nm(f,q,n,-.07,.004)
        if b is None or v<b[1]: b=(q,v)
    return b
def cov(s,p,use=None,h=.03):   # information from the expected counts' slopes
    J=[];
    for i in range(5):
        e=np.eye(5)[i]*h; a,b=np.clip(p+e,LO,HI),np.clip(p-e,LO,HI); (Ga,Oa),(Gb,Ob)=s.pred(a),s.pred(b); J.append(np.r_[Ga-Gb,Oa-Ob]/(a-b)[i])
    G,O=s.pred(p); G=np.clip(G,.02,s.n-.02); w=np.r_[s.n/(G*(s.n-G)),1/np.maximum(O,.02)]; 
    if use is not None: w=w*np.r_[use,use]
    J=np.array(J); return np.linalg.pinv(J@(w[:,None]*J.T)+1e-9*np.eye(5))
def slopes(s,p,h=.03):
    J=[]
    for i in range(5): e=np.eye(5)[i]*h; a,b=np.clip(p+e,LO,HI),np.clip(p-e,LO,HI); (Ga,Oa),(Gb,Ob)=s.pred(a),s.pred(b); J.append(np.r_[Ga-Gb,Oa-Ob]/(a-b)[i])
    return np.array(J)
def score(s,p0,g=None,o=None,use=None,fix=(),it=12):   # Fisher scoring inside the bounds; fix: unknowns held where p0 has them. Returns place, deviance
    g=s.g if g is None else g; o=s.o if o is None else o; U=np.ones(len(s.n)) if use is None else np.asarray(use)*1.; dv=lambda P:(devs(P[0],P[1],g,o,s.n)*U).sum(); p=np.clip(np.array(p0,float),LO,HI); P=s.pred(p); v=dv(P); fr=np.array([i for i in range(5) if i not in fix])
    for _ in range(it):
        J=slopes(s,p)[fr]; G=np.clip(P[0],.02,s.n-.02); O=np.maximum(P[1],.02); w=np.r_[s.n/(G*(s.n-G)),1/O]*np.r_[U,U]; r=np.r_[g-G,o-O]; A=J@(w[:,None]*J.T); st=np.linalg.solve(A+np.diag(.01*np.diag(A)+.05),J@(w*r)); t=1.; ok=False
        while t>.05:
            q=p.copy(); q[fr]=np.clip(q[fr]+np.clip(t*st,-.4,.4),LO[fr],HI[fr]); Q=s.pred(q); u=dv(Q)
            if u<v-1e-3: ok=True; break
            t/=2.5
        if not ok: break
        d=v-u; p,P,v=q,Q,u
        if d<.02: break
    return p,v
def best(s,starts=ST_,**k): r=[score(s,x,**k) for x in starts]; return min(r,key=lambda z:z[1])
