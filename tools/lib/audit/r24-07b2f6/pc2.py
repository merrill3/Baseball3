# 7b2f6g (588), 3: the pitcher and the catcher: of 1,000 low balls, those each has, by speed, and how many are hits, errors; and what became of MLB's deflected balls.   python3 -W ignore pc2.py ARMS.. [YEARS=2026]
import sys; A_=[a for a in sys.argv[1:] if '=' not in a]; sys.argv=[sys.argv[0],A_[0]]+[a for a in sys.argv[1:] if '=' in a]
from lib66 import *
b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab'); M=real(YR); E=(0,50,70,85,98,130)
def row(n,d):
    for p,t in ((1,'pitcher'),(2,'catcher')):
        x=d[(d.pos==p)&~d.thru]; f=lambda z:s4([1000*((z.ev>=a)&(z.ev<b_)).sum()/len(d) for a,b_ in zip(E,E[1:])],'%5.1f'); print('%-6s %s has %s = %.0f | hits %s = %.1f'%(n,t,f(x),1000*len(x)/len(d),f(x[x.hit>0]),1000*(x.hit>0).sum()/len(d)))
print(YR,'speeds',E); row('MLB',M); M['df']=M.ab.map(b.defl).fillna(False); h=M[M.df]; print('deflected:',len(h),'by whom it was scored',h.pos.value_counts().sort_index().to_dict(),'hits',h.hit.mean()); g=h.ab.map(b.des) if 'des' in b else None
for a in A_:
    o=toss(a,YR); print(a,'columns',[c for c in o.columns if c in('pos','who','r')]); o['pos']=o.who+1; row(a,o)
