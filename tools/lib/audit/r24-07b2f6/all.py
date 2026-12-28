# 7b2f6f (583), 4 and 5: the bench read: through, how far aside the balls lie (Savant's ruler; ours exactly), stops at equal seconds, close to him, outs, infield hits; then of 100 balls 85 up at a man by feet aside: out or error, held but a hit, through.   python3 -W ignore all.py ARMS.. [YEARS=2026]
import sys; A_=[a for a in sys.argv[1:] if '=' not in a]; sys.argv=[sys.argv[0],A_[0]]+[a for a in sys.argv[1:] if '=' in a]
from sec import *
m=mlbj(); M=real(YR); W=[.25,.5,.75,.9]; F5=(0,5,10,15,20,25,30); print(YR)
def pc(d,c='own'): return ' / '.join(f5(wq(d[d.pos==p][c].abs(),d[d.pos==p].w,W),'%2.0f') for p in (5,6,4))
def three(d,c='own'):
    r=[]
    for p in (5,6,4):
        x=d[d.pos==p]; k=pd.cut(x[c].abs(),F5,labels=False); g=lambda y:[100*np.average(y[k==i],weights=x.w[k==i]) for i in range(6)]; r.append('%s held but a hit %s, through %s'%(PN[p],f5(g((x.st*(x.hit>0)).values*1.),'%2.0f'),f5(g((1-x.st).values),'%3.0f')))
    return ' | '.join(r)
def row(n,o,D,e=None):
    s=[eq(cut(m,p,z,(85,130)),cut(D,p,z,(85,130)),z)[0] for p,z,_ in SD] if n!='MLB' else [0]*6; ih=o[(o.hit>0)&~o.thru]; near=[(lambda x:100*np.average(x.st,weights=x.w))(D[(D.pos==p)&(D.own.abs()<5)]) for p in (5,6,4)]
    print('%-7s through %4.0f (R %3.0f L %3.0f) | aside 25 50 75 90, 3B SS 2B %s%s | farther at equal seconds %s | within 5 ft %s | outs %.1f | infield hits %.0f, 85 up %.0f'%(n,1000*o.thru.mean(),*[1000*o[o.R==R].thru.mean() for R in (True,False)],pc(D),'; exactly '+pc(e,'true') if e is not None else '',s4(s,'%+.1f'),f5(near),100*o.out.mean(),1000*len(ih)/len(o),1000*(ih.ev>=85).sum()/len(o)))
row('MLB',M,m); T3=[('MLB',three(m))]
for a in A_: D=ourj(oursown(a,near=True)); row(a,toss(a,YR),D,D); T3.append((a,three(D)))
print('of 100 balls 85 up, by feet aside 0 5 10 15 20 25-30'); [print('  %-7s %s'%t) for t in T3]
