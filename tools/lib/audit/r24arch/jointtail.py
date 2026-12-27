import pickle,numpy as np,pandas as pd
M,O=pickle.load(open('joint.pkl','rb')); MM=pd.concat([M[2024],M[2025]],ignore_index=True)
g=lambda n: pd.concat([O[(n,s)] for s in (104,105) if (n,s) in O],ignore_index=True)
Q=[.5,.7,.8,.9,.95,.98,.995]
print('mph at 50 70 80 90 95 98 99.5 % | share of fair balls, of 100 | of those, 95 mph up %')
for lo,hi in ((10,20),(20,28),(28,35),(35,42),(42,50),(50,65)):
    for n,q in [('MLB 24',M[2024]),('MLB 25',M[2025])]+[(n,g(n)) for n in ('d7n','d7e','d7f')]:
        z=q[(q.la>=lo)&(q.la<hi)]; print('%2d-%2d %-7s %s | %5.2f | %4.1f'%(lo,hi,n,' '.join('%5.1f'%x for x in z.ev.quantile(Q)),100*len(z)/len(q),100*(z.ev>=95).mean()))
