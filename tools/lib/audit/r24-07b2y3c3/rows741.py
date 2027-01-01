# 7b2y3c3 (741): 736's rows736.py (the 75 and the 30), with the two "throw" rows by the man's own throws as 740 mended them (throws736.py), for the null pair too.   SEEDS=".." X=y5 D=/root/w/r727 python3 -W ignore rows741.py gb|st   (after read741.py on the same seasons: its packed rows)
import os; HH0=os.path.dirname(os.path.abspath(__file__)); f0=HH0+'/../r24-07b2y3c/rows736.py'; t=open(f0).read(); a="        for a in A: alike(a,X[a],names)\n"; assert t.count(a)==1; __file__=f0
def own(a,T,names,SE):
    import pandas as pd,numpy as np
    o=pd.read_pickle('/root/w/o741-%s.pkl'%a); assert set(o.y.unique())==set(SE); o=o[o.k0.eq('g')&(o.foul==0)]
    for p,n in ((3,'first'),(1,'pitcher')):
        N=o.pos.eq(p); k=o.code.eq('E')&o.what.eq('wild')&o.by.eq(p)&N; v=[k[o.y==s].sum()/N[o.y==s].sum() for s in sorted(o.y.unique())]; q=k.sum()/N.sum(); T[names.index('F throw, '+n)]=(100*q,100*max(np.sqrt(q*(1-q)/N.sum()),np.std(v,ddof=1)/len(v)**.5))
t=t.replace(a,a+"        count('errors alike, throw rows as read, %s against joined2'%Y,X[Y],X['joined2'],names,m,0); count('the null pair, throw rows as read',X['joined2'],X['joined2n'],names,m,0)\n        for a in A: own(a,X[a],names,SE)\n"); exec(compile(t,f0,'exec'))
