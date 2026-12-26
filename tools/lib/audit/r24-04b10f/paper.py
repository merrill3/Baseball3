# Our recorded swings (rec.js here) with W2's swing, and a new cost of being mistimed for each hitter: misses by direction for each trait, beside MLB's (part1.py), and hitters' true spread of misses.
from swings import *; from scipy.special import ndtr; import json,sys,ours
A=json.load(open('/home/user/Baseball3/tools/lib/audit/r24-04b10d/arms/w2.json')); COL='s b t in_ z v tm mean sd reach r ev la pull bat id con mph path hl track brk game own'.split()
PM=dict(at=[1.75,2.5,3.2],fast=[.0497,.049,.1584],slow=[.204,.096,.1])
def read(*f):
    L=[]
    for i,p in enumerate(f): a=np.fromfile(p,np.float32).reshape(-1,24).astype(float); d=pd.DataFrame(a,columns=COL); d['id']+=i*1e6; d['game']+=i*1e5; L.append(d)
    d=pd.concat(L,ignore_index=True)
    for c in 's b t r id game'.split(): d[c]=d[c].astype(int)
    d.loc[(d.r==2)&(d['pull'].abs()>45),'r']=1; d['miss']=d.r==0; d['g']=GR[d.t.values]; d['c']=cell(d); d['ad']=ours.point(d,d.tm.values); return d
def off(d,a=A,k=None):
    "the where error's middle and spread as a miss counts them, inches"
    P=a['SWING.pass']; i=(d.g.values>0)*1; k=np.array([a['SWING.noStrike'],a['SWING.oneStrike'],a['SWING.twoStrike']]) if k is None else np.array(k); sd=d.sd.values
    return np.array(P['mid'])[i]+np.array(P['share'])[i]*d['mean'].values, sd*k[d.s.values]*(sd/np.array(P['sd'])[d.g.values])**P['wider']
def pmiss(d,a=A,f=1.,sf=1.,cost=None,lift=0.,k=None):
    "f: the hitter's own share of the cost; sf: of the spread; lift: reach, log"
    M=a['SWING.mistime']; i=(d.g.values>0)*1; m,S=off(d,a,k); S=S*sf; x=(d.tm.values-np.array(M['at'])[i])/80; R=d.reach.values*np.exp(lift-np.array(cost if cost is not None else M['cost'])[i]*f*x*x); return np.where(abs(d.tm.values)>80,1.,1-(ndtr((R-m)/S)-ndtr((-R-m)/S)))
E_=np.array([-91,-40,-30,-20,-10,0,10,20,30,91])
def cells(d):
    d['db']=np.clip(np.digitize(d.ad.values,E_)-1,0,8); return ((d.t*3+d.s)*49+np.clip(np.digitize(d.z.values,ZB),0,6)*7+np.digitize(d.in_.values,XB))*9+d.db
def slopes(d,y,Z):
    "log-odds a unit of each column of Z at the same place, type, strikes and direction, by group and direction"
    k=cells(d).values; N=np.bincount(k); e=(np.bincount(k,y)/np.maximum(N,1))[k]; ok=N[k]>=8; w=e*(1-e); r=y-e; out={}
    for i in range(3):
        for b in range(9):
            q=ok&(d.g.values==i)&(d.db.values==b); X=Z[q]-np.average(Z[q],axis=0,weights=w[q]+1e-9) if q.sum()>300 else None
            out[i,b]=np.linalg.solve((X*w[q][:,None]).T@X,X.T@r[q]) if X is not None else np.full(Z.shape[1],np.nan)
    return out
def spread(d,p,n=600):
    "true sd of hitters' misses a swing, points (halves by game when p is what happened; plain when p is the paper's chance, n swings or more)"
    q=pd.DataFrame(dict(i=d.id.values,h=d.game.values%2,p=p)); G=q.groupby(['i','h']).p.agg(['mean','size']).unstack().dropna(); G=G[(G['size'][0]+G['size'][1])>=n]; return 100*np.cov(G['mean'][0],G['mean'][1])[0,1]**.5,len(G)
