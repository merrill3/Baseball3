# 7b2q6 part 2, the one mend: its control at MLB's regime (plan.md).   python3 -I -W ignore mend641.py > out/mend641.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib641 import *; from multiprocessing import Pool
HELD=dict(width=.07,top=.95)
def job(a): l,m,o,s,outs,first=a; return l,full5(m,o,s,outs,HELD if outs else {},first)
if __name__=='__main__':
    H=pd.read_pickle('/root/w/H641.pkl'); X=H[H.occ==2]; R=X[X.arm=='nearR']; key=lambda q:pd.MultiIndex.from_frame(q[['y','F','ev']]); O=X[~key(X).isin(key(R))]; S2=(X.F-X.F8).mean()/4; t=pd.read_pickle('/root/w/Q641.pkl')['all']['t']; d,j=list(t[5:10]),t[10]; r=np.random.default_rng(6); J=[]
    for ak in (0.,.12,.32):
        for k in range(10):
            m=R.sample(5450,random_state=k).copy(); m['k']=draw5(m,[ak,.1,.07,.95]+d+[j,.85,.99,.99,.85,.6],r)
            for w in (0,1): J.append(((ak,w,k),m,O,S2,bool(w),k==0))
            if k==0: print('ask %.2f: a set has %d throws at him, %d out; of 100 who go thrown at %.1f'%(ak,(m.k>1).sum(),(m.k==3).sum(),100*(m.k>1).sum()/(m.k>0).sum()))
    with Pool(4) as p: Q=dict(p.map(job,J,1))
    for w,n in ((0,'(i) every throw told'),(1,'(ii) outs only')):
        ok=True; print('\n'+n)
        for ak in (0.,.12,.32):
            q=Q[ak,w,0]; ten=np.array([Q[ak,w,k]['t'][0] for k in range(10)]); off=(q['t'][0]-ak)/q['err']; g=q['err']<=.5 and abs(off)<=2 and abs(ten.mean()-ak)<=.05; ok&=bool(g); print('  ask %.2f read %.3f (plays %.3f, seasons %.3f) %+.1f errors | 2 ft %+.3f %+.3f | ten %.3f %.3f (%s) %s\n     %s'%(ak,q['t'][0],q['plays'],q['season'],off,q['up'],q['dn'],ten.mean(),ten.std(ddof=1),' '.join('%.2f'%x for x in ten),'pass' if g else 'FAIL',say5(q)))
        print('  '+('PASSES' if ok else 'FAILS'))
