# MLB's fair balls turned back to where they left the bat, by our own bend (bendmap.py), then the rule fitted there: the numbers for the game.   SCR=.. python3 unbend.py OUT.json
import os,sys,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import rule15d as R; from scipy.stats import norm; from scipy.optimize import minimize; from multiprocessing import Pool
S=os.environ['SCR']; M=pd.read_pickle(S+'/m/bend.pkl'); F=np.arange(-75,75.1,.25)
def back(la,p):   # fielded to leaving
    o=np.array(p,float)
    for m in M: i=(la>=m['a'])&(la<m['b']); e=np.maximum.accumulate(F+np.polyval(m['B'],np.clip(F,-60,60))*np.clip((90-abs(F))/30,0,1)*(1 if m['a']<65 else 0)); o[i]=np.interp(o[i],e,F)
    return o
def lines(la): lo,hi=np.full(len(la),-45.),np.full(len(la),45.); [(lo.__setitem__((la>=m['a'])&(la<m['b']),m['lo'] if m['a']<65 else -45),hi.__setitem__((la>=m['a'])&(la<m['b']),m['hi'] if m['a']<65 else 45)) for m in M]; return lo,hi
def nll(v,D):
    p,u,a,k,inn,ev,f,cl,lo,hi=D
    if v[5]<2 or v[6]<0 or v[7]<0 or v[8]<20: return 1e12
    m,s=R.ms(v,u,a,k,inn,ev); K=norm.cdf((hi-m)/s)-norm.cdf((lo-m)/s)+1e-12; g=f&~cl; o=~f&cl; return -(np.sum(norm.logpdf(p[f],m[f],s[f]))-np.sum(np.log(K[g]))+np.sum(np.log(1-K[o]+1e-9)))
def arr(x): D=list(R.arr(x)); la=x.launch_angle.values; lo,hi=lines(la); f=D[6]; p=D[0].copy(); p[f]=np.clip(back(la[f],D[0][f]),lo[f],hi[f]); return (p,*D[1:],lo,hi)
def job(a): n,free,D=a; v=np.array([16.7,-.56,-.99,1.55,.0137,7.8,4.4,10.4,60,2.6,9.3 if 'inn' in free else 0,0]); return n,free,*fit(free,D,v)
def fit(free,D,v0): o=R.nll; R.nll=nll; r=R.fit(free,D,v0); R.nll=o; return r
if __name__=='__main__':
    d=pd.read_pickle(S+'/m/dirk.pkl'); d=d[(d.k>.3)&np.isfinite(d.k)]; r=np.random.default_rng(3).permutation(len(d)); D=arr(d.iloc[r[:45000]]); b=['A','gl','gh','B0','B1','s0','s2','kk']
    with Pool(4) as P: Z=P.map(job,[('nine',b+['inn'],D),('eight',b,D),('nine less B1',[c for c in b if c!='B1']+['inn'],D),('+ caps',b+['inn','cap','Bm'],D)],chunksize=1)
    for n,f,v,c in Z: print('%-13s misfit %+.0f'%(n,c-Z[0][3]),' '.join('%s %.4g'%z for z in zip(R.N,v)))
    json.dump(dict(zip(R.N,map(float,Z[0][2]))),open(sys.argv[1],'w'))
