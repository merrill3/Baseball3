# 7b2q6 part 3: the ball in front of him, cell by cell: goes of 100 (plays), second alone, under two out, by who has it and the ball's written direction (minus toward third); MLB beside hbfw and `second`, build seeds. Written after the build seeds were read.   python3 -I -W ignore bydir641.py > out/bydir.txt
import sys,os; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0+'/../r24-07b2q4'); from lib639 import *
g=lambda d:d[(d.outs<2)&(d.st=='2')&(d.d!='error')]; D=[('MLB',g(mlb()))]+[(a,g(ours(a))) for a in ('hbfw','second')]; D=[(n,d[d.y.isin((2024,2025,2026,635,636,637,638))]) for n,d in D]; E=[-45,-30,-22.5,-15,-7.5,0,7.5,15,22.5,30,45]
for n,ps in (('short',(6,)),('third',(5,)),('pitcher, catcher',(1,2)),('second',(4,)),('first',(3,)),('all',(1,2,3,4,5,6))):
    print(n)
    for a,d in D: d=d[d.pos.isin(ps)]; print('  %-7s'%a+' '.join('%11s'%('%.0f (%d)'%(100*k.r2.isin(['up','out']).mean(),len(k)) if len(k)>=25 else '-') for u,v in zip(E[:-1],E[1:]) for k in [d[(d.dir>=u)&(d.dir<v)]]))
print('columns:',' '.join('%.0f to %.0f'%x for x in zip(E[:-1],E[1:])))
