# 7b2g4f part 0: my tables against 737c's counts, and the sign of the bat's direction.   python3 -I -B -W ignore part0.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib750 import *
m,o=M(),U(); print('MLB Colorado out: fair %d, fouls %d (wanted 356,391 and 372,109)'%(m.fair.sum(),(~m.fair).sum()),'| tracked in full',len(full(m)),'| ours',len(o),'fair',int(o.fair.sum()),'glanced',int(o.gl.sum()))
for n,q in (('MLB',m),('ours',o)):
    f=q[q.fair&q.p.notna()&q.ad.notna()]
    for r in (True,False):
        g=f[f.R==r]; a=g[g.ad>10]; b=g[g.ad<-10]; print('sign, %s %s: fair balls pulled of 100, direction past +10: %.1f (n %d); under -10: %.1f (n %d); correlation %+.2f'%(n,'right-handed' if r else 'left-handed',100*(a.p>0).mean(),len(a),100*(b.p>0).mean(),len(b),np.corrcoef(g.ad,g.p)[0,1]))
q=full(m); q=q[(q.ev>=95)&(q.la>=25)]; print('MLB 95 up at 25 up: %d balls (42,603), foul %.1f (14.4)'%(len(q),100*(~q.fair).mean()))
for k in ('ev','evw'): q=o[(o[k]>=95)&(o.la>=25)]; print('ours, speed',k,len(q),'foul %.1f, glanced %.1f'%(100*(~q.fair).mean(),100*q.gl.mean()))
