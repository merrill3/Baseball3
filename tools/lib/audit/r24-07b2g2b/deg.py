# 7b2g2b part 9: rows cut on launch, ours as it is and rounded to the nearest whole degree as Savant writes it (602b).   python3 -W ignore deg.py ARM ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2g2a'); from g3 import *; m=fair(real((2024,2025))); LB=np.arange(-90,91,10); B=[(-90,10),(10,25),(25,50),(50,91)]
print('MLB whole degrees:',(m.la%1==0).all())
def row(x): o={'launch %d to %d'%b:100*((x.la>=b[0])&(x.la<b[1])).mean() for b in B}; o['hard flies 20 to 40']=100*((x.ev>=95)&x.la.between(20,40)).mean(); o.update({'launch %d'%(q*100):x.la.quantile(q) for q in (.1,.25,.5,.75,.9)}); return o
R=row(m)
for a in AR3[1:]:
    D=[fair(played(a,[s])) for s in range(104,108)]; P=[]; Z=[]
    for i,x in enumerate(D): P.append(row(x)); y=x.copy(); y['la']=np.floor(y.la+np.random.default_rng(i).uniform(-.05,.05,len(y))+.5); Z.append(row(y))
    P,Z=pd.DataFrame(P),pd.DataFrame(Z); print('\n'+a); [print('  %-20s MLB %6.2f | as it is %+.2f | rounded %+.2f (%.2f)'%(k,R[k],P[k].mean()-R[k],Z[k].mean()-R[k],Z[k].std()/2)) for k in R]
