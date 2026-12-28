# 7b2g1f: each pitcher's own place, told for each kind ONLY from that pitcher's other kinds, and only from 2024-25 (so 2026 is out of sample): shrunk by balls seen and by how alike the kinds are. Writes /root/w/trait.pkl (inches); prints what it asks by cell, and whether it is right (slope of the kind's own leftover on it: 1 = right), and the bench's inches a ms by gap.   python3 -W ignore trait.py
import sys; sys.argv=['x']; src=open('own.py').read().split("def pairs(")[0]; exec(src)
a=E[E.per==0].groupby(['pitcher','k']).e.agg(['sum','size']).unstack(fill_value=0); s,n=a['sum'],a['size']; s2=1.15**2; C=np.full((6,6),.45); C[0,1]=C[1,0]=.7; np.fill_diagonal(C,1.); C*=s2; vn=6.4**2
P={}
for i,p in enumerate(s.index):
    for k in range(6):
        o=[j for j in range(6) if j!=k and n.iloc[i][j]>0]
        if o: m=np.array([s.iloc[i][j]/n.iloc[i][j] for j in o]); P[p,k]=C[k,o]@np.linalg.solve(C[np.ix_(o,o)]+np.diag([vn/n.iloc[i][j] for j in o]),m)
tr=pd.Series(P); tr.index.names=['pitcher','k']; tr.to_pickle('/root/w/trait.pkl'); E['t']=tr.reindex(pd.MultiIndex.from_arrays([E.pitcher,E.k])).values
for per in (0,1):
    q=E[(E.per==per)&E.t.notna()]; print(('2024-25','2026')[per],'known %.2f'%E[E.per==per].t.notna().mean(),'| right by a slope of',' '.join('%s %.2f'%(KN[k],np.polyfit(q[q.k==k].t,q[q.k==k].e,1)[0]) for k in range(6)))
D['t']=tr.reindex(pd.MultiIndex.from_arrays([D.pitcher,D.k])).fillna(0).values
for per in (0,1):
    print(('2024-25','2026')[per],'asked, in, right v right, right v left, left v left, left v right'); [print('   %s %s'%(KN[k],' '.join('%+.2f'%D[(D.k==k)&(D.per==per)&(D.R==R)&(D.same==x)].t.mean() for R,x in ((True,True),(True,False),(False,True),(False,False))))) for k in range(6)]
