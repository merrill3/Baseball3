# 7b2h9 part 1: what a ft/s of the batter's speed is worth in hits of 100, by year, fielder, speed off the bat, launch, direction, side; MLB and the bench's arms.   python3 -I -W ignore one9.py ARM ..   -> out/one.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from lib9 import *
S={'MLB':resid(real())}
for a in sys.argv[1:]: S[a]=resid(toss(a))
for n,d in S.items(): d.to_pickle('/root/w/r9-%s.pkl'%n)
import pprint
def tab(title,cuts,c='hit',raw=False):
    print('\n## '+title); print('| | '+' | '.join(S)+' |'); print('|---'*(len(S)+1)+'|')
    for nm,f in cuts: print('| %s | '%nm+' | '.join((lambda e: sl(e,c,raw)+' n%d h%.1f'%(len(e),100*e[c].mean()) if len(e)>300 else '.')(d[f(d)]) for d in S.values())+' |')
ALL=[('all',lambda d:d.ev>-1)]+[(str(y),lambda d,y=y:d.y==y) for y in YS]
tab('All hits, raw',ALL,'hit',True); tab('All hits, one kind of ball',ALL); tab("Infield hits, like for like, raw",ALL,'inh',True); tab('Infield hits, one kind',ALL,'inh'); tab('Outfield hits, one kind',ALL,'ofh')
BYP=[('%s, all years'%PN[p],lambda d,p=p:d.pos==p) for p in range(1,7)]+[('%s %d'%(PN[p],y),lambda d,p=p,y=y:(d.pos==p)&(d.y==y)) for p in (4,5,6) for y in YS]
tab('Infield hits when he has it (his balls only; one kind)',BYP,'inh')
EV=((0,60),(60,70),(70,80),(80,90),(90,98),(98,125)); tab('By exit speed, all hits',[('%d-%d'%e,lambda d,e=e:(d.ev>=e[0])&(d.ev<e[1])) for e in EV]); tab('By exit speed, infield hits',[('%d-%d'%e,lambda d,e=e:(d.ev>=e[0])&(d.ev<e[1])) for e in EV],'inh')
LA=((-90,-30),(-30,-15),(-15,-5),(-5,3),(3,10)); tab('By launch, infield hits',[('%d to %d'%e,lambda d,e=e:(d.la>=e[0])&(d.la<e[1])) for e in LA],'inh')
DI=((-46,-27),(-27,-15),(-15,-5),(-5,5),(5,15),(15,27),(27,46)); tab('By direction (minus: toward third), infield hits',[('%d to %d'%e,lambda d,e=e:(d.q>=e[0])&(d.q<e[1])) for e in DI],'inh')
tab("By batter's side, all hits",[('right',lambda d:d.R),('left',lambda d:~d.R.astype(bool))]+[('%s %d'%(n,y),lambda d,s=s,y=y:(d.R==s)&(d.y==y)) for n,s in (('right',True),('left',False)) for y in YS]); tab("By batter's side, infield hits",[('right',lambda d:d.R),('left',lambda d:~d.R.astype(bool))],'inh')
print('\n## The spread: hits of 100 by the batter\'s speed, tenths of the balls (adjusted to one kind of ball; raw in brackets), and the infield\'s'); e=np.quantile(S['MLB'].v,np.arange(0,1.01,.1)); e[0]-=1
for n,d in S.items():
    for y in (YS,(2024,),(2025,),(2026,)):
        z=d[d.y.isin(y)]; t=np.digitize(z.v,e[1:-1],right=True); print('%-5s %-9s'%(n,'all' if len(y)>1 else y[0]),'v',' '.join('%5.1f'%z.v[t==k].mean() for k in range(10)) if len(y)>1 else '','| hits',' '.join('%5.1f'%(100*(z.r_hit[t==k].mean()+z.hit.mean())) for k in range(10)),'| raw',' '.join('%5.1f'%(100*z.hit[t==k].mean()) for k in range(10)),'| infield',' '.join('%4.1f'%(100*(z.r_inh[t==k].mean()+z.inh.mean())) for k in range(10)))
