# 7b2u19: both sides' tries of second and two regressions. Counts only, no names.
import sys,os; HC=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HC+'/../r24-07b2u18',HC]
from lib686 import *; from scipy.stats import norm
HC=os.path.dirname(os.path.abspath(__file__)); BINS=(-6,-4,-2,0,2,4,6); S8=list(range(675,683)); S4=list(range(683,687)); S12=S8+S4
def reg(X,y,kind='logit',w=None):      # weights and errors; y may be odds (0..1)
    X=np.column_stack([np.ones(len(y))]+list(X)); b=np.zeros(X.shape[1]); w=np.ones(len(y)) if w is None else w
    for _ in range(60):
        z=X@b
        if kind=='logit': p=1/(1+np.exp(-z)); d=p*(1-p)
        else: p=np.clip(norm.cdf(z),1e-9,1-1e-9); d=norm.pdf(z)
        v=w*d*d/(p*(1-p)); I=(X.T*v)@X; s=np.linalg.solve(I,X.T@(w*d*(y-p)/(p*(1-p)))); b=b+np.clip(s,-3,3)
        if abs(s).max()<1e-8: break
    return b,np.sqrt(np.diag(np.linalg.inv(I)))
def width(d,o,m,w=None): x=np.asarray(d)-m; q=np.abs(x)<8; b,_=reg([x[q]],np.asarray(o,float)[q],w=None if w is None else w[q]); return -b[0]/b[1],1/b[1]      # midpoint (feet from the mean m), width (feet for one of log-odds)
def boot(k,f,n=200,seed=687):          # catcher-seasons drawn whole
    rng=np.random.default_rng(seed); ix=list(k.groupby('g').indices.values()); return np.array([f(k.iloc[np.concatenate([ix[i] for i in rng.integers(0,len(ix),len(ix))])]) for _ in range(n)]).std(0)
def curve(k,m,o='out'): x=(k.d-m).values; y=k[o].values.astype(float); return [(int(q.sum()),100*y[q].mean(),100*(y[q].mean()*(1-y[q].mean())/q.sum())**.5) for q in [(x>=c-1)&(x<c+1) for c in BINS]]
