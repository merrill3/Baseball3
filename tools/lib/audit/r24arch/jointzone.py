import pickle,numpy as np,pandas as pd
M,O=pickle.load(open("joint.pkl","rb")); MM=pd.concat([M[2024],M[2025]],ignore_index=True)
A=[10,15,20,25,30,35,40,50]; E=[92,95,98,101,104,107,110,130]; Dd=[-48,-37.5,-30,-22.5,-15,-7.5,0,7.5,15,22.5,30,37.5,48]
def tab(q): n=len(q); return pd.crosstab(pd.cut(q.la,A,right=False),pd.cut(q.ev,E,right=False),dropna=False)/n*1000
def g(n): return pd.concat([O[(n,s)] for s in (104,105) if (n,s) in O],ignore_index=True)
tm=tab(MM); print('MLB 2024+25, of 1,000 fair balls (rows launch, columns mph)'); print(tm.round(1).to_string())
for n in ('d7n','d7f','d7g','d7h'):
    print('\n%s less MLB'%n); t=tab(g(n))-tm; print(t.round(1).to_string()); print('sum by speed:',t.sum(0).round(1).tolist(),'| by launch:',t.sum(1).round(1).tolist())
print('\nDirection of hard flies (98 mph up, 18 to 36 degrees), of 100 such balls; opposite field to pulled, 7.5 degree steps (ends 48)')
for n,q in [('MLB 2024',M[2024]),('MLB 2025',M[2025])]+[(n,g(n)) for n in ('d7n','d7g','d7h')]:
    z=q[(q.ev>=98)&q.la.between(18,36)]; h=np.histogram(z.p,Dd)[0]/len(z)*100; print('%-9s %5.2f of 100 fair | %s | homers of 100 such %.1f | mean %.1f sd %.1f'%(n,100*len(z)/len(q),' '.join('%4.1f'%x for x in h),100*z.hr.mean(),z.p.mean(),z.p.std()))
print('\nHomers of 100 balls in a cell (98-107 mph), by launch 18-22,22-26,26-30,30-36 and direction thirds (opp, center, pull)')
for n,q in [('MLB',MM)]+[(n,g(n)) for n in ('d7n','d7f','d7g','d7h')]:
    z=q[q.ev.between(98,107)]; r=z.groupby([pd.cut(z.la,[18,22,26,30,36],right=False),pd.cut(z.p,[-48,-15,15,48])],observed=False).hr.mean().unstack()*100; print(n); print(r.round(1).to_string())
