# 7b2h6 (602), 2: carry and homers at the same ball, ours less MLB's. Each MLB ball is flown by our flight in its own park's air with its own bat, aimed to come down where it did, with draws; our 29 parks for homers. Denver out of carry.   python3 -W ignore ruler.py control | mlb
from lib6 import *
LB=[10,15,20,25,30,35,40,45,50,60]; DB=[-45,-30,-15,0,15,30,45]; EB=[88,94,98,102,106,120]
sd=lambda n:'%.0f'%n
def pair(d,seed,**k):   # yard: the ball with no draws; A: with them
    d=d.copy(); z=d.assign(la=d.la0,ev=d.ev0,spinZ=0.,cutZ=0.,dragZ=0.,airZ=0.); d['yard']=fly(z,'yard',parks=1).r; o=fly(draws(d,seed),'draw',seed=seed,**k); d['A']=o.r-d.yard; d['ours']=o.r; d['hrs']=o.hrs; d['B']=d.dist-d.yard; d['t']=o.t; return d[d.yard.notna()&d.A.notna()].reset_index(drop=True)
Q=(.1,.5,.9)
def gap(d,m): a,b=d.A[m],d.B[m]; return np.r_[a.quantile(Q).values-b.quantile(Q).values,(a.clip(-60,60)-b.clip(-60,60)).mean()]
def se(d,m): n=m.sum(); return 1.25*d.B[m].std()/np.sqrt(max(n,1))
def tabs(d,full=True):
    lb=lambda x:x.la0.between; print('  by launch, 90 mph up: ft, 10th, middle, 90th (error of the middle)'); D=d[(d.ev0>=90)&d.carry]
    rows=[(a,b) for a,b in zip(LB,LB[1:])]
    for i in range(3): print('    %4s'%('10th','mid','90th')[i],T([gap(D,(D.la0>=a)&(D.la0<b))[i] for a,b in rows],'%+5.1f'))
    print('    err ',T([se(D,(D.la0>=a)&(D.la0<b)) for a,b in rows]))
    print('  middle by launch (rows) and direction (pull +)',DB,'then the 10th-to-90th width of the row')
    for a,b in rows:
        m=(D.la0>=a)&(D.la0<b); g=gap(D,m); print('    %d-%d '%(a,b),T([gap(D,m&(D.p>=u)&(D.p<v))[1] for u,v in zip(DB,DB[1:])],'%+5.1f'),' err',T([se(D,m&(D.p>=u)&(D.p<v)) for u,v in zip(DB,DB[1:])],'%3.1f'),' width %+5.1f'%(g[2]-g[0]))
    print('  middle by launch and speed',EB)
    for a,b in rows: print('    %d-%d '%(a,b),T([gap(d,d.carry&(d.la0>=a)&(d.la0<b)&(d.ev0>=u)&(d.ev0<v))[1] if (d.carry&(d.la0>=a)&(d.la0<b)&(d.ev0>=u)&(d.ev0<v)).sum()>80 else np.nan for u,v in zip(EB,EB[1:])],'%+5.1f'))
    if not full: return
    for n,h in (('right',True),('left',False)):
        E=D[D.R==h]; print('  %s-handed, middle by direction, launch 10-20, 20-30, 30-40, 40-50:'%n); [print('    ',T([gap(E,E.la0.between(a,b-.1)&(E.p>=u)&(E.p<v))[1] for u,v in zip(DB,DB[1:])],'%+5.1f')) for a,b in ((10,20),(20,30),(30,40),(40,50))]
def homers(d,N):   # of 100 fair balls in play (N): ours less MLB's at the same ball
    x=100*(d.hrs-d.hr)/N; s=lambda m:'%+.3f'%x[m].sum(); print('  homers of 100 fair at the same ball: ours less MLB %+.3f (error %.3f)'%(x.sum(),np.sqrt((x**2).sum())*.7))
    print('    by launch',LB,' '.join(s((d.la0>=a)&(d.la0<b)) for a,b in zip(LB,LB[1:]))); print('    by speed',EB,' '.join(s((d.ev0>=a)&(d.ev0<b)) for a,b in zip(EB,EB[1:]))); print('    by direction',DB,' '.join(s((d.p>=a)&(d.p<b)) for a,b in zip(DB,DB[1:])))
    q=d[d.ev0>=95]; print('    of 100 such balls, 95 up, launch (rows 15..50) by direction'); [print('      %d-%d'%(a,b),T([100*(z.hrs-z.hr).mean() for u,v in zip(DB,DB[1:]) for z in [q[(q.la0>=a)&(q.la0<b)&(q.p>=u)&(q.p<v)]]],'%+5.1f')) for a,b in ((15,20),(20,25),(25,30),(30,35),(35,40),(40,50))]
if __name__=='__main__' and sys.argv[1]=='control':
    d=mlb(88); d=d[d.y<2026].reset_index(drop=True); d['carry']=d.park!='COL'; w=draws(d,21)
    st=fly(w,'st',parks=1).s0; w['p']=st   # a made world: its balls start in MLB's own spread of directions, with draws of their own, and are written down as Savant would
    for nm,mul in (('zero: our own balls flown again',{}),('world with 1 % more drag',{'BALL.drag':1.01}),('world with 5 % more lift',{'BALL.lift':1.05})):
        o=fly(w,'w',aim=False,mul=mul,seed=5); x=d.copy(); x['dist']=np.round(o.r); x['p']=o.dir; x['hr']=o.hr1; k=o.r.notna()&(o.dir.abs()<=45); x=x[k].reset_index(drop=True); r=pair(x,22); print('\n## '+nm+(' (true: ours less it, middle by launch %s)'%T([-(o.r-base).where((d.la0>=a)&(d.la0<b)&(d.ev0>=90)).median() for a,b in zip(LB,LB[1:])],'%+5.1f') if mul else '')); tabs(r,False); homers(r,1.) if 0 else print('  homers of 100 of these balls: ours less it %+.2f%s'%(100*(r.hrs-r.hr).mean(),'' if not mul else ' (true %+.2f)'%(100*(h0-o.hr1).mean())))
        if not mul: base=o.r; h0=o.hr1
if __name__=='__main__' and sys.argv[1]=='mlb':
    tot={2024:123045,2025:123657,2026:123022}; d=mlb(88); d['carry']=d.park!='COL'; d=pair(d,31); d.to_pickle(TMP+'/pair.pkl')
    for y in ((2024,2025),(2026,)): q=d[d.y.isin(y)].reset_index(drop=True); print('\n## MLB',y,len(q)); tabs(q); homers(q,sum(tot[i] for i in y))
