# 7b2t control (a): the bench's seconds. The lead's going on MLB's flies and singles of 2024 and 2025 under the game's own rule, beside what MLB's leads did; the middle seconds; a few hand-checked places.   python3 -I -W ignore ctl0.py > out/ctl0.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from bench import *
D='/root/w9/t657/'; F1,F2=pd.read_pickle(D+'cov.pkl'); O1,O2=pd.read_pickle(D+'out2425.pkl'); f=flies(F1[F1.y<2026]); o=O1.set_index('id').loc[f.id]; r=fly((9.,.01,.3,.3,.8),f); went=(o.lead!='stayed').values
print('the lead goes on a caught fly, of 100: MLB, the bench under the game\'s rule [flies]; put out of tries')
for s in ('2nd & 3rd','full, from 2nd','1st & 3rd','1st & 2nd'):
    k=(f.st==s).values; print('  %-15s %.1f %.1f [%d] | outs %.1f %.1f | '%(s,100*went[k].mean(),100*r['lead'][k].mean(),k.sum(),100*o.lo.values[k].sum()/went[k].sum(),100*r['lo0'][k].sum()/r['lead'][k].sum())+' ; '.join('%s %d ft up %.0f %.0f [%d]'%(n,a,100*went[q].mean(),100*r['lead'][q].mean(),q.sum()) for i,n in ((7,'left'),(8,'center'),(9,'right')) for a,b in ((0,260),(260,290),(290,320),(320,999)) for q in [k&(f.pos==i).values&(f.far_>=a).values&(f.far_<b).values] if q.sum()>9))
S=hits_(F2[F2.y<2026]); o=O2.set_index('id'); u=np.unique(S.id.values); o=o.loc[u]; r=hit((9.,.01,.3,.3,.8),S); g=S.drop_duplicates('id').set_index('id').loc[u]; w=((o.e2==4)|(o.e2==0)).values
print('the lead goes home on a single, first and second taken: MLB, the bench; put out of tries')
for n,k in (('none',g.outs==0),('one',g.outs==1),('two',g.outs==2),('two, no full count',(g.outs==2)&(g.full==0))): k=k.values; print('  %-20s %.1f %.1f [%d] | outs %.1f %.1f'%(n,100*w[k].mean(),100*r['lead'][k].mean(),k.sum(),100*(o.e2==0).values[k].sum()/w[k].sum(),100*r['lo0'][k].sum()/r['lead'][k].sum()))
print('seconds to spare, 10 50 90 of 100 | the lead at his base; the man behind on a throw straight at him; on a cut with .8 to turn it')
A=f.assign(kk=f.k+.8)
for s in ('2nd & 3rd','1st & 3rd','1st & 2nd'):
    for i,n in ((7,'left'),(8,'center'),(9,'right')): q=A[(A.st==s)&(A.pos==i)]; print('  %-10s %-7s '%(s,n)+' | '.join(' '.join('%5.2f'%v for v in q[c].quantile([.1,.5,.9])) for c in ('ml','md','kk')))
for n,k in (('under two',S.outs<2),('two out',S.outs==2)): q=S[k]; print('  single, %-10s '%n+' | '.join(pc(v,q.w,(10,50,90)) for v in (q.ml,q.md,q.k+.8)))
