# 7b2t part 1: the man on third on an outfielder's catch under two out: tries, outs of tries, by field and depth, MLB 2024 and 2025 beside ours (hbf, seasons played before).   python3 -I -W ignore part1.py > out/part1.txt     (2026 is read by judge.py)
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2r']
from bench import GAPF; import both,numpy as np,pandas as pd
S=[int(x[4:-4]) for x in sorted(os.listdir('/root/w/r657')) if x.endswith('.run')]; M=both.mlb((2024,2025)); M=M[M.kind=='f3h'].copy(); O=both.ours('hbf',S,'/root/w/r657'); O=O[(O.kind=='f3h')&(O.outs<2)].copy(); print('ours: seeds',S)
M['off']=(M.end==0)&(M.ob<4); print('MLB plays %d (doubled off or out at third, left out %d), ours %d'%(len(M),M.off.sum(),len(O))); M=M[~M.off]
h=M.hit_distance_sc if 'hit_distance_sc' in M else np.nan; g=GAPF(M.la.values); M['far']=np.where(np.isfinite(h)&(np.abs(M.far-h)<25),h-g,M.far-g)   # at the glove, as ours
e=lambda x,n:100*np.sqrt(max(x*(1-x),.5/max(n,1))/max(n,1))
def row(n,k):
    a,b=M[k(M)],O[k(O)]; pa,pb=a.tried.mean(),b.tried.mean(); ea=e(pa,len(a)); eb=max(e(pb,len(b)),100*b.groupby('seed').tried.mean().std()/len(S)**.5); ta,tb=a.tried.sum(),b.tried.sum(); oa,ob=a.out.sum()/max(1,ta),b.out.sum()/max(1,tb)
    print('  %-22s %5.1f (%.1f) [%d] by year %s | %5.1f (%.1f) [%d] | ours less MLB %+5.1f, %+.1f errors || outs of tries %4.1f (%.1f) [%d] | %4.1f (%.1f) [%d]'%(n,100*pa,ea,len(a),' '.join('%.0f'%(100*a[a.y==y].tried.mean()) for y in (2024,2025)),100*pb,eb,len(b),100*(pb-pa),100*(pb-pa)/np.hypot(ea,eb),100*oa,e(oa,ta),a.out.sum(),100*ob,e(ob,tb),b.out.sum()))
print('tries of 100: MLB (error) [flies] | ours || outs of 100 tries: MLB | ours'); row('all',lambda d:d.tried>=0)
for o in (0,1): row('%d out'%o,lambda d:d.outs==o)
for i,n in ((7,'left'),(8,'center'),(9,'right')):
    row(n,lambda d:d.pos==i)
    for a,b in ((0,230),(230,260),(260,275),(275,290),(290,320),(320,350),(350,999)): row('%s %d to %d ft'%(n,a,b),lambda d:(d.pos==i)&(d.far>=a)&(d.far<b))
    row('%s, short (under 290)'%n,lambda d:(d.pos==i)&(d.far<290))
print('is it the mix inside the cell? middle depth and arm in 230 to 290 ft: '+' ; '.join('%s MLB %.0f ours %.0f'%(n,*[d[(d.pos==i)&d.far.between(230,290)].far.median() for d in (M,O)]) for i,n in ((7,'left'),(8,'center'),(9,'right'))))
