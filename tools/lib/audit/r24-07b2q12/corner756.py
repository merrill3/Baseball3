# 7b2q12 part 1: the third baseman's depth has no gap to split on; where the throw goes by it, loaded, and how the corners follow the middle.   python3 -I -W ignore corner756.py > out/corner.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2q11')
from lib738 import *
s=pd.read_pickle('/root/w/s639.pkl'); s=s[(s.occ>=4)&(s.outs<2)].copy(); M=mlb(); L=M[M.occ==7]
t=s[s.pos==5]; print('third base depths, plays by the 15 ft rows (rounded), nobody under 2 out'); 
for o in (4,5,6,7):
    for u in (0,1): x=t[(t.occ==o)&(t.outs==u)]; h=np.histogram(x.d,[0,80,90,100,112,125,200])[0]; print('  occ %d outs %d %4d | '%(o,u,len(x)),(100*h/len(x)).round(0))
e=pd.read_pickle('/root/w/s639.pkl'); e=e[(e.occ==0)&(e.pos==5)]; print('  nobody on       %4d | '%len(e),(100*np.histogram(e.d,[0,80,90,100,112,125,200])[0]/len(e)).round(0))
z=L[L.pos.isin((3,5))&L.d.notna()]
for u in (0,1):
    for p,cuts in ((5,(0,90,105,200)),(3,(0,97,200))):
        for a,b in zip(cuts,cuts[1:]):
            x=z[(z.outs==u)&(z.pos==p)&(z.d>=a)&(z.d<b)]; print('  loaded %d out, %s, %3d to %3d ft: %3d plays, home first %5.1f of 100 (choices have no start)'%(u,{3:'first',5:'third'}[p],a,b,len(x),100*(x.to==4).mean() if len(x) else 0))
sc=lambda d:np.select([d>2,d>0,d==0,d>-3],[0,1,2,3],4)
for n,occ in (('open',(4,6)),('loaded',(7,))):
    q=s[s.occ.isin(occ)]; q=q.assign(k=sc(q['diff']),l=q.inning>6)
    for k,nm in enumerate(('ahead 3+','ahead 1, 2','level','behind 1, 2','behind 3+')):
        for l in (False,True):
            x=q[(q.k==k)&(q.l==l)]; m=x[x.pos.isin((4,6))]; f=x[x.pos==3]; h=x[x.pos==5]
            print('  %-7s %-12s %-5s | middle in %3.0f, in or half %3.0f (%d) | first in %3.0f (%d) | third under 105 ft %3.0f (%d)'%(n,nm,'late' if l else 'early',100*(m['at']=='in').mean(),100*(m['at']!='back').mean(),len(m),100*f.under.mean(),len(f),100*(h.d<105).mean(),len(h)))
