# 7b2q8 part 1, after the proof missed its gate: the rows outside two errors, each arm as played against its own chances as built (no weights at all).   python3 -I -W ignore diag643.py > out/diag.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib643 import *
print('row, plays with the way open | went | expected (its own draws\' error) | errors')
for a in ('second2','second2s','second2n'):
    q=load(a); N=arm(a); p=pgo(q,N); o=(q.open==1)&(q.occ==2)&(q.code!=4); print(a)
    def r(n,m): m=(m&o).values; e=(p*(1-p))[m].sum()**.5; g=(q.go==1).values[m].sum(); print('  %-34s %5d | %5.1f | %5.1f (%.1f) | %+.1f'%(n,m.sum(),100*g/m.sum(),100*p[m].mean(),100*e/m.sum(),(g-p[m].sum())/e))
    r('all',q.P|~q.P); r('line to -30',q.sp<-30); r('22 to 30',(q.sp>=22.5)&(q.sp<30)); r('pitcher, catcher',q.P); r('second',q.pos==4); r('short',q.short); r('one out',q.outs==1); r('none out',q.outs==0)
    b=((q.go==1)&(q.choice!=4)).values; t=pth(q,N)
    for n,m in (('all',b),('second alone, none out',b&(q.outs==0).values&(q.occ==2).values)): print('  thrown at, %-23s %5d | %5d | %5.1f (%.1f) | %+.1f'%(n,m.sum(),(q.choice==3).values[m].sum(),t[m].sum(),(t*(1-t))[m].sum()**.5,((q.choice==3).values[m].sum()-t[m].sum())/(t*(1-t))[m].sum()**.5))
