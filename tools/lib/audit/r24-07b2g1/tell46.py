# 7b2g1 part 1.7: what the mend does to every curve beside the bats, told on our own touched balls: base and arm by the same replay, so their difference is the lever's.   python3 -W ignore tell46.py NAME=q.json ..   (base first, by itself)
from sim46 import *
SE='104 105 106 107' if 'all' in sys.argv else '104 105'; d=prep(ours('r2',SE)); m=real(); A=[('played',None),('base',{})]+[(a.split('=')[0],json.load(open(a.split('=')[1]))) for a in sys.argv[1:] if '=' in a]; A=A[1:] if 'short' in sys.argv else A
try: lo=pd.read_pickle('/root/w/lowc.pkl'); lo=lo[lo.y.isin((2024,2025))&(lo.la<10)]; Ql=lambda R:lo[lo.R==R].Q
except Exception: Ql=lambda R:S(m[m.la<10],R).p.dropna()
D6=np.arange(-48,49,6.); H=lambda v,b:np.histogram(np.clip(v,b[0]+.01,b[-1]-.01),b)[0].astype(float); tv=lambda a,b:50*np.abs(a/a.sum()-b/b.sum()).sum(); LB=np.r_[-91,np.arange(-70,71,10),91]; EV=np.arange(40,121,4.); A6=np.arange(-45,46,15.)
def pulled(x): 
    e=x[(x.la<10)&x.p.notna()]; e=e.assign(v=(e.p>15)*100.); g=e.groupby(['batter','y']).v.agg(['mean','size']); g=g[g['size']>=100]; v=g['mean']; return np.sqrt(max(0,v.var()-(v*(100-v)/g['size']).mean()))
print('MLB          pulled low balls, hitters\' spread as written %.1f'%pulled(m)); B=None
for n,q in A:
    x=(replay(d,q) if q is not None else d.assign(kept=d.p.notna(),fo=d.p.notna()&~d.fair,ad=d.ad+d.lean/C['bat'])); f=x[x.fair]; z=f[(f.la>=10)]; hf=f[(f.ev>=98)&f.la.between(18,36)]; g=f[f.la<10]
    print('\n%-8s fair of touched %.2f, in front %.2f, past a line %.2f | launch wrong %.2f, speed wrong %.2f, air by direction %.2f, hard flies past 30 opposite %.2f | low balls wrong R %.1f L %.1f | hitters\' spread in pulled %.1f'%(n,100*len(f)/len(x),100*x.kept.mean(),100*x.fo.mean(),tv(H(f.la,LB),H(m.la,LB)),tv(H(f.ev,EV),H(m.ev,EV)),tv(H(z.p,A6),H(m[m.la>=10].p.dropna(),A6)),100*(hf.p<-30).mean(),*[tv(H(S(g,R).p,D6),H(Ql(R),D6)) for R in (True,False)],pulled(f)))
    print('   of 100 fair: low %.1f (MLB %.1f), 10 to 25 %.1f (%.1f), 25 to 50 %.1f (%.1f), above %.1f (%.1f) | 98 up %.1f (%.1f), 98 up at 15 to 40 %.2f (%.2f), 98 up below 10 %.2f (%.2f)'%tuple(100*v for a,b in ((-91,10),(10,25),(25,50),(50,91)) for v in (f.la.between(a,b).mean(),m.la.between(a,b).mean()))+() if 0 else '   of 100 fair: '+' | '.join('%s %.1f (MLB %.1f)'%(t,100*k(f).mean(),100*k(m).mean()) for t,k in (('low',lambda e:e.la<10),('10 to 25',lambda e:e.la.between(10,25)),('25 to 50',lambda e:e.la.between(25,50)),('above',lambda e:e.la>50),('98 up',lambda e:e.ev>=98),('98 up at 15 to 40',lambda e:(e.ev>=98)&e.la.between(15,40)),('98 up low',lambda e:(e.ev>=98)&(e.la<10)))))
    print('   low share by kind less MLB  R %s  L %s | launch mean less MLB R %s L %s'%(*[T([100*((S(f,R)[S(f,R).k==k].la<10).mean()-(S(m,R)[S(m,R).k==k].la<10).mean()) for k in range(6)],'%+5.1f') for R in (True,False)],*[T([S(f,R)[S(f,R).k==k].la.mean()-S(m,R)[S(m,R).k==k].la.mean() for k in range(6)],'%+5.1f') for R in (True,False)]))
    print('   steps of low balls less MLB (of 1,000)  R %s\n                                           L %s'%tuple(T(1000*(H(S(g,R).p,D6)/len(S(g,R))-H(Ql(R),D6)/len(Ql(R))),'%+4.0f') for R in (True,False)))
    o=[]
    for a,b in ((0,10),(10,14),(14,18),(18,22),(22,26),(26,30),(30,35),(35,40)):
        r=[]
        for e in (f,m): e=e[(e.la>=a)&(e.la<b)&(e.ev>=88)]; s=q5(e.aa); u=[e[(e.p>=c)&(e.p<c+10)].aa.median() for c in (-45,35)]; r.append((s[2],s[4]-s[0],u[1]-u[0]))
        o.append('%d: %.1f %.1f, %.1f %.1f, %.1f %.1f'%(a,*[v for i in range(3) for v in (r[0][i],r[1][i])]))
    print('   climb by launch, 88 up: middle, span, rise from line to line (ours MLB):',' | '.join(o)); print('   climb on direction, slope and left: ',' '.join('%s %.2f %.1f (MLB %.2f %.1f)'%('RL'[not R],*[v for e in (S(f,R),S(m,R)) for b in [np.polyfit(e.ad,e.aa,1)] for v in (b[0],(e.aa-np.polyval(b,e.ad)).std())]) for R in (True,False)))
    print('   exit speed by the bat\'s direction, 0 to 45 degrees, middles at -60 -10 -2 6 14 60: %s (MLB %s)'%tuple(T([e[(e.ad>=a)&(e.ad<b)&e.la.between(0,45)].ev.median() for a,b in ((-60,-10),(-10,-2),(-2,6),(6,14),(14,60))]) for e in (f,m)))
