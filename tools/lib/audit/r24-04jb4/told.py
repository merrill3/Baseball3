# MLB's own balls told: singles, doubles, homers and catches for 100 by launch, by speed and by direction, MLB beside arms.   SCR=.. python3 told.py BALLS NAME=TOSS.f32 ..
import sys; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); A=sys.argv[2:]; 
from cells import *
for t,col,E in(('launch','launch_angle',[8,14,20,25,30,35,40,50,60,90]),('speed','launch_speed',[40,70,80,90,95,100,105,115]),('pull','pull',[-45,-30,-15,0,15,30,45])):
    print(t.ljust(14),' '.join('%7d'%e for e in E[:-1]),'     all')
    for l,f in(('singles',lambda d:d.k==1),('doubles',lambda d:d.k==2),('triples',lambda d:d.k==3),('homers',lambda d:d.k==4),('caught, of',lambda d:d.cof),('caught, inf',lambda d:d.cin)):
        for n,d in Z: x=f(d)*100.; print(('  %-11s %-4s'%(l,n)).ljust(18),' '.join('%7.1f'%v for v in x.groupby(pd.cut(d[col],E,right=False),observed=False).mean()),'%8.2f'%x.mean())
