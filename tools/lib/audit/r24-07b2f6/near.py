# 7b2f6 (567), 5e: the leftover without cells: each of our season's low balls beside the tossed balls nearest to it (speed, launch, the way it leaves the bat, the bat's climb, hand, park's place out).   python3 -W ignore near.py ARM-3 SEASON "SEEDS" AIM-STEM
import sys; src=open('aim.py').read().split("print('leaves")[0]; exec(src); from scipy.spatial import cKDTree as K
def feats(d,aa,b): return np.c_[d.ev/2,d.la/2,d.pd2/1.5]+0. if not aa else np.c_[d.ev/2,d.la/2,d.pd2/1.5,d.aa/3]
rng=np.random.default_rng(1); q=s.sample(60000,random_state=1)
for t,aa,sep in (('speed, launch, direction',0,0),('and the climb',1,0),('and the bases',1,1)):
    P,W=np.full(len(q),np.nan),np.full(len(q),np.nan); Dm=np.full(len(q),np.nan); B=lambda d:np.where(d.b==0,0,np.where(d.b==1,1,2)) if sep else np.zeros(len(d),int)
    for r in (True,False):
        for b in range(3 if sep else 1):
            i=np.where((q.R.values==r)&(B(q)==b))[0]; j=np.where((o.R.values==r)&(B(o)==b))[0]
            if len(i)==0: continue
            X=feats(o.iloc[j],aa,b); D,k=K(X).query(feats(q.iloc[i],aa,b),k=6,workers=4); P[i]=o.thru.values[j][k].mean(1); Dm[i]=D.mean(1)
    a=q.thru.values
    for g,lim in (('all',99),('close matches',np.median(Dm))): z=Dm<=lim; print('%-26s %-14s season %.1f, nearest tossed %.1f: %+.1f of 1,000 (+- %.1f)'%(t,g,1e3*a[z].mean(),1e3*P[z].mean(),1e3*(a[z]-P[z]).mean(),1e3*(a[z]-P[z]).std()/np.sqrt(z.sum())))
print('climb 5 25 50 75 95: toss %s season %s'%tuple(f5(d.aa.quantile([.05,.25,.5,.75,.95]),'%5.1f') for d in (o,s)))
# the control: the same matching between one season and the other two, where the answer is none; and how near the matches are in speed
s['i_']=np.arange(len(s)); n1=len(s)//3; A_,B_=s.iloc[:n1].sample(40000,random_state=2),s.iloc[n1:]
for nm,d in (('two other seasons',B_),('the tosses',o)):
    P,E,Lm=[np.full(len(A_),np.nan) for _ in range(3)]
    for r in (True,False):
        i=np.where(A_.R.values==r)[0]; e=d[d.R==r]; D,k=K(feats(e,0,0)).query(feats(A_.iloc[i],0,0),k=6,workers=4); P[i]=e.thru.values[k].mean(1); E[i]=e.ev.values[k].mean(1); Lm[i]=e.la.values[k].mean(1)
    a=A_.thru.values; print('control: one season beside %-18s %.1f v %.1f: %+.1f of 1,000 (+- %.1f); speed of the matches %+.2f mph, launch %+.2f deg'%(nm,1e3*a.mean(),1e3*P.mean(),1e3*(a-P).mean(),1e3*(a-P).std()/np.sqrt(len(a)),(A_.ev.values-E).mean(),(A_.la.values-Lm).mean()))
