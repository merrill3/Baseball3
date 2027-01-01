# 7b2g4a (728), part 5: where balls go by launch, speed and side, degrees to pull, where fielded (MLB's written mark).   python3 -I -W ignore part5.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib728 import *
ok=lambda d:d[~d.high&d.la.notna()&d.p.notna()&d.ev.notna()]; M,O=ok(mlb()),ok(ours()); B=np.array([-99,-35,-25,-15,-5,5,15,25,35,99])
def rows(d): # of 1,000 by strip, mean of years and error; percentiles the same
    h=np.array([np.histogram(q.p,B)[0]/len(q)*1000 for _,q in d.groupby('y')]); c=np.sqrt(h.mean(0)*(1000-h.mean(0))/len(d)); u=np.array([np.percentile(q.p,[10,25,50,75,90]) for _,q in d.groupby('y')]); k=np.sqrt(len(h)); return h.mean(0),np.maximum(c,h.std(0,ddof=1)/k),u.mean(0),u.std(0,ddof=1)/k
print('strips, degrees to pull: under -35, then tens to 35, over 35 (the line is 45)')
for (a,b),EV in (((-90,10),((0,75),(75,95),(95,130))),((10,25),((0,130),)),((25,90),((0,130),))):
    for lo,hi in EV:
        for R in (True,False):
            f=lambda d:d[(d.la>=a)&(d.la<b)&(d.ev>=lo)&(d.ev<hi)&(d.R==R)]; m,o=f(M),f(O); p,q=rows(m),rows(o); e=np.hypot(p[1],q[1])
            print('launch %d to %d, %d to %d mph, %s (MLB %d, ours %d)'%(a,b,lo,hi,'right' if R else 'left',len(m),len(o))); print('   MLB  ',' '.join('%4.0f'%v for v in p[0]),'| 10 25 50 75 90:',' '.join('%5.1f'%v for v in p[2])); print('   ours ',' '.join('%4.0f'%v for v in q[0]),'|                ',' '.join('%5.1f'%v for v in q[2])); print('   less ',' '.join('%+4.0f'%v for v in q[0]-p[0]),'|                ',' '.join('%+5.1f'%v for v in q[2]-p[2])); print('   error',' '.join('%4.0f'%v for v in e),'|                ',' '.join('%5.1f'%v for v in np.hypot(p[3],q[3])))
