# 7b2f9 (651), part 7, control 1 against its own noise: each season of ours against the other seven, all on squares.   python3 -I -W ignore ctl1.py
import sys; sys.path.insert(0,'.'); sys.argv=['x','NONE']; from seas7 import *
S=(607,608,609,610,631,632,633,634); Z={s:our(seeds=(s,),seed=s) for s in S}; v=[]
for s in S: A=pd.concat([Z[q] for q in S if q!=s]); v.append(level(A,Z[s])[0]); print(s,'through of 1,000 charged or had %.1f; less the other seven %+.1f'%(1000*Z[s].thru.mean(),v[-1]))
v=np.array(v); print('mean %+.2f, sd %.2f -> error of a mean of four seasons %.2f, of four against four %.2f'%(v.mean(),v.std(ddof=1),v.std(ddof=1)/2*(7/8)**.5,v.std(ddof=1)*(7/8)**.5/2**.5))
A,B=[pd.concat([Z[q] for q in g]) for g in (S[:4],S[4:])]; print('607-610 less 631-634: %+.1f'%level(B,A)[0]); 
