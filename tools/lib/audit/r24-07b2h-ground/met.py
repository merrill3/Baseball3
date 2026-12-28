# 7b2h (553): where an infielder meets a grounder, who has it, hits of 100 an infielder has, and double plays, by exit speed and launch: MLB beside MLB's balls through our field, arm by arm.   python3 -W ignore met.py ARM .. [YEARS=2026]
#   MLB's infielder: Savant's tracked point (low.py: cx, cy), spread over its 15 ft cell; ours on the same cells, spread the same way. Pitchers, catchers: not in the depths (Savant doesn't track them). Denver and Montreal out.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2f-reach'); from lib43 import *
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); N=[a for a in sys.argv[1:] if a[:6]!='YEARS=']
q=pd.read_pickle('/root/w/q.pkl'); r=np.random.default_rng(9); q['d']=np.hypot(q.cx+r.uniform(-7.5,7.5,len(q)),q.cy+r.uniform(-7.5,7.5,len(q))); q['inf']=q.pos.between(3,6); q['thru']=q.pos>=7
b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab'); q['dp']=q.ab.map(b.events).isin(['grounded_into_double_play','double_play','triple_play']); q['outs']=q.ab.map(b.outs_when_up)
def ours(n): o=toss(n,Y); r=np.random.default_rng(9); o['d']=np.hypot(GX(o.x)+r.uniform(-7.5,7.5,len(o)),GY(o.yy)+r.uniform(-7.5,7.5,len(o))); o['inf']=o.pos.between(3,6); o['dp']=o.code==5; o['outs']=np.where(o.b>0,(o.i+o._)%3,0); return o
CE=((50,60,-30,-15),(50,60,-15,-5),(60,70,-30,-15),(60,70,-15,-5),(70,80,-30,-15),(70,80,-5,5),(80,90,-15,-5),(90,130,-30,-15),(90,130,-15,-5),(90,130,-5,5),(90,130,-91,10))
P5=[.1,.25,.5,.75,.9]; cell=lambda d,c:d[(d.ev>=c[0])&(d.ev<c[1])&(d.la>=c[2])&(d.la<c[3])]
if __name__=='__main__':
    m=q[q.y.isin(Y)]; F={'MLB':m,**{n:ours(n) for n in N}}; print(Y,'balls: MLB %d;'%len(m),' '.join('%s %d'%(n,len(F[n])) for n in N)); G=lambda d:' '.join('%3.0f'%v for v in d.d.quantile(P5))
    print('\n1. Feet from home where an infielder has it, 10 25 50 75 90 (balls); share of all balls of the cell he has')
    for c in CE: print(' %d to %d mph, %d to %d'%c); [print('   %-8s %s  (%d; %3.0f)'%(n,G(cell(d[d.inf],c)),len(cell(d[d.inf],c)),100*cell(d,c).inf.mean())) for n,d in F.items()]
    EB=(40,50,60,70,80,90,100,125); print('\n2. Who has it first, of 100: P, C, 1B, 2B, 3B, SS, through | feet from home where a pitcher has it isn\'t known in MLB')
    for lo,hi in zip(EB,EB[1:]):
        print(' %d to %d mph'%(lo,hi)); 
        for n,d in F.items(): x=d[(d.ev>=lo)&(d.ev<hi)]; print('   %-8s %s | hits of all %.1f'%(n,' '.join('%5.1f'%(100*(x.pos==p).mean()) for p in range(1,7))+' %5.1f'%(100*x.thru.mean()),100*(x.hit>0).mean()))
    print('\n3. Hits of 100 balls an infielder has (1B to SS), by exit speed 40 60 70 80 90 100 up | by launch -91 -30 -15 -5 0 5 to 10 | all | pitcher\'s'); EH=[40,60,70,80,90,100,130]; LB=[-91,-30,-15,-5,0,5,10.1]
    for n,d in F.items(): x=d[d.inf]; f=lambda k,B:' '.join('%5.1f'%v for v in (100.*(x.hit>0)).groupby(pd.cut(x[k],B,labels=False,right=False)).mean()); print('   %-8s %s | %s | %5.1f | %5.1f'%(n,f('ev',EH),f('la',LB),100*(x.hit>0).mean(),100*(d[d.pos==1].hit>0).mean()))
    print('   60 to 70 mph by launch, same cuts:'); [print('   %-8s %s'%(n,' '.join('%5.1f'%v for v in (100.*(x.hit>0)).groupby(pd.cut(x.la,LB,labels=False,right=False)).mean()))) for n,x in ((n,d[d.inf&(d.ev>=60)&(d.ev<70)]) for n,d in F.items())]
    print('\n4. Double plays of 100 low balls, a man on first, under two out, by exit speed 40 60 70 80 90 100 up | all')
    for n,d in F.items(): x=d[(d.b.astype(int)%2==1)&(d.outs<2)]; print('   %-8s %s | %5.1f (%d)'%(n,' '.join('%5.1f'%v for v in (100.*x.dp).groupby(pd.cut(x.ev,EH,labels=False,right=False)).mean()),100*x.dp.mean(),len(x)))
