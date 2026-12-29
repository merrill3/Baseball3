# 7b2q4, written after out/beside.txt was seen: throws at a man not forced, of 100 who go, and outs of 100 throws. MLB: put out at the next base, or all safe on a choice or a choice with an error (the throw went at a runner). Ours: the recorder's first throw, or the out.   python3 -I -W ignore tries.py > out/tries.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib639 import *
M=mlb(); O={a:ours(a) for a in ('near','nearR')}
def q(d,k,ps,m):
    c='r%d'%k; x=d[(d.outs<2)&d.pos.isin(ps)&d[c].isin(['up','out'])&((d.st!='2') if k==3 else (d.st=='2'))]; out=x[c]=='out'
    t=out|((x.events=='fielders_choice') if m else (x.throw1==k+1)); return '%5.1f thrown at, %5.1f out of those (%4d)'%(100*t.mean(),100*out.sum()/max(1,t.sum()),len(x))
for k,n in ((3,'man on third'),(2,'man on second alone')):
    for w,ps in (('pitcher, catcher',(1,2)),('first',(3,)),('second',(4,)),('third',(5,)),('short',(6,)),('all',(1,2,3,4,5,6))): print('%-20s %-17s MLB %s | near %s | nearR %s'%(n,w,q(M,k,ps,1),q(O['near'],k,ps,0),q(O['nearR'],k,ps,0)))
s=pd.read_pickle('/root/w/s639.pkl')[['game_pk','at_bat_number','at','pos']].rename(columns={'pos':'sp'}); X=M.merge(s,on=['game_pk','at_bat_number']); X=X[(X.pos==X.sp)&X.pos.isin((4,6))]
print('\nMLB, short and second, man on third, by where he stood:'); 
for a in ('in','half','back'): print('  %-5s %s'%(a,q(X[X['at']==a],3,(4,6),1)))
