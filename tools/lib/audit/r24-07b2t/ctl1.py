# 7b2t controls (b) and (c): planted numbers, outcomes drawn on MLB's own plays (2024, 2025), fitted back. (c): the plays' places moved by 12 ft (each way) after the draw.   python3 -I -W ignore ctl1.py > out/ctl1.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]; os.environ['OMP_NUM_THREADS']='1'
from fitlib import *
A=Data((2024,2025)); N=Data((2024,2025),noise=12.,seed=5); PL=[np.array(x) for x in ((.9,.4,.5,.5,.85),(.6,.6,.2,.2,1.))]
def job(a):
    i,s,noisy=a; rg=np.random.default_rng(100*i+s); G,O=A.pred(PL[i]); g=rg.binomial(A.n.astype(int),np.clip(G/A.n,0,1)); o=rg.poisson(O); d=N if noisy else A; q,v=search(lambda p:d.dev(p,g,o),[PL[i]+[.2,.1,-.15,.2,-.1],PL[i]+[-.2,.2,.2,-.1,.2]],250); return i,noisy,q,v
if __name__=='__main__':
    J=[(i,s,z) for i in (0,1) for z in (0,1) for s in range(6)]
    with Pool(4) as p: R=p.map(job,J,1)
    for i in (0,1):
        print('planted  '+' '.join('%s %.2f'%x for x in zip(NM_,PL[i])))
        for z in (0,1): q=np.array([r[2] for r in R if r[0]==i and r[1]==z]); d=[r[3] for r in R if r[0]==i and r[1]==z]; print('  %s: mean '%('places moved 12 ft' if z else 'as they are      ')+' '.join('%s %.2f (sd %.2f)'%x for x in zip(NM_,q.mean(0),q.std(0,ddof=1)))+' | deviance %.0f on %d'%(np.mean(d),2*len(A.n)-5)+' | D+T %.2f (%.2f)'%((q[:,3]+q[:,4]).mean(),(q[:,3]+q[:,4]).std(ddof=1)))
