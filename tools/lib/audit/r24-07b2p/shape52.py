# 7b2p (552), paper: the step's shape. For each kind MLB's 10 25 50 75 90 by pitcher against the plainest forms: even (547d's), and leaning (a shifted lognormal, one number more). Fitted on the form itself (a million draws), never on our 621 pitchers, whose draws are the same in every league.
#   python3 -W ignore shape52.py MLB|547d     (547d: its printed tables, before MLB's files are here)
import sys,json,os,numpy as np,pandas as pd; from scipy.optimize import minimize
P=[10,25,50,75,90]; KD=['four-seam','sinker','cutter','slider','sweeper','curve','change','splitter']; C=[None,'SI','FC','SL','ST','CU','CH','FS']; H=os.path.dirname(os.path.abspath(__file__))
r=np.random.default_rng(3); N=400000; z=np.clip(r.standard_normal(N),-3,3); A=94.4+2.25*r.standard_normal(N); e=r.standard_normal(N)*.12   # e: what 50 to 700 pitches leave of his own scatter
def lean(z,k): return z if abs(k)<1e-6 else (np.exp(k*k/2)-np.exp(-k*z))/np.sqrt(np.exp(k*k)*(np.exp(k*k)-1))
def pct(k,m,s,l): return np.percentile((0 if k==6 else -(m/94.4)*(A-94.4))-m+s*lean(z,l)+e*(k!=1),P)
def fit(k,T,W,free,l0=0):
    f=lambda x:(((pct(k,x[0],x[1],x[2] if free else l0)-T)/W)**2).sum()
    b=min((minimize(f,[-T[2],(T[4]-T[0])/2.56]+([g] if free else []),method='Nelder-Mead',options=dict(xatol=1e-3,fatol=1e-3,maxiter=160)) for g in ((.1,.4) if free else (0,))),key=lambda o:o.fun); x=list(b.x)+([] if free else [l0]); return x,b.fun,pct(k,*x)
if __name__=='__main__':
    if sys.argv[1]=='547d':
        M={1:(-.8,-.5,-.4,-.3,-.1),2:(-6.7,-5.5,-4.3,-3.4,-2.4),3:(-11.2,-9.9,-8.5,-7.3,-6.1),4:(-14.0,-12.8,-11.5,-10.3,-9.3),5:(-17.6,-15.7,-13.7,-12.1,-10.7),6:(-10.7,-9.2,-7.5,-6.3,-5.4),7:(-11.1,-9.5,-8.2,-6.6,-5.3)}; W={k:np.ones(5)*(.1 if k==1 else .3) for k in M}
    else:
        g=pd.read_pickle('/root/w/v/g-mlb.pkl')['v']; w=json.load(open(H+'/out/widths.json')); M={k:[g['step %s %d'%(KD[k],p)] for p in P] for k in range(1,8)}; W={k:np.array([w['step %s %d'%(KD[k],p)] for p in P]) for k in M}
    f=lambda v:' '.join('%6.2f'%x for x in v)
    for k in range(1,8):
        T=np.array(M[k]); print('%-9s MLB    %s   within %s'%(KD[k],f(T),f(W[k])))
        for n,fr,l in (('even',0,0),('leaning',1,0)):
            x,c,q=fit(k,T,W[k],fr,l); print('          %-7s %s   mean step %.2f (share %.4f), spread %.2f, lean %.2f | farthest %.2f of its width'%(n,f(q),-x[0],1-x[0]/94.4,x[1],x[2],np.abs((q-T)/W[k]).max()))
    print('one lean for every kind: worst of its width, by kind'); 
    for l in (.1,.15,.2,.25,.3,.35): print('  %.2f'%l,' '.join('%s %.2f'%(C[k],np.abs((fit(k,np.array(M[k]),W[k],0,l)[2]-M[k])/W[k]).max()) for k in range(1,8)))
