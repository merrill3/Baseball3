# 7b2p (552): why a runner on third tags less with v3: the flies, or his rate on the same fly? Pooled over the tries and the judged seasons.   python3 -W ignore tag52.py
import sys,os,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r')
from both import ours
from multiprocessing import Pool
D='/root/w/r8'; J=[('c1',(104,105,106,107)),('v2',(104,105,106,107)),('c1',(461,462,463,464)),('v3',(461,462,463,464))]
def g(j): d=ours(j[0],list(j[1]),D); return d[d.kind=='f3h']
if __name__=='__main__':
    with Pool(2) as p: F=p.map(g,J)
    print('columns',list(F[0].columns))
    b=pd.concat([F[0],F[2]]); v=pd.concat([F[1],F[3]]); n=lambda x:'%.2f'%(100*x.took.mean())
    print('all: base',n(b),len(b),'with speeds',n(v),len(v),'change %.2f, error by count %.2f'%(100*(v.took.mean()-b.took.mean()),100*(.2/len(b)+.2/len(v))**.5))
    num=[c for c in b.columns if b[c].dtype.kind=='f' and b[c].nunique()>50]; print('means (base, with speeds):',{c:(round(b[c].mean(),2),round(v[c].mean(),2)) for c in num})
    for c in num:
        q=np.unique(b[c].quantile(np.linspace(0,1,11)).values); q[0],q[-1]=-1e9,1e9; cb,cv=pd.cut(b[c],q),pd.cut(v[c],q)
        rb,rv=b.took.groupby(cb).mean(),v.took.groupby(cv).mean(); sb,sv=cb.value_counts(normalize=True).sort_index(),cv.value_counts(normalize=True).sort_index()
        print('by %-8s from the balls %+.2f, from his rate on the same ball %+.2f | base %s | speeds %s'%(c,100*((sv-sb)*rb).sum(),100*((rv-rb)*sv).sum(),' '.join('%.0f'%(100*x) for x in rb),' '.join('%.0f'%(100*x) for x in rv)))
    for l,x in (('base',b),('speeds',v)): print(l,'feet from home where it is caught: mean %.1f (error %.1f), 10 25 50 75 90'%(x.dist.mean(),x.dist.std()/len(x)**.5),np.percentile(x.dist,[10,25,50,75,90]).round(0),'| under 250 ft %.1f of 100'%(100*(x.dist<250).mean()))
