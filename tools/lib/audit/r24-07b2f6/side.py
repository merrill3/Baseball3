# 7b2f6 (567), A: balls to the side. (1) outs of 100 by feet to the side, exit speed and fielder, both hands together; (2) the same by the batter's hand, 90 up; (3) by the seconds the ball takes to his line: how many of 100 he has, how many of those he turns into outs; half-way feet. MLB, and each arm less MLB; +- is about 3 for 300 balls, under 60 left out.   python3 -W ignore side.py ARM .. [YEARS=2026]
from lib66 import *
M=mlbplays(); O={n:ourplays(n) for n in ARM}; FT=np.array([-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30.]); print(YR,'feet to his side, from (toward third: minus):',f5(FT[:-1]))
def tab(d,c,lo=60): k=np.digitize(d.feet,FT)-1; return np.array([wm(d[c][k==i]*100.,d.w[k==i]) if (k==i).sum()>=lo else np.nan for i in range(12)])
def show(t,sel,cs=(('out','outs'),),only=None):
    for c,nm in cs:
        s=lambda d:sel(d)&(~d.thru if c=='conv' else True); a=tab(M[s(M)].assign(conv=lambda x:x.out),c); print('%-28s %-9s MLB %s |'%(t,nm,f5(a)),' |'.join('%s %s'%(n,f5(tab(d[s(d)].assign(conv=lambda x:x.out),c)-a,'%+4.0f')) for n,d in O.items()))
for p in (5,6,4):
    for a,b in ((60,70),(70,80),(80,90),(90,98),(98,130)): show('1. %s %d to %d mph'%(PN[p],a,b),lambda d:(d.pos==p)&(d.ev>=a)&(d.ev<b))
for p in (5,6,4):
    for R in (True,False): show('2. %s 90 up, batter %s'%(PN[p],'LR'[R]),lambda d:(d.pos==p)&(d.ev>=90)&(d.R==R))
for d in (M,*O.values()): d['had']=~d.thru
for p in (5,6,4):
    for a,b in ((.8,1.),(1.,1.2),(1.2,1.4),(1.4,1.6),(1.6,1.9),(1.9,2.5)): show('3. %s %.1f to %.1f s to his line'%(PN[p],a,b),lambda d:(d.pos==p)&(d.tline>=a)&(d.tline<b)&(d.ev>=70),(('had','has it'),('conv','out if so')))
