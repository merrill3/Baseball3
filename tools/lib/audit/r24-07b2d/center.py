# Part 1.1 A: dead center, where MLB's fence is known with no guess about its shape: the same flight against MLB's own center fences and against ours; by batter's side and year. And the lines.   python3 center.py
import lib7d as L7; from own import *
fe0,wa0,ai0=L7.FE.copy(),L7.WA.copy(),L7.AIR.copy(); K,fe1,wa1=setparks('angle'); ix={k:i for i,k in enumerate(K)}
d,N=mlb((2024,2025,2026)); d=d[~d.home_team.eq('COL')&d.la.between(18,42)&(d.ev>=94)].reset_index(drop=True); d=aim(d); n=len(d); a=np.where(d.L>0,d.p,-d.p); pk=np.array([ix['%s %d'%(t,q)] for t,q in zip(d.home_team,d.y)])
L7.FE,L7.WA,L7.AIR=fe1,wa1,np.ones(len(K)); d['own']=np.mean([(fly(d,park=pk,Z=draws(n,70+i)).clear>=0).values for i in range(6)],0); L7.FE,L7.WA,L7.AIR=fe0,wa0,ai0; d['ours']=np.mean([(fly(d,park=parks(n,40+i),Z=draws(n,70+i)).clear>=0).values for i in range(6)],0); d['far_']=fly(d,far=True,Z=np.zeros((n,4))).r
d['cf']=[W_[K[i]]['d'][2] for i in pk]; d['ch']=[W_[K[i]]['h'][2] for i in pk]
def say(t,k): q=d[k]; print('%-44s n %5d | MLB %.1f +- %.1f | our flight in MLB\'s own parks %.1f | in ours %.1f'%(t,len(q),100*q.hr.mean(),100*np.sqrt(q.hr.mean()*(1-q.hr.mean())/max(1,len(q))),100*q.own.mean(),100*q.ours.mean()))
for w in (4,7,10): say('within %d degrees of center'%w,np.abs(a)<w)
c=np.abs(a)<7
for y in (2024,2025,2026): say('  7, %d'%y,c&(d.y==y))
say('  7, right-handers',c&(d.L==0)); say('  7, left-handers',c&(d.L==1))
for u,v in ((18,22),(22,26),(26,30),(30,35),(35,42)): say('  7, launch %d to %d'%(u,v),c&d.la.between(u,v))
for u,v in ((94,98),(98,101),(101,104),(104,107),(107,125)): say('  7, speed %d to %d'%(u,v),c&d.ev.between(u,v))
for u,v in ((0,7.5),(7.5,8.5),(8.5,12),(12,30)): say('  7, wall %.1f to %.1f ft'%(u,v),c&d.ch.between(u,v,inclusive='left'))
print('the balls to the lines (past 40 degrees): '); 
for t,k in (('left line, right-handers (pulled)',(a<-40)&(d.L==0)),('left line, left-handers (opposite)',(a<-40)&(d.L==1)),('right line, right-handers (opposite)',(a>40)&(d.L==0)),('right line, left-handers (pulled)',(a>40)&(d.L==1))): say('  '+t,k)
# distance of homers to center: MLB's own, ours for the same balls that left in both
q=d[c&(d.hr>0)]; print('homers to center: MLB distance %.1f, our flight with no draws %.1f'%(q.dist.mean(),q.far_.mean())); s=d[c&(d.hr==0)&d.dist.notna()&(d.far_<d.cf-30)]; print('balls 30 ft short of it: MLB %.1f, ours %.1f'%(s.dist.mean(),s.far_.mean()))
