# 7b2f6c (574), 4: the hole read by the ball's direction and not by the fielder's feet: of 100 low balls at 90 mph up, by 4 degrees: through; the third baseman's outs and hits; the shortstop's.   python3 -W ignore hole.py ARM .. [YEARS=2026]
from lib66 import *
m=real(YR); F_={'MLB':m,**{a:toss(a,YR) for a in ARM}}; E=np.arange(-46,-1,4)
print(YR,'direction from',' '.join('%5d'%v for v in E[:-1]))
for a,b in ((60,90),(90,98),(98,130)):
  for R in (True,False):
    T={}
    for n,d in F_.items():
        x=d[(d.R==R)&(d.ev>=a)&(d.ev<b)&(d.la>=-30)&(d.q>=-46)&(d.q<E[-1])]; k=np.digitize(x.q,E)-1; N=np.bincount(k,minlength=len(E)-1).astype(float); f=lambda s:100*np.bincount(k[s.values],minlength=len(E)-1)/N
        T[n]=dict(thr=f(x.thru),o5=f((x.pos==5)&x.out),h5=f((x.pos==5)&(x.hit>0)),o6=f((x.pos==6)&x.out),h6=f((x.pos==6)&(x.hit>0)),oth=f((x.pos<=4))); T[n]['n']=N
    print('%d to %d mph, against %s | MLB plays %s'%(a,b,'LR'[R],' '.join('%5d'%v for v in T['MLB']['n'])))
    for c,t in (('thr','through'),('o5','3B outs'),('h5','3B hits'),('o6','SS outs'),('h6','SS hits'),('oth','others')):
        print('   %-8s MLB %s'%(t,' '.join('%5.0f'%v for v in T['MLB'][c])),*('| %s %s'%(n,' '.join('%+5.0f'%v for v in T[n][c]-T['MLB'][c])) for n in ARM))
