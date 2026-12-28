# 7b2f6h (594), 2: charge-free: the man's START by the ball's direction, where the ball is his 9 times in 10 (MLB's own share by degree); rule and pitch held; within a batter's season and within his game; the shape (feet sideways and deep by degrees aside of the rule's start); by exit speed. Ours beside it must read 0.   python3 -W ignore lean3.py [YEARS=2026]
from lean2 import *
SH={}   # MLB's share of the balls at each degree that are his, by batter's side
for R in (True,False):
    m=M[M.R==R]; dg=np.round(m.g); t=pd.crosstab(dg,m.pos); a3=mlbplays(YR); a3['ab']=a3.game_pk*1000+a3.at_bat_number; a3=a3[(a3.pos==3)&a3.ab.isin(q.index)]; g3=q.loc[a3.ab]; n3=np.round(g3.q.values[g3.R.values==R]); t[3]=pd.Series(n3).value_counts().reindex(t.index).fillna(0); s=t.div(t.sum(1),axis=0)
    for p in (5,6,4): SH[p,R]=set(s.index[(s[p]>=.9)&(t.sum(1)>=60)])
print(YR); print('directions his 9 in 10:',' | '.join('%s v %s %s'%(PN[p],'LR'[R],'%d to %d (%d)'%(min(SH[p,R]),max(SH[p,R]),len(SH[p,R])) if SH[p,R] else 'none') for p in (5,6,4) for R in (True,False)))
own=lambda d,p,R:d[(d.pos==p)&(d.R==R)&np.round(d.g).isin(SH[p,R])]
def reg(x,y,X,w,key=None):   # slope of y on g, X held; within key if given
    a=x.g.values.astype(float); Z=np.c_[X]
    if key is not None:
        k=pd.factorize(key)[0]; W=np.bincount(k,w); dm=lambda v:v-(np.bincount(k,w*v)/W)[k]; a=dm(a); y=dm(y); Z=np.apply_along_axis(dm,0,Z[:,1:]) if Z.shape[1]>1 else np.zeros((len(a),0))
        n=np.bincount(k)[k]; ok=n>1; a,y,Z,w=a[ok],y[ok],Z[ok],w[ok]
    r=a-(Z@fit(Z,a,w) if Z.shape[1] else 0); e=y-(Z@fit(Z,y,w) if Z.shape[1] else 0); b=np.sum(w*r*e)/np.sum(w*r*r); return b,np.sum((w*r*(e-b*r))**2)**.5/np.sum(w*r*r)
G=[(p,R) for p in (5,6,4) for R in (True,False)]
def row(d,f): return ' | '.join('%+.3f (%.3f)'%f(own(d,p,R)) if len(own(d,p,R))>200 else '      -      ' for p,R in G)
W_=lambda x:np.maximum(x.w.values,1e-6)
print('A. degrees of START a degree of ball:','  '.join('%s v %s'%(PN[p],'LR'[R]) for p,R in G))
for n,d in L:
    d=d.copy(); d['bk']=d.bat.astype(int).astype(str)+d.R.astype(str)+d.ph.astype(str); d['gk']=d.bk+'/'+d.game.astype(str)
    for t,f in (('rule held',lambda x:reg(x,x.ds.values,rule(x),W_(x))),('rule and pitch',lambda x:reg(x,x.ds.values,np.c_[rule(x),pitch(x,'shkv')],W_(x))),('in a batter',lambda x:reg(x,x.ds.values,rule(x),W_(x),x.bk.values)),('in his game',lambda x:reg(x,x.ds.values,np.ones((len(x),1)),W_(x),x.gk.values)),('to 80 mph',lambda x:reg(x[x.ev<80],x[x.ev<80].ds.values,rule(x[x.ev<80]),W_(x[x.ev<80]))),('80 to 95',lambda x:reg(x[x.ev.between(80,95)],x[x.ev.between(80,95)].ds.values,rule(x[x.ev.between(80,95)]),W_(x[x.ev.between(80,95)]))),('past 95',lambda x:reg(x[x.ev>95],x[x.ev>95].ds.values,rule(x[x.ev>95]),W_(x[x.ev>95]))),('stopped',lambda x:reg(x[~x.thru],x[~x.thru].ds.values,rule(x[~x.thru]),W_(x[~x.thru]))),('DEPTH ft',lambda x:reg(x,x.deep.values,rule(x),W_(x)))): print('  %-18s %-15s %s'%(n,t,row(d,f)))
print('B. THE SHAPE: feet sideways from the rule\'s start (+ toward right field), by degrees the ball goes aside of that start; short and second together, third; (error)'); BN=(-14,-9,-6,-3,-1,1,3,6,9,14)
for n,d in L:
    for nm,P in (('SS 2B',(6,4)),('3B',(5,))):
        U=[]
        for p in P:
            for R in (True,False):
                x=own(d,p,R)
                if len(x)<200: continue
                al=d[(d.pos==p)&(d.R==R)]; b=fit(rule(al),al.ds.values,W_(al)); X=rule(x) if rule(x).shape[1]==len(b) else None
                if X is None: continue
                h=X@b; U.append(pd.DataFrame(dict(a=x.g.values-h,s=(x.ds.values-h)*np.pi/180*x.deep.values,z=x.deep.values-np.average(x.deep,weights=W_(x)),w=W_(x))))
        U=pd.concat(U); k=pd.cut(U.a,BN,labels=False); print('  %-18s %-6s %s'%(n,nm,' | '.join('%d to %d: %+.1f (%.1f) deep %+.1f n %d'%(BN[i],BN[i+1],np.average(u.s,weights=u.w),u.s.std()/len(u)**.5,np.average(u.z,weights=u.w),len(u)) for i in range(len(BN)-1) for u in [U[k==i]] if len(u)>60)))
