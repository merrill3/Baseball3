# The whole direction, the part past the lines too: a fit in which a foul only says "past 45 degrees on one side" (balls that can't have gone straight back: 90+ mph, -10 to 35 degrees).   SCR=.. python3 latent15.py ARM-SEED ..
from lib15 import *; from ours15 import ours; from scipy.optimize import minimize; from scipy.special import log_ndtr,ndtr
from multiprocessing import Pool
def cens(d,c,sx=()):   # mean on c; log spread on sx; -> coefficients
    X=np.c_[np.ones(len(d)),d[c].values.astype(float)]; Z=np.c_[np.ones(len(d)),d[list(sx)].values.astype(float)] if sx else np.ones((len(d),1)); y=np.where(d.fo,0,d.pull.values.astype(float)); fo=d.fo.values; k=X.shape[1]
    m0=np.r_[X.mean(0)]; s0=np.r_[1,X[:,1:].std(0)]; W=X/s0; b,*_=np.linalg.lstsq(W[~fo],y[~fo],rcond=None)
    def nll(p):
        mu=W@p[:k]; ls=Z@p[k:]; s=np.exp(ls); r=(y-mu)/s; a=(-45-mu)/s; h=(mu-45)/s; L=np.where(fo,np.logaddexp(log_ndtr(a),log_ndtr(h)),-.5*r*r-ls-.9189)
        pa=np.exp(-.5*a*a-.9189-L); ph=np.exp(-.5*h*h-.9189-L); gm=np.where(fo,(ph-pa)/s,r/s); gl=np.where(fo,-(a*pa+h*ph),r*r-1); return -L.mean(),-np.r_[W.T@gm,Z.T@gl]/len(y)
    q=minimize(nll,np.r_[b,3.1,np.zeros(Z.shape[1]-1)],jac=True,method='L-BFGS-B'); return dict(zip(['one']+c,q.x[:k]/s0)),q.x[k:],q.fun
def pick(d,lo=90): return d[(d.ev>=lo)&(d.la>=-10)&(d.la<35)].copy()
def data(names):
    M=parts(mlb([2024,2025,2026],False)); M['fo']=(M.foul==1); M=M[(M.fo|(M.inplay==1))&M.la.notna()&M.ev.notna()&(M.fo|(M.pull.abs()<=47))]; M.loc[~M.fo,'pull']=M.pull.clip(-45,45); O=ours(names,True); O['fo']=O.pull.abs()>45; return pick(M),pick(O)
def job(a): n,d,c,sx=a; b,s,f=cens(d.dropna(subset=c),c,sx); return '  %-22s '%n+' '.join('%s %+.2f'%z for z in b.items())+'   spread %.1f%s   n %d'%(np.exp(s[0]),''.join(' x e^(%.3f %s)'%(v,k) for v,k in zip(s[1:],sx)),len(d))
if __name__=='__main__':
    M,O=data(sys.argv[1:]); 
    for d in (M,O): d['z0']=d.z-2.55; d['d0']=d.depth-30
    L=[]
    for n,d in (('MLB',M),('ours',O)): L+=[(n+' nothing',d,['lm'],()),(n+' no depth',d,['lm','e','v9','inn','z0'],()),(n+' depth',d,['d0','lm','e','v9','inn','z0'],()),(n+' depth, spread',d,['d0','lm','e','v9','inn','z0'],('e',))]
    print('90+ mph, -10 to 35 degrees; fouled: MLB %.1f %%, ours %.1f %%'%(100*M.fo.mean(),100*O.fo.mean()))
    with Pool(4) as P: print('\n'.join(P.map(job,L,chunksize=1)))
