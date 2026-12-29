# 7b2q6 part 3: our man on second on a grounder, every second known (rec641.js), arm hbfw, seeds 631 to 634. No reader, no noise.   python3 -I -W ignore ours641.py > out/ours641.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib641 import *; q=load('hbfw'); q['dir']=np.degrees(np.arctan2(q.px,q.py)); q['has']=-q.F; q['bel']=q.est; P=dict(zip(range(1,7),'pitcher catcher first second third short'.split())); W=(3,4); o2,o6=q[q.occ==2],q[q.occ==6]; pc=lambda x,p=(10,25,50,75,90):' '.join('%+.2f'%v for v in np.percentile(x,p)) if len(x) else '-'
MG={1:72,3:99,4:98,5:26,6:60}
print('man on second, under two out, low balls an infielder had, no errors: second alone %d, second and third %d'%(len(o2),len(o6)))
chk=((q.est>.08)&(q.open==1))==(q.go==1); print('the rule as read (goes if est > .08 and the base ahead is open) agrees with what he did: %.4f of plays'%chk.mean())
print('his belief less the truth: mean %+.3f, spread %.3f s | feet off second at contact %s'%((q.bel-q.has).mean(),(q.bel-q.has).std(),pc(q.s0,(10,50,90))))
for n,x in (('second alone',o2),('second and third',o6)):
    print('\n%s: goes, of 100 | WHY HE HELD: the base ahead not open; believed under .08; of those truly under .08; truly under 0 | WHAT HE HAD when he held (10 25 50 75 90), seconds to spare (+ he beats a throw straight to third) | what he believed'%n.upper())
    for l,m in [('behind him',x.dir>0),('in front',x.dir<=0)]+[(P[p],x.pos==p) for p in P]+[('first and second base',x.pos.isin(W))]:
        d=x[m]; h=d[d.go==0]
        if len(d)<20: continue
        no=h.open==0; b=h[~no]; print('  %-22s %5d %5.1f (%.1f) | %5.1f %5.1f %5.1f %5.1f | %s | %s'%(l,len(d),100*d.go.mean(),100*(d.go.mean()*(1-d.go.mean())/len(d))**.5,*(100*v for v in (no.mean(),(~no).mean(),((h.has<=.08)&~no).mean(),((h.has<=0)&~no).mean())),pc(b.has),pc(b.bel)))
x=o2; print('\nSECOND ALONE, WHAT THE SECONDS ARE MADE OF (middle): ball had at; hands; on the run; the throw to third; third covered at; ball there + tag | his run | and the out at first, to spare')
for l,m in [(P[p],x.pos==p) for p in (1,3,4,5,6)]+[(P[p]+', held',(x.pos==p)&(x.go==0)) for p in W]:
    d=x[m]; print('  %-14s %5d  %.2f %.2f %.2f %.2f %.2f %.2f | %.2f | %.2f'%(l,len(d),*(d[c].median() for c in ('up','xfer','ran','thr','cov')),(d.run-d.seen).median(),d.run.median(),d.m1.median()))
z=np.random.default_rng(3).normal(0,1,len(x)); go=lambda s:np.where(x.has+z*x.judge+s>.08,1,0)
print('\nWHAT IF he had this much more to spare (seconds, on paper): goes of 100, and MLB; the last column is what each fielder needs for MLB\'s share')
S=(0,.073,.2,.294,.5,.8,1.2)
for p in (1,3,4,5,6):
    m=(x.pos==p).values; g=np.arange(-1.5,3,.01); v=[abs(100*go(s)[m].mean()-MG[p]) for s in g]; print('  %-8s '%P[p]+' '.join('+%.2f: %5.1f'%(s,100*go(s)[m].mean()) for s in S)+' | MLB %d | needs %+.2f'%(MG[p],g[int(np.argmin(v))]))
print('  behind   '+' '.join('+%.2f: %5.1f'%(s,100*go(s)[(x.dir>0).values].mean()) for s in S)+' | MLB 95\n  in front '+' '.join('+%.2f: %5.1f'%(s,100*go(s)[(x.dir<=0).values].mean()) for s in S)+' | MLB 46   (.073 is 2 ft nearer, .2 his whole read, .294 8 ft)')
print('\nBY DIRECTION (degrees, minus toward third): goes of 100 (plays); seconds he had, middle')
E=np.arange(-45,46,7.5)
for p in (6,5,1,4,3):
    d=x[x.pos==p]; print('  %-8s '%P[p]+'  '.join('%.1f: %.0f (%d) %+.2f'%((a+b)/2,100*k.go.mean(),len(k),k.has.median()) for a,b in zip(E[:-1],E[1:]) for k in [d[(d.dir>=a)&(d.dir<b)]] if len(k)>=20))
print('\nBY SECONDS HE HAD, second alone: goes of 100 (plays)'); B=[-9,-.6,-.4,-.2,0,.2,.4,.6,9]
for p in (1,3,4,5,6): d=x[x.pos==p]; print('  %-8s '%P[p]+'  '.join('%s: %s'%('under %.1f'%b if a<-8 else 'to %.1f'%b if b<8 else 'over',('%.0f (%d)'%(100*k.go.mean(),len(k)) if len(k) else '-')) for a,b in zip(B[:-1],B[1:]) for k in [d[(d.has>=a)&(d.has<b)]]))
print('\nAND WHEN HE WENT, thrown at, of 100 who go: '+', '.join('%s %.1f'%(P[p],100*(x[(x.pos==p)&(x.go==1)].choice==3).mean()) for p in (1,3,4,5,6)))
