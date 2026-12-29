# 7b2t: how flat the fit is. Each unknown held at the ends of the answer's range (and the pair's, both held), the others fitted again: points of deviance lost, over the fit's own misfit (deviance over cells less five); where the others went. With outs and without them.   python3 -I -W ignore flat.py > out/flat.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]; os.environ['OMP_NUM_THREADS']='1'
from fitlib import *
A=Data((2024,2025)); B=pd.read_pickle(D_+'fit1.pkl'); fl=(A.side==0)*1.; W=dict(all=None,flies=fl,singles=1-fl)
def job(a): w,i,v=a; p=B[w][0].copy(); p[i]=v; q=p.copy(); r=score(A,p,use=W[w],fix=(i,),it=8); return a,r
if __name__=='__main__':
    J=[(w,i,v) for w in W for i in range(5) for v in ANS[NM_[i]]]
    with Pool(4) as p: R=dict(p.map(job,J,1))
    for w in W:
        p,v=B[w]; m=2*(len(A.n) if W[w] is None else int(W[w].sum()))-5; sc=max(1,v/m); print('%s: best %s, deviance %.0f on %d'%(w,' '.join('%s %.2f'%x for x in zip(NM_,p)),v,m))
        for i in range(5): print('  '+' | '.join('%s held at %.2f: +%.1f, then %s'%(NM_[i],x,(R[(w,i,x)][1]-v)/sc,' '.join('%s %.2f'%(NM_[j],R[(w,i,x)][0][j]) for j in range(5) if j!=i)) for x in ANS[NM_[i]]))
    for w in W:   # going rates alone: how the pairs run together, against going and outs
        p,v=B[w]; q=np.clip(p,LO+.05,HI-.05); u=W[w]
        J=slopes(A,q); G,O=A.pred(q); G=np.clip(G,.02,A.n-.02); wg=A.n/(G*(A.n-G)); wo=1/np.maximum(O,.02); U=np.ones(len(A.n)) if u is None else u; k=len(A.n)
        for t,x in (('going alone',np.r_[wg*U,0*wo]),('going and outs',np.r_[wg*U,wo*U])): C=np.linalg.pinv(J@(x[:,None]*J.T)+1e-9*np.eye(5)); z=C/np.sqrt(np.outer(np.diag(C),np.diag(C))); print('%-8s %-15s errors '%(w,t)+' '.join('%s %.2f'%y for y in zip(NM_,np.sqrt(np.diag(C))))+' | together '+' '.join('%s%s %+.2f'%(NM_[i],NM_[j],z[i,j]) for i in range(5) for j in range(i)))
