# 7b2f58 (748): looks chosen AFTER the judging rows were seen: the spread held, other spreads, the first baseman's feet, who catches by band, what second would need.   python3 -I -B -W ignore after58.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib58 import *
m=load(); T=tell('after.txt'); P,_=fit(m); J=judge(m); F=m[m.st==1]; mlb=[sh(d,k) for _,d,k in J[:14]]
def z_(P,ve=None): return [(100*ours(d,P,k).mean()-s[0])/np.hypot(s[1],0 if ve is None else v) for (n,d,k),s,v in zip(J,mlb,ve if ve is not None else [0]*14)]
g_=np.random.default_rng(58); R=[];V=[]
for i in range(200): z=m.iloc[g_.integers(0,len(m),len(m))]; p,_=fit(z,.35); R.append(p); V.append([100*ours(d,p,k).mean() for n,d,k in judge(z)[:14]])
v=np.std(V,0); T('SPREAD HELD at .35 in the redraws: numbers '+' '.join('%.2f (%.2f)'%x for x in zip(P,np.std(R,0)))); T('  rows 1 to 14, errors away: '+' '.join('%+.1f'%x for x in z_(P,v))+' | model errors '+' '.join('%.1f'%x for x in v))
for s in (.2,.35,.6,1.,1.5): p,_=fit(m,s); T('spread %.2f: W %.2f b %.2f g %.2f f %.2f | rows 1 to 14 '%((s,)+p[1:])+' '.join('%.0f'%(100*ours(d,p,k).mean()) for n,d,k in J[:14])+' | count %.0f'%(ours(m,p,'any').sum()/3))
T('MLB'.ljust(20)+' '.join('%.0f'%s[0] for s in mlb))
B=F[F.who==3]; q=B.D1.median(); T('FIRST BASEMAN, first only: feet to the bag, 10th 50th 90th',np.round(B.D1.quantile([.1,.5,.9]).values).tolist(),'| near',c(B[B.D1<=q],'own1'),'| far',c(B[B.D1>q],'own1')); O=m[(m.st==3)&(m.who==3)]; T('  first and second: feet',np.round(O.D1.quantile([.1,.5,.9]).values).tolist())
r={w:F[F.who==w].db1.mean() for w in INF}
for n,a,b in BANDS:
    x=F[(F.tc>=a)&(F.tc<b)]; y=x[~x.who.isin((1,3))]; T('BAND %s: caught by %s | by who alone %.1f | MLB %s | second, short, third only: MLB %s, paper %.1f'%(n,' '.join('%s %.0f'%(nm46[w],100*(x.who==w).mean()) for w in INF),100*x.who.map(r).mean(),c(x,'db1'),c(y,'db1'),100*ours(y,P,'db1').mean()))
    T('   first baseman %s | pitcher %s'%(c(x[x.who==3],'db1'),c(x[x.who==1],'db1')))
L=m[m.la<10]
for n,d,col in (J[6],J[7],('second only, over 1.2, deep',m[(m.st==2)&~m.full&(m.tc>=1.2)&(m.ft>=168)],'db2'),J[10],('first+second, at second, under 10',L[L.st==3],'db2')):
    t=d.db2.mean(); e=d.copy(); e['deep']=1.; x=solve(lambda x:ours(e,(P[0],P[1],P[2],x,0),'db2').mean()-t,-4,4); _,o,p=chance(d,P,True); T('SECOND, %s: MLB %.1f; no g, no f: %.1f; way back must change by %+.2f s; own foot of the paper\'s %.0f of 100'%(n,100*t,100*ours(d,(P[0],P[1],P[2],0,0),'db2').mean(),x,100*(p[:,1]*o[:,1]).sum()/p[:,1].sum()))
for w in INF: q=B if w==3 else F[F.who==w]; T('PLACE, first only, %s: feet from home 10th 50th 90th %s; to first %s'%(nm46[w],np.round(q.ft.quantile([.1,.5,.9]).values).tolist(),np.round(q.D1.quantile([.1,.5,.9]).values).tolist()))
