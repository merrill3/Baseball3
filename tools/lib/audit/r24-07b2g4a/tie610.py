# 7b2g4a (728): 610's tie on 610's own cut (all balls touched, those glanced back with them, camera's error on, launch under 9.5, its seven strips of direction), joined beside the counts 610 printed for MLB. Chosen after the first rows.   python3 -I -W ignore tie610.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib728 import *
a=pd.read_pickle('/root/w/o-first.pkl'); b=ours(); print('fair rows the same as in the first play:',len(a)==len(b) and np.allclose(a.drop(columns='y').astype(float).fillna(0),b.drop(columns='y').astype(float).fillna(0)))
f=ours(True,1); f=f[~f.high&(f.bs>=50)]; print('balls touched %d, glanced back %.1f of 100, fair %.1f'%(len(f),100*f.x2.mean(),100*(f.res==2).mean()))
for R,A in ((True,'31 30 31 35 39 45 51'),(False,'30 29 30 35 40 46 53')):
    print('  %-5s MLB (610, even games) %s'%('right' if R else 'left',A)); k=f[f.R==R]; g=np.digitize(k.ad,[-20,-12,-4,4,12,20])
    for l in (9.5,0,-10):
        v=np.array([[100*(k.la.values[(g==i)&(k.y==y)]<l).mean() for i in range(7)] for y in SEEDS]); print('     ours under %4.1f %s | error %s'%(l,' '.join('%.0f'%x for x in v.mean(0)),' '.join('%.1f'%x for x in v.std(0,ddof=1)/2)))
