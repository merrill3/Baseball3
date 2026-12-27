import pickle,numpy as np,pandas as pd
M,O=pickle.load(open('joint.pkl','rb')); MM=pd.concat([M[2024],M[2025]],ignore_index=True)
g=lambda n: pd.concat([O[(n,s)] for s in (104,105) if (n,s) in O],ignore_index=True)
L=[-91,0,8,14,20,26,32,40,91]
print('Doubles and triples of 1,000 fair balls, by launch (rows) | share of fair balls there, of 100 | doubles of 100 balls there')
for n,q in [('MLB',MM)]+[(n,g(n)) for n in ('d7n','d7e','d7f','d7g')]:
    q=q.assign(xb=q.events.isin(['double','triple'])*1.); c=pd.cut(q.la,L,right=False); a=q.groupby(c,observed=False).xb.sum()/len(q)*1000; s=q.groupby(c,observed=False).size()/len(q)*100; r=q.groupby(c,observed=False).xb.mean()*100
    print('%-4s all %.1f |'%(n,1000*q.xb.mean()),' '.join('%4.1f'%x for x in a),'|',' '.join('%4.1f'%x for x in s),'|',' '.join('%4.1f'%x for x in r))
