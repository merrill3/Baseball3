# 7b2h7a's shared parts: 617's balls and gates (lib7), my bench (fly7.js), every output in my own out/.
import sys,os; ME=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ME+'/../r24-07b2h7'); import lib7; from lib7 import *; import warnings; warnings.filterwarnings('ignore')
OUT7=ME+'/out/'; lib7.O7=OUT7; O7=OUT7; N_=[0]
def f7(w,a=1.,b=1.,**q):
    N_[0]+=1; f='%s/v%d-%d.in'%(TMP,os.getpid(),N_[0]); x=np.column_stack([w[IN].values,np.broadcast_to(a,len(w)),np.broadcast_to(b,len(w))]); x.astype('f4').tofile(f); e=dict(os.environ,Q=json.dumps(q)); P=[subprocess.Popen(['node',ME+'/fly7.js',f,f+'.o',str(i),'4'],env=e) for i in range(4)]
    assert all(p.wait()==0 for p in P); o=np.concatenate([np.fromfile('%s.o.%d'%(f,i),'f4') for i in range(4)]).reshape(-1,4).astype(float); [os.remove('%s.o.%d'%(f,i)) for i in range(4)]; os.remove(f); return pd.DataFrame(o,columns='r t s0 dir'.split(),index=w.index)
DB=(-45,-30,-15,0,15,30,45.1); LN=(25,30,35,40,50); cut=lambda x,b: pd.cut(x,b,right=False,labels=False)
D['d'],S['d']=cut(D.p,DB),cut(S.p,DB); D['l'],S['l']=cut(D.la0,LN),cut(S.la0,LN); S['R']=S.L==0
like=lambda t,r,T0=None,R0=None: t-((S.t if T0 is None else T0)-SL*((S.dist if R0 is None else R0)-r))   # seconds at like distance, ours less the other's
def deals(d,n=6,a=1.,b=1.,seed=2000,**q):   # ours averaged over n deals of the draws (proof2: one deal moves a cell's feet by .6 to .8)
    o=[f7(draws(d,seed+i),a,b,**q) for i in range(n)]; return sum(o)/n
