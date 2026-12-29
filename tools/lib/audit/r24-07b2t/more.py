# 7b2t: more starts for the told form, drawn over the whole range searched (after lead5.txt showed where a better place could be; 2026 closed). Keeps the best of old and new in fit1.pkl.   python3 -I -W ignore more.py > out/more.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]; os.environ['OMP_NUM_THREADS']='1'
from fitlib import *
A=Data((2024,2025)); B=pd.read_pickle(D_+'fit1.pkl'); fl=(A.side==0)*1.; W=dict(all=None,flies=fl,singles=1-fl); rg=np.random.default_rng(3)
P_=np.column_stack([rg.uniform(a,b,400) for a,b in ((.1,1.4),(.05,.8),(-.1,.8),(0,1.4),(.45,1.5))]); P_=np.vstack([[.9,.15,.35,1.,.8],[1.,.3,.3,.9,.7],P_])
def dv(p): G,O=A.pred(p); d=devs(G,O,A.g,A.o,A.n); return [(d*(1. if W[w] is None else W[w])).sum() for w in W]
def job(a): w,i=a; return w,score(A,P_[i],use=W[w],it=10)
if __name__=='__main__':
    with Pool(4) as p:
        V=np.array(p.map(dv,list(P_),4)); J=[(w,i) for z,w in enumerate(W) for i in np.argsort(V[:,z])[:6]]; R=p.map(job,J,1)
    for w in W:
        r=sorted([x[1] for x in R if x[0]==w],key=lambda z:z[1]); print('%s: before %.0f'%(w,B[w][1])); [print('   %.0f  '%v+' '.join('%s %.2f'%x for x in zip(NM_,q))) for q,v in r]
        if r[0][1]<B[w][1]: B[w]=r[0]
    pd.to_pickle(B,D_+'fit1.pkl')
