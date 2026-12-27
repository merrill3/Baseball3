# Center once more: the distance MLB's balls went, by the same rule for both (homers and hits to the ground, caught balls 5 ft up, wall balls at the wall), with every ball in it whatever its fate; and how far past the fence a ball must go to be a homer.   python3 center2.py
import lib7d as L7; from own import *
fe0,wa0,ai0=L7.FE.copy(),L7.WA.copy(),L7.AIR.copy(); K,fe1,wa1=setparks('angle'); ix={k:i for i,k in enumerate(K)}
d,N=mlb((2024,2025,2026)); d=d[~d.home_team.eq('COL')&d.la.between(18,42)&(d.ev>=94)].reset_index(drop=True); d=aim(d); n=len(d); d['a']=np.where(d.L>0,d.p,-d.p); pk=np.array([ix['%s %d'%(t,q)] for t,q in zip(d.home_team,d.y)]); L7.FE,L7.WA,L7.AIR=fe1,wa1,np.ones(len(K)); d['fen']=fe1[pk,np.clip(((d.a+45)*4).round().astype(int),0,360)]; d['wal']=wa1[pk,np.clip(((d.a+45)*4).round().astype(int),0,360)]
S=[fly(d,park=pk,Z=draws(n,70+i)) for i in range(6)]
def rule(o): h=o.clear>=0; w=o.clear==-1; return np.where(h,o.r,np.where(w|(o.r5>d.fen),np.minimum(d.fen,o.r),np.where(d.out>0,o.r5,o.r)))   # what Savant would have written
d['ho']=np.mean([(o.clear>=0) for o in S],0); d['do']=np.mean([rule(o) for o in S],0); d['sd']=np.std([o.r for o in S],0)
T=lambda a,w=6,k=1:' '.join('%*.*f'%(w,k,x) for x in a); ok=d.dist.notna()&(d.dist>200)
for t,k in (('center, within 7',d.a.abs()<7),('gaps, 15 to 30, pulled',d.p.between(15,30)),('gaps, opposite',d.p.between(-30,-15)),('lines, pulled past 38',d.p>38),('lines, opposite past 38',d.p<-38)):
    q=d[k&ok]; c=pd.cut(q.ev,[94,98,101,104,107,110,125]); g=q.groupby(c,observed=False); print('%-26s feet by speed 94 98 101 104 107 110: MLB'%t,T(g.dist.mean()),'| ours less MLB',T(g.do.mean()-g.dist.mean()),'| homers MLB',T(100*g.hr.mean(),5,0),'ours',T(100*g.ho.mean(),5,0),'| spread MLB',T(g.dist.std(),5,0))
q=d[(d.a.abs()<5)&ok]; h=q[q.hr>0]; o=q[(q.hr==0)]
print('center within 5: homers past their own fence, ft, at 1 5 10 25 50 % :',T((h.dist-h.fen).quantile([.01,.05,.1,.25,.5])),'| what stayed, farthest at 90 95 99 %:',T((o.dist-o.fen).quantile([.9,.95,.99])))
X=np.arange(-30,41,5.); e=q.dist-q.fen; print('  share leaving by feet past the fence',X[:-1].tolist(),'\n  MLB ',T(100*q.groupby(pd.cut(e,X),observed=False).hr.mean(),4,0),'n',q.groupby(pd.cut(e,X),observed=False).size().tolist())
R=np.concatenate([(rule(s)-d.fen)[(d.a.abs()<5)&ok] for s in S]); Hh=np.concatenate([(s.clear>=0)[(d.a.abs()<5)&ok] for s in S]); g=pd.Series(Hh*1.).groupby(pd.cut(R,X),observed=False); print('  ours',T(100*g.mean(),4,0),'n',(g.size()//6).tolist()); r=R[Hh]; print('  our homers past the fence at 1 5 10 25 50 %',T(np.quantile(r,[.01,.05,.1,.25,.5])))
# how much one ball differs from the next, all else equal: MLB's caught and short balls, ours
s=d[(d.a.abs()<35)&ok&(d.ev.between(94,100))&d.la.between(28,42)]; 
import numpy.linalg as LA
def resid(y,z): X_=np.c_[np.ones(len(z)),z.ev,z.la,z.la**2,z.ev*z.la,z.p,z.p**2,z.p**3,z.aa,z.p**4]; b=LA.lstsq(X_,y,rcond=None)[0]; return (y-X_@b).std()
print('ball to ball, at like speed, launch and direction, 94 to 100 at 28 to 42: MLB %.1f ft, ours %.1f'%(resid(s.dist.values,s),resid(rule(S[0])[s.index],s)))
