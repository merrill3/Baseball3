# 7b2t part 3: the fit on 2024 and 2025; flies alone, singles alone; 2024 alone judged on 2025.   python3 -I -W ignore fit1.py > out/fit1.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]; os.environ['OMP_NUM_THREADS']='1'
from fitlib import *
A=Data((2024,2025)); Y4,Y5=Data((2024,)),Data((2025,)); fl=(A.side==0)*1.; W=dict(all=(A,None),flies=(A,fl),singles=(A,1-fl),y2024=(Y4,None),y2025=(Y5,None))
OLD=pd.read_pickle(D_+'fit1.pkl') if os.path.exists(D_+'fit1.pkl') else {}   # and the best so far (more.py)
def job(a): k,i=a; d,u=W[k]; return k,score(d,ST_[i] if i<4 else OLD[k][0],use=u)
if __name__=='__main__':
    with Pool(4) as p: R=p.map(job,[(k,i) for k in W for i in range(4+(k in OLD))],1)
    B={k:min((r[1] for r in R if r[0]==k),key=lambda z:z[1]) for k in W}; pd.to_pickle(B,D_+'fit1.pkl')
    print('fitted, not measured. Seconds; error from the plays, times the root of (deviance over cells less five); every start\'s deviance after')
    for k,(q,v) in B.items():
        d,u=W[k]; m=np.r_[d.n>0,d.n>0] if u is None else np.r_[u,u]>0; sc=max(1,(v/(m.sum()-5))**.5); C=cov(d,q,u); e=np.sqrt(np.diag(C))*sc; print('  %-8s '%k+' '.join('%s %.2f (%.2f)'%x for x in zip(NM_,q,e))+' | deviance %.0f on %d'%(v,m.sum()-5)+' | '+' '.join('%.0f'%r[1][1] for r in R if r[0]==k))
        if k in('all','flies','singles'): z=C/np.sqrt(np.outer(np.diag(C),np.diag(C))); print('           go together: '+' '.join('%s%s %+.2f'%(NM_[i],NM_[j],z[i,j]) for i in range(5) for j in range(i)))
    G,O=A.pred(B['all'][0]); Gf,Of=A.pred(B['flies'][0]); Gs,Os=A.pred(B['singles'][0]); G6,O6=rule636(A.f); print('cell: he goes of 100, MLB 24-25, the fit, flies or singles alone, 636\'s rule on this bench [plays] || outs, MLB, the fit, alone, 636')
    for i,(n,j,k) in enumerate(A.c): x=(Gf,Gs)[j][i],(Of,Os)[j][i]; print('  %-32s %5.1f (%.1f) | %5.1f | %5.1f | %s [%d] || %d | %.1f | %.1f | %s'%(n,100*A.g[i]/A.n[i],100*np.sqrt(A.g[i]*(1-A.g[i]/A.n[i]))/A.n[i],100*G[i]/A.n[i],100*x[0]/A.n[i],'%5.1f'%(100*G6[k].mean()) if j==0 else '  -  ',A.n[i],A.o[i],O[i],x[1],'%.1f'%O6[k].sum() if j==0 else '-'))
    print('2024 alone, told for 2025: deviance %.0f (2025\'s own best %.0f)'%(Y5.dev(B['y2024'][0]),B['y2025'][1])); g,o=Y5.pred(B['y2024'][0])
    for t,k in (('from second',slice(0,9)),('from first, flies',slice(9,15)),('singles, under two',slice(15,18)),('singles, two out',slice(18,21))): print('  %-20s goes %.1f, told %.1f of 100 | outs %d, told %.1f'%(t,100*Y5.g[k].sum()/Y5.n[k].sum(),100*g[k].sum()/Y5.n[k].sum(),Y5.o[k].sum(),o[k].sum()))
