# Hits on 1,000 grounders by direction and batter's side, 5 degrees at a time, and the mean gap to MLB (weighted as MLB's balls), at LOW mph and up.   SCR=.. python3 bydir.py LOW cell:NAME,ARM:901-904
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); import holes as H
lo=float(sys.argv[1]); m,G=H.mlb(); m0=m[m.run==0]; w=np.arange(-45,46,5)
def t(d,L): q=d[(d.la<10)&(d.ev>=lo)&(d.L==L)]; a=np.where(q.L,q.pull,-q.pull); i=np.digitize(a,w)-1; return np.array([q.hit[i==k].mean() for k in range(18)]),np.array([(i==k).sum() for k in range(18)])
for a in sys.argv[2].split(','):
    n,d=H.load(('' if a.startswith('cell') else '+')+a)[:2]; M=m0 if a.startswith('cell') else m
    for L in(False,True): x,_=t(d,L); y,c=t(M,L); print('%-5s'%n,'L' if L else 'R','gap %.0f'%(1000*np.average(abs(np.nan_to_num(x)-y),weights=c)),'ours',' '.join('%3.0f'%(1000*v) for v in x)); print('         MLB '+' '*7,' '.join('%3.0f'%(1000*v) for v in y))
