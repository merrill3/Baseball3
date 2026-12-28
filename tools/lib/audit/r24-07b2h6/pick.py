# 7b2h6 (602), 1: what Savant's distance is on a caught ball, with no flight in it: the same ball leaves the park over a near fence and is caught in front of a far one. First the control: a made world (MLB's balls flown once through our parks) where the answer is known.   python3 -W ignore pick.py
#  expected distance from speed, launch, direction, climb, hand, year, month (out of sample, so outcomes can't leak in); each park's own carry on each third taken out; the chance of a homer from the fence learned on the other balls of that park and 5 degrees.
from lib6 import *
from sklearn.ensemble import HistGradientBoostingRegressor as G
from sklearn.model_selection import KFold
def rest(d,y):
    X=np.c_[d.ev,d.la0,d.p,d.aa,d.R,d.y,d.mo]; e=np.zeros(len(d))
    for a,b in KFold(5,shuffle=True,random_state=1).split(X): e[b]=G(max_iter=300,learning_rate=.06,min_samples_leaf=60,loss='absolute_error').fit(X[a],y[a]).predict(X[b])
    return e,np.clip(y-e,-60,60)
def iv(x,parts=6):   # ft that not leaving the park takes off. The fence of a park's 5 degrees is learned from the OTHER part of the balls (where half of the balls of an expected distance go out), so no ball helps set its own chance. Only parks against parks at one direction and expected distance count: the expected distance has learned the average fence of a direction already
    x=x.copy(); x['b']=(x.f//5).astype(int); gp=np.random.default_rng(4).integers(0,parts,len(x)); z=np.full(len(x),np.nan); gr=np.arange(300,460,2.)
    for q in range(parts):
        o=x[gp!=q]; i=x[gp==q]; sg=lambda t:1/(1+np.exp(-t/8.)); L={}
        for k,v in o.groupby(['k','b']):
            if len(v)>=25: pr=sg(v.e.values[None,:]-gr[:,None]).clip(1e-3,1-1e-3); L[k]=gr[np.argmax((np.log(pr)*v.h.values+np.log(1-pr)*(1-v.h.values)).sum(1)-((gr-385)/60)**2)]
        F=np.array([L.get(t,np.nan) for t in zip(i.k,i.b)]); z[gp==q]=sg(i.e.values-F)
    x['z']=z; x=x[np.isfinite(z)]; fe=x.k.astype(str)+(x.f//30).astype(str); dm=lambda v:v-v.groupby(fe).transform('mean'); s=pd.get_dummies((x.e//5).astype(int),dtype=float); u=pd.get_dummies((x.f//5).astype(int)*1000+(x.e//15).astype(int),dtype=float); s=pd.concat([s,u],axis=1); c=[i for i in range(s.shape[1]) if s.iloc[:,i].sum()>30]; W=np.column_stack([dm(s.iloc[:,i]).values for i in c]); P=lambda a:a-W@np.linalg.lstsq(W,a,rcond=None)[0]
    Y,E,Z=P(dm(x.r).values),P(dm(x.h).values),P(dm(x.z).values); b=(Z@Y)/(Z@E); u=Y-b*E; return -b,np.sqrt(((Z*u)**2).sum())/abs(Z@E),len(x),x.h.mean()
C=[('all',16,48,330,420),('launch 18 to 23',18,23,330,425),('24 to 28',24,28,320,425),('29 to 33',29,33,320,425),('34 to 40',34,40,320,425)]
d=mlb(88,(16,48),col=False); w=draws(d,11); o=fly(w,'pick',parks=1); own=d.assign(k=o.k1,h=o.hr1)
own['caught']=(own.h==0)&(np.random.default_rng(2).random(len(own))<d.out.groupby([d.la0//4,d.dist//20]).transform('mean').values)
R=dict(own_ground=(own,o.r.values,0),own_5ft=(own,np.where(own.caught,o.r5,o.r),1),own_10ft=(own,np.where(own.caught,2*o.r5-o.r,o.r),2),mlb=(d.assign(k=d.park,h=d.hr*1.),d.dist.values,0)); ok=o.r.notna().values
print('feet that not leaving the park takes off the distance (error), and in the made worlds what I put in on those balls')
for n,(x,y,t) in R.items():
    x=x[ok].copy(); y=np.asarray(y)[ok]; x['e'],x['r']=rest(x,y); x['put']=((o.r-o.r5).values[ok]*t*x.caught) if t else 0.
    for m,a,b,u,v in C:
        q=x[x.la0.between(a,b)&x.e.between(u,v)]; z=iv(q); print('  %-10s %-16s %+5.1f (%.1f)  put in %5.1f | %6d balls, homers %.0f of 100'%(n,m,z[0],z[1],-q.put[q.h==0].mean(),z[2],100*z[3]))
    if n=='mlb': 
        for yy in (2024,2025,2026): z=iv(x[(x.y==yy)&x.e.between(330,420)]); print('  %-10s %-16d %+5.1f (%.1f)'%(n,yy,z[0],z[1]))
