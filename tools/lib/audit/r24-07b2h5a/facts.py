# 590: the fact sheet's chops tables: launch under -30 and under -45, by exit speed: hits, pitcher, catcher, of 100; feet from home where each has it (10 25 50 75 90).   python3 -W ignore facts.py ARM .. [YEARS=2026]
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2f-reach']; from lib43 import *
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); E=((30,40),(40,50),(50,60),(60,70),(70,80),(80,95)); f=lambda v:' '.join('%3.0f'%x if x==x else '  .' for x in v)
print(Y,'exit speed 30 40 50 60 70 80-95')
for lo in (-30,-45):
    for n in ['MLB']+[a for a in sys.argv[1:] if '=' not in a]:
        d=real(Y) if n=='MLB' else toss(n,Y); d['r_']=np.hypot(d.wx,d.wy) if n=='MLB' else np.hypot(d.x,d.yy); d=d[d.la<lo]; z=[d[(d.ev>=a)&(d.ev<b)] for a,b in E]; q=lambda p:' | '.join((lambda v:f(np.percentile(v,[10,25,50,75,90])) if len(v)>=30 else '.')(x.r_[x.pos==p].dropna()) for x in z)
        print('under %d %-5s hits %s ; P %s ; C %s\n      P feet %s\n      C feet %s'%(lo,n,f([100*(x.hit>0).mean() for x in z]),f([100*(x.pos==1).mean() for x in z]),f([100*(x.pos==2).mean() for x in z]),q(1),q(2)))
