# 7b2g1l steps 3 and 4: the halves (count, speed inside the kind, height) and where the place or the bat's turn at a place leaves the miss; m8, its two changes alone (to say which did what: no candidates), m9. Every swing, two seeds, errors by people.   python3 -W ignore left.py [2026]
import os; HERE=os.getcwd(); os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]; d=swings(None,Y); d=d[d.bat_speed>=50].reset_index(drop=True); write(d); d['pr']=((~d.R.astype(bool))*2+(~d.same.astype(bool))*1); q8=json.load(open('../r24-07b2g1i/out/meas-m8.json')); q9=json.load(open(HERE+'/out/meas-m9.json')); p8=json.load(open('out/door-m8.json')); rng=np.random.default_rng(5)
def go(q): MEAS.clear(); MEAS.update(q); S=setup(p8); return [told(d,run({**S,'seed':s},'lf')) for s in (1,2)]
P={'m8':go(q8),'count alone':go({**{k:v for k,v in q9.items()},'fast':q8['fast']}),'speed alone':go({**q8,'fast':q9['fast']}),'m9':go(q9)}
def qd(x,g,c='ad'): v=x[c].values[g]; return np.nanquantile(np.where(x.c.values[g]>0,v,np.nan),Q)
def miss(n,g,c='ad'): return np.mean([qd(e,g,c) for e in P[n]],0)-qd(d,g,c)
def err(n,g,B=40):
    V=0
    for key in ('pitcher','batter'): c=pd.factorize(d[key].values[g])[0]; G=np.split(np.argsort(c,kind='stable'),np.cumsum(np.bincount(c))[:-1]); V=V+np.var([miss(n,g[np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))])]) for _ in range(B)],axis=0)
    return np.sqrt(V)
CE=[(3,1),(4,3),(4,0),(4,1),(3,2),(3,0),(5,0)]; print('##',Y,'ours less MLB, direction at 10 50 90 of 100, touched balls')
for k,p in CE:
    g0=np.flatnonzero((d.k==k).values&(d.pr==p).values); v=d.v.values[g0]; h=np.quantile(v,[1/3,2/3]); z=d.z.values[g0]; s=d.strikes.values[g0]; I=d.ins.values[g0]
    print('%s %s | '%(PR[p],KD[k])+' | '.join('%s %s'%(n,T(miss(n,g0),'%+.1f')) for n in P)+' | error %s'%T(err('m9',g0),'%.1f')); print('   the place, inches: '+' | '.join('%s %s'%(n,T(miss(n,g0,'front'),'%+.1f')) for n in ('m8','m9')))
    for l,m in (('0 strikes',s==0),('1 strike',s==1),('2 strikes',s==2),('slow third',v<h[0]),('mid',(v>=h[0])&(v<h[1])),('fast third',v>=h[1]),('low',z<2),('mid height',(z>=2)&(z<=3)),('high',z>3),('outside',I<-.25),('over the middle',np.abs(I)<=.25),('inside',I>.25)): g=g0[m]; print('   %-15s m8 %s | m9 %s (error %s) | place m9 %s'%(l,T(miss('m8',g),'%+5.1f'),T(miss('m9',g),'%+5.1f'),T(err('m9',g,25),'%.1f'),T(miss('m9',g,'front'),'%+5.1f')))
    a=[]   # at a place: 10 50 90 of the direction in bands of the place
    for lo,hi in ((0,20),(20,26),(26,32),(32,38),(38,44),(44,60)):
        f=lambda x:[np.nanquantile(x.ad.values[g0][w],Q) if (w:=((x.c.values[g0]>0)&(x.front.values[g0]>=lo)&(x.front.values[g0]<hi)&~np.isnan(x.ad.values[g0]))).sum()>40 else np.full(3,np.nan),100*w.sum()/((x.c.values[g0]>0)&~np.isnan(x.ad.values[g0])).sum()]
        A=f(d); O=[f(e) for e in P['m9']]; o=np.mean([x[0] for x in O],0); a.append('%d-%d in (%.0f, ours %.0f of 100): MLB %s ours %s'%(lo,hi,A[1],np.mean([x[1] for x in O]),T(A[0],'%+.0f'),T(o,'%+.0f')))
    print('   at one place: '+' | '.join(a))
print('## at one place, side, height, speed: direction right v right less left v right, and the others less left v right, by kind, degrees (MLB, error by people; m9)')
def pair(x,k,l):
    m=((d.k==k)&(x.c>0)&x.ad.between(-60,60)&x.front.between(0,60)&d.ins.between(-1.5,1.5)).values; D=d[m]; f=x.front.values[m]-28.8; X=np.column_stack([f,f*D.ins,f*(D.z-2.4),D.ins,D.z-2.4,D.ins**2,f*(D.v-D.v.mean()),D.v-D.v.mean(),D.pr==0,D.pr==1,D.pr==2,np.ones(len(D))]).astype(float); J=np.linalg.pinv(X.T@X); b=J@(X.T@x.ad.values[m]); e=x.ad.values[m]-X@b; V=0
    for g in (pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]): U=np.zeros((g.max()+1,X.shape[1])); np.add.at(U,g,X*e[:,None]); V=V+J@(U.T@U)@J
    return b[8:11],np.sqrt(np.diag(V))[8:11],e.std()
for k in range(6): a,e,s=pair(d,k,0); o=[pair(x,k,0) for x in P['m9']]; print('  %-10s RvR RvL LvL less LvR: MLB %s (%s) | m9 %s | scatter about it: MLB %.1f, m9 %.1f'%(KD[k],T(a,'%+.1f'),T(e,'%.1f'),T(np.mean([x[0] for x in o],0),'%+.1f'),s,np.mean([x[2] for x in o])))
