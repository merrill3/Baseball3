# 7b2y3c (736): the two "throw" rows of the 75 that jump (first, pitcher). 714's reader knows one fielder a play, the one charged, so a missed catch is filed as a ball the COVERING man had and threw away. 736's own recorder notes who had the ball and who is charged apart.   python3 -I -W ignore throws736.py >> out/rows736-gb.txt   (after read736.py, whose packed rows it reads)
import pandas as pd,numpy as np
def val(o,k,N): v=[k[o.y==s].sum()/N[o.y==s].sum() for s in sorted(o.y.unique())]; q=k.sum()/N.sum(); return 100*q,100*max(np.sqrt(q*(1-q)/N.sum()),np.std(v,ddof=1)/len(v)**.5)
print('grounders a man had, of 100: his own throw away (the ball\'s fielder and the charged one the same) | with catches missed by him filed under him, as 714 does')
Z={}
for a in ('joined2','joined2n','y4','y4n'): o=pd.read_pickle('/root/w/o736-%s.pkl'%a); o=o[o.k0.eq('g')&(o.foul==0)]; Z[a]=o
for p,n in ((3,'first'),(1,'pitcher')):
    r={}
    for a,o in Z.items(): e=o.code.eq('E')&o.what.eq('wild')&o.by.eq(p); m=e&o.pos.ne(p); N=o.pos.eq(p); r[a]=(val(o,e&N,N),val(o,e,N|m))
    d=lambda a,b:(r[a][0][0]-r[b][0][0])/np.hypot(r[a][0][1],r[b][0][1]); print('  %-8s '%n+' | '.join('%s %.2f (%.2f), %.2f'%(a,*x[0],x[1][0]) for a,x in r.items())+' || own throws, y4 from joined2 %+.1f errors, joined2 from joined2n %+.1f'%(d('y4','joined2'),d('joined2','joined2n')))
