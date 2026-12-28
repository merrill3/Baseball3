# 7b2h5a (584), part 4: chops, MLB's and each arm's (one draw): hits of 100 by 10 mph under -30, who has them, the catcher's and pitcher's feet, all with counts; and MLB's hits by the batter's speed (Savant's sprint speed).   python3 -W ignore chops.py ARM .. [YEARS=2026]
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2f-reach']; from lib43 import *
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); A=[a for a in sys.argv[1:] if '=' not in a]; f=lambda v:' '.join('%5.1f'%x if x==x else '    .' for x in v)
m=real(Y); E=((30,40),(40,50),(50,60),(60,70),(70,80),(80,95)); print(Y,'exit speed from 30 40 50 60 70 80')
for a,b in ((-91,-30),(-91,-45)):
    for n,d in [('MLB',m)]+[(n,toss(n,Y)) for n in A]:
        z=[d[(d.la>=a)&(d.la<b)&(d.ev>=e[0])&(d.ev<e[1])] for e in E]; g=lambda fn:f([fn(x) for x in z])
        print('under %d %-5s %shits of 100 %s | P %s | C %s | an infielder %s | through %s'%(b,n,'n '+' '.join('%d'%len(x) for x in z)+' | ' if n=='MLB' else '',g(lambda x:100*(x.hit>0).mean()),g(lambda x:100*(x.pos==1).mean()),g(lambda x:100*(x.pos==2).mean()),g(lambda x:100*x.pos.between(3,6).mean()),g(lambda x:100*x.thru.mean())))
s=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in Y]); c=m[(m.la<-30)&(m.ev<80)].merge(s[['player_id','y','sprint_speed','hp_to_1b']],left_on=['batter','y'],right_on=['player_id','y']); q=pd.qcut(c.sprint_speed,4)
print('MLB chops under 80 mph by the batter\'s speed: '+' | '.join('%s ft/s (home to first %.2f s): hits %.1f of %d'%(k,x.hp_to_1b.median(),100*(x.hit>0).mean(),len(x)) for k,x in c.groupby(q,observed=True)))
