import sys,os,json,re
SP='/tmp/claude-0/s/436410762147/scratchpad/v744/inputs'
sys.path.insert(0,SP+'/code/r24-07b2y3d'); sys.path.insert(0,SP+'/code/r24-07b2y3a')
from lib729 import *
import shares744 as Z, io, contextlib
F=mlb(); M=Z.kinds(F)
print('D. THE MAN ON THIRD AFTER A FUMBLE AND A WILD THROW: who holds (counts)')
for k in ('fumble','wild'):
    d=M[(M.K==k)&((M.occ.astype(int)&4)>0)]; occ=d.occ.astype(int); st=d.r3==3
    for nm,c in (('forced (bases full)',occ==7),('free, second empty, first empty',occ==4),('free, first on, second empty',occ==5),('free, second on, first empty',occ==6)):
        for o2 in (False,True):
            q=c&(d.o.eq(2)==o2); print('  %-6s %-34s %-9s n %3d  holds %2d  (batter stayed n %3d holds %2d)'%(k,nm,'two out' if o2 else 'under two',q.sum(),(st&q).sum(),(q&d.bt.eq(1)).sum(),(st&q&d.bt.eq(1)).sum()))
    fr=(occ!=7)&d.o.lt(2); print('  %s: free and under two out: n %d, holds %d = %.3f; the arm\'s word for that cell is pooled with the forced'%(k,fr.sum(),(st&fr).sum(),(st&fr).mean()))
print('\nE. THE MAN ON SECOND WITH A MAN ON FIRST BEHIND (batter stayed at first): MLB, the two together')
tot=[0,0,0,0]
for k in ('fumble','wild','catch','dropOut','dropIn'):
    d=M[(M.K==k)&((M.occ.astype(int)&3)==3)&M.bt.eq(1)]; a=d.r1>=3; b=d.r2==4
    print('  %-8s n %3d  first took two+ %3d; second home %3d; both %3d; second home though first took one %3d; if independent both would be %.1f'%(k,len(d),a.sum(),b.sum(),(a&b).sum(),(~a&b).sum(),a.mean()*b.mean()*len(d) if len(d) else 0))
print('\nF. THE STEAL: the rows against counts')
with contextlib.redirect_stdout(io.StringIO()): R=Z.steals()
q=R[R.to<4]; e=q[(q.by>0)&((q.ex>0)|(q.r3==4))]; b=e[(e.to==2)&e.r3.notna()]
print('  errors used %d of %d steals of second or third = %.5f; errors in all on them %d; left out %d'%(len(e),len(q),len(e)/len(q),(q.by>0).sum(),(q.by>0).sum()-len(e)))
print('  used errors by the runner\'s extra bases:',e.ex.value_counts().sort_index().to_dict())
print('  second with a man on third: n %d, extra %s ; third scored %d'%(len(b),b.ex.value_counts().sort_index().to_dict(),(b.r3==4).sum()))
print('  plays counted as a made steal where the lead runner ends behind the base stolen or out: %d of %d; of the errors used %d'%((q.ex<0).sum(),len(q),(e.ex<0).sum()))
print('  a year: errors used %s of steals %s'%(e.groupby('y').size().to_dict(),q.groupby('y').size().to_dict()))
print('  plays with two or three steals: %d of %d; errors used on them %d (share %.4f; one-steal plays %.4f)'%((q.n>1).sum(),len(q),(e.n>1).sum(),(e.n>1).sum()/max((q.n>1).sum(),1),(e.n==1).sum()/(q.n==1).sum()))
c=e[e.to==3]; print('  steals of third: errors used %d, runner scored %d'%(len(c),(c.ex>0).sum()))
