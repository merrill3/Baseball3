# 7b2f9 (651), part 6: which rule names the infielder Savant charges with a hit through.   python3 -I -W ignore charge6.py
import sys; sys.path.insert(0,'.'); from lib651 import *
from sklearn.ensemble import HistGradientBoostingRegressor
j=mlb(); S=starts(j,j); th=dg(j.tx+0,j.ty+0).values; r=np.random.default_rng(3); ev,la,L=j.mph.values,j.launch_angle.values,(j.stand=='L').values*1
A=aside(S,th); ang=th[:,None]-dg(S[...,0],S[...,1]); ck,_=clock(S,th,ev,la,L); P=j.pos.values-3; n=np.arange(len(j)); st=state(j.bases); y_=j.y.values
# c2: Savant's own success rate as learned from its list, for each spot; fit on even games, read on odd, and the other way
def feat(i): return np.c_[A[:,i],np.hypot(S[:,i,0],S[:,i,1]),th,ev,la,L,j.bases.values,j.outs_when_up.values]
e2=np.zeros((len(j),4)); f=j.game_pk.values%2
for i in range(4):
    X=feat(i)
    for h in (0,1): k=(P==i)&(f==h)&j.esr.notna().values; m=HistGradientBoostingRegressor(max_iter=150,random_state=1).fit(X[k],j.esr.values[k]); e2[f!=h,i]=m.predict(X[f!=h])
    k=P==i; print('  %s: Savant\'s rate foretold, r %.2f, left over sd %.3f; its mean on outs %.2f, on hits through %.2f'%(PO[i+3],np.corrcoef(e2[k,i],j.esr.values[k])[0,1],(e2[k,i]-j.esr.values[k]).std(),j.esr.values[k&(j.hit==0).values].mean(),j.esr.values[k&j.thru.values].mean()))
RU={'angle':-abs(ang),'feet':-abs(A),'our clock':ck,"Savant's rate":e2}
t=j.thru.values; O=np.argsort(dg(S[...,0],S[...,1]),1)   # men from left to right: 3B SS 2B 1B
so=np.take_along_axis(dg(S[...,0],S[...,1]),O,1); gap=(th[:,None]>so).sum(1); 
def pick(R,g,k):   # between the two neighbours only
    a,b=O[k,g-1],O[k,g]; m=np.flatnonzero(k); return np.where(R[m,a]>=R[m,b],a,b)
print('hits through between two neighbours: named rightly, of 100, by rule; and the share charged to the right-hand man, MLB and each rule')
G={1:'third to short',2:'short to second',3:'second to first'}
for g in (1,2,3):
    for nm,x in (('all',t),('nobody held at first',t&(st==0)),('held at first',t&(st==1)),*((str(y),t&(y_==y)) for y in (2024,2025,2026))):
        k=x&(gap==g)&(so[:,g]-so[:,g-1]>4); k&=(P==O[n,g-1])|(P==O[n,g]); m=np.flatnonzero(k); right=P[m]==O[m,g]; print('  %-16s %-22s n %5d  '%(G[g],nm,len(m))+' | '.join('%s %.1f'%(a,100*(pick(R,g,k)==P[m]).mean()) for a,R in RU.items())+' | right-hand man MLB %.0f: %s'%(100*right.mean(),' '.join('%.0f'%(100*(pick(R,g,k)==O[m,g]).mean()) for R in RU.values())))
print('charged to a man who is not one of the two beside the ball, of 100: %.1f'%np.mean([100*(~((P==O[n,g-1])|(P==O[n,g])))[t&(gap==g)].mean() for g in (1,2,3)]))
print('the row that started it: hits through 90 mph up, 15 to 20 ft toward first of the second baseman: charged to the second baseman, of 100')
k=t&(ev>=90)&(A[:,1]>=15)&(A[:,1]<20); print('  n %d MLB %.0f | '%(k.sum(),100*(P[k]==1).mean())+' | '.join('%s %.0f'%(a,100*(R[k].argmax(1)==1).mean()) for a,R in RU.items()),'| held; not held: MLB %.0f; %.0f, '%(100*(P[k&(st==1)]==1).mean(),100*(P[k&(st==0)]==1).mean()),' '.join('%s %.0f; %.0f'%(a,100*(R[k&(st==1)].argmax(1)==1).mean(),100*(R[k&(st==0)].argmax(1)==1).mean()) for a,R in RU.items()))
print('by where between the two the ball ran (tenths of the feet from the left man to the right): share to the right man, MLB | each rule')
for g in (1,2,3):
    k=t&(gap==g)&((P==O[n,g-1])|(P==O[n,g])); m=np.flatnonzero(k); a,b=abs(A[m,O[m,g-1]]),abs(A[m,O[m,g]]); u=(a/(a+b)*10).astype(int).clip(0,9); M=P[m]==O[m,g]; print('  %-16s'%G[g],' '.join('%3.0f'%(100*M[u==i].mean()) if (u==i).sum()>30 else '  .' for i in range(10)),' | ',' | '.join(c+' '+' '.join('%.0f'%(100*(pick(R,g,k)==O[m,g])[u==i].mean()) if (u==i).sum()>30 else '.' for i in range(10)) for c,R in RU.items()))
# control: charges dealt by each rule on starts moved by what one man's own start strays from his usual one, then named by the same rule on the usual starts: the most a true rule can score
sd=[(np.std((j.stx.values-S[:,i,0])[P==i]),np.std((j.sty.values-S[:,i,1])[P==i])) for i in range(4)]; sd=[(max(1,a*a-18.75)**.5,max(1,b*b-18.75)**.5) for a,b in sd]; print('a man\'s start strays from his usual one, ft (squares out), across; deep:',' '.join('%s %.1f; %.1f'%(PO[i+3],*sd[i]) for i in range(4)))
S2=S+np.stack([np.c_[r.normal(0,a,len(j)),r.normal(0,b,len(j))] for a,b in sd],1); A2=aside(S2,th); a2=th[:,None]-dg(S2[...,0],S2[...,1]); T={'angle':-abs(a2),'feet':-abs(A2),'our clock':clock(S2,th,ev,la,L)[0]}
print('control: were the rule true, it would name rightly, of 100 (and the other rules then):',' ; '.join('%s true: '%c+' '.join('%s %.0f'%(d,np.mean([100*(pick(RU[d],g,k)==pick(T[c],g,k)).mean() for g in (1,2,3) for k in [t&(gap==g)]])) for d in T) for c in T))
# where the point of a hit is put along its line: beside the foot of the man's square to it, and other places
i=np.flatnonzero(t); s=np.c_[j.stx.values,j.sty.values][i]; rad=np.hypot(j.tx,j.ty).values[i]; R=np.hypot(s[:,0],s[:,1]); d=np.radians(th[i]-dg(s[:,0],s[:,1])); foot=R*np.cos(d); tb=tball(ev[i],la[i]); q=RR[None]; dist=np.sqrt(np.clip(R[:,None]**2+q**2-2*R[:,None]*q*np.cos(d)[:,None],0,None)); k=(RR>=60)&(RR<=200); slow=RR[k][(np.clip(dist-4,0,None)/np.maximum(tb-.35,.05))[:,k].argmin(1)]
print('a hit\'s point, feet from home less: the foot of the square from his start %+.1f (sd %.1f); the point asking the least speed of him %+.1f (sd %.1f); his own depth %+.1f (sd %.1f)'%tuple(v for z in (foot,slow,R) for v in ((rad-z).mean(),(rad-z).std())))
for a,b in ((0,80),(80,90),(90,100),(100,130)): k=(ev[i]>=a)&(ev[i]<b); print('   %d to %d mph: foot %+.1f, least speed %+.1f; feet he had to go, file less the foot\'s %+.1f'%(a,b,(rad-foot)[k].mean(),(rad-slow)[k].mean(),(j.ft.values[i]-abs(R*np.sin(d)))[k].mean()))
pd.DataFrame(dict(ab=j.ab,**{'e%d'%(x+3):e2[:,x] for x in range(4)})).to_pickle('/root/w/e2.pkl')
