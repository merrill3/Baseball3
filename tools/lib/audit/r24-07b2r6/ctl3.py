# 7b2r6 part 3's control: the extras on tag-ups, our own plays: zero (two sets of eight seasons), and cD (legs .03, one3 .15).   python3 -W ignore ctl3.py > out/ctl3.txt
from faults import *
A={'zero 591-598':[Q[0]],'zero 603-606, 619-622':Q[1:],'zero 591-594':[('hbf',[591,592,593,594],'/root/w/r632')],'cD 591-594':[('cD',[591,592,593,594],'/root/w/r632')]}
if __name__=='__main__':
    import faults; faults.DS={k:pd.concat([ourfly(*q) for q in v],ignore_index=True) for k,v in A.items()}
    with Pool(4) as p: R={x[0]:x for x in p.map(faults.one,[(w,to,n) for w in A for to,T in ((4,T4),(3,T3)) for n in T],2)}
    for to,T in ((4,T4),(3,T3)):
        print('== third to home' if to==4 else '== second to third')
        for n in T:
            v=[(R[w,to,n][1][2],R[w,to,n][2][2]) for w in A]; d,e=v[3][0]-v[2][0],np.hypot(v[3][1],v[2][1]); print('  %-34s '%n+' | '.join('%s %+.3f (%.3f) %.1f'%(w,*x,abs(x[0]/x[1])) for w,x in zip(list(A)[:2],v))+' || cD less hbf %+.3f (%.3f)'%(d,e)+('   ZERO FAILS' if any(abs(x[0])>2*x[1] for x in v[:2]) else ''))
