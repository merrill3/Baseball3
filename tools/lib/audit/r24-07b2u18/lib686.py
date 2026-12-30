# 7b2u18: the 30 judged rows of 684a, the guards and the reads, by the readers already used (671's 20; new674.py's ten; 676's bands and curve; 680's by hand). Ours only: MLB's numbers come from rule684.json or null686.py.
import sys,os,json; HB=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HB+'/../r24-07b2u17',HB+'/../r24-07b2u12',HB]
import lib684; from lib684 import *; from new674 import new,rg; HB=os.path.dirname(os.path.abspath(__file__)); DR=os.environ.get('D','/root/w/r668')
from concurrent.futures import ProcessPoolExecutor as Pool
FITTED=['habit','tries against, left over right']; OLD20=[k for k in JUDGED if k not in FITTED]
TEN=['the foot between tries of one catcher','tries 6 ft or more behind, of 100','feet to go, 5th','feet to go, 95th']+['caught, %+d ft from the mean'%c for c in (-4,-2,0,2,4,6)]; J30=OLD20+TEN
def feet(arm): f=lev5(arm)['feet'] if arm!='who' else .435; rows671.ours.__defaults__=(f,)+rows671.ours.__defaults__[1:]
def tens(Z):                # the ten from season()'s tables (whole or redrawn); {row: (value, sampling error)}
    t=pd.concat([z['t'] for z in Z],ignore_index=True); k=t[t.base==1].reset_index(drop=True); k['sp']=k.v; k['g']=pd.factorize(k.c.astype(str)+'/'+k.y.astype(str))[0]; r=new(k); return {x:r[x] for x in TEN+['feet to go, 25th','feet to go, 75th']}
def _t(z): return tens([z])
def rows30(arm,S):          # {row: (pooled, error: the larger of sampling and the seasons' sd over the root of their number, by season)}: all of 671's rows and the ten
    feet(arm); X=dict(ourrows(DR,arm,S)); Z=[season((DR,arm,s)) for s in S]; a=tens(Z); b=[_t(z) for z in Z]
    X.update({x:[float(a[x][0]),max(float(a[x][1]),float(np.std([q[x][0] for q in b],ddof=1)/len(S)**.5)),[float(q[x][0]) for q in b]] for x in a}); return X
def bands(arm,S):           # as new676.py: tries of 1,000 chances by speed band, tries of 100 by runner
    pw,nc,a=played_who(arm,S); b=band(a.v); k=len(S)**.5; by=np.array([[1000*a.t[(b==i)&(a.y==s)].sum()/a.n_init[(b==i)&(a.y==s)].sum() for i in range(5)] for s in S]); q=a[a.n_init>=162]; cy=np.array([curve(q.t[q.y==s],q.n_init[q.y==s]) for s in S])
    r={'tries, '+BANDS[i]:(pw['band %d'%i],by[:,i].std(ddof=1)/k,list(by[:,i])) for i in range(5)}; r.update({'tries of 100 by runner, '+c:(pw['runner '+c],cy[:,i].std(ddof=1)/k,list(cy[:,i])) for i,c in enumerate(CUR)}); return r
MREL0=22.869517766497463
def byhand(k):              # as new680.py, ordinary tries: feet to go and caught, left less right
    from lib680 import hrows
    pid=lambda k:pd.factorize(k.p.astype(str)+'/'+k.y.astype(str))[0]; h=lambda k:hrows(k.T2,k.d,k.left,pid(k),np.ones(len(k)))['dhand']; q=k[k.left.notna()]; y=[h(z) for _,z in q.groupby('y')]
    def c(k): o=k[k.T2-OM['mean']<6]; z=[o.out[o.left==i] for i in (0,1)]; return 100*(z[1].mean()-z[0].mean()),100*sum(v.mean()*(1-v.mean())/len(v) for v in z)**.5
    a=c(q); return {'by hand: feet to go, left less right, ordinary tries':(h(q),float(np.std(y,ddof=1)/len(y)**.5),y),'by hand: caught, left less right, ordinary tries':(*a,[c(z)[0] for _,z in q.groupby('y')])}
