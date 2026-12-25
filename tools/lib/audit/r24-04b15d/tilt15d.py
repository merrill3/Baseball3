# The turn from the bat's tilt (the architect's 509c) beside rule8's fitted turn, before the lines cut it; fitted on 40,000 of MLB's balls, fair and foul, told on 120,000 others.   SCR=.. python3 tilt15d.py
#   by swing: Savant's own tilt of each swing. by height: tilt = 33.2 - 7 a foot over 2.25 ft (MLB's own, 509c), its spread 5.5 widening the ball's spread: what the game could do.
import os,sys,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import unbend as U; from scipy.stats import norm; from scipy.optimize import minimize; from multiprocessing import Pool
S=os.environ['SCR']; V0=dict(A=13.84,g=.449,q=7.373,B0=1.278,s0=6.19,sl=4.99,kk=10.95,inn=7.7,c=1.); ST=dict(A=2,g=.1,q=3,B0=.1,s0=1,sl=1,kk=2,inn=1,c=.1)
def ms(v,D,X,mode):
    p,u,a,k,inn=D[:5]; w=np.clip(u,-70,70); tl,z=X; h=np.clip(33.2-7*(z-2.25),15,45); r=np.radians
    turn={'rule':v['g'],'swing':v['c']*np.tan(r(np.clip(tl,5,60))),'height':v['c']*np.tan(r(h))}[mode]; m=v['A']-turn*w-v['q']*w*abs(w)/1000+v['B0']*a+v['inn']*inn; s=(v['s0']+v['sl']*w*w/1000)*(1+v['kk']*np.clip(1-k,0,.7)**2)
    if mode=='height': s=np.hypot(s,v['c']*r(5.5)/np.cos(r(h))**2*w)
    return m,s
def nll(v,D,X,mode):
    if v['s0']<1 or v['sl']<0 or v['kk']<0: return 1e12
    m,s=ms(v,D,X,mode); p,f,cl,lo,hi=D[0],*D[6:10]; K=norm.cdf((hi-m)/s)-norm.cdf((lo-m)/s)+1e-12; g=f&~cl; o=~f&cl; return -(np.sum(norm.logpdf(p[f],m[f],s[f]))-np.sum(np.log(K[g]))+np.sum(np.log(1-K[o]+1e-9)))
def fit(z):
    n,mode,F,D,X=z; v=dict(V0); v['q']=v['q'] if 'q' in F else 0; x=np.array([v[c] for c in F]); g=lambda x:nll({**v,**dict(zip(F,x))},D,X,mode)
    for r in range(4): x=minimize(g,x,method='Nelder-Mead',options=dict(maxiter=260,initial_simplex=np.vstack([x]+[x+np.eye(len(F))[i]*ST[c]*(1 if r==0 else .4) for i,c in enumerate(F)]))).x
    v.update(zip(F,map(float,x))); return n,mode,F,v
if __name__=='__main__':
    d=pd.read_pickle(S+'/m/dirk.pkl'); d=d[(d.k>.3)&np.isfinite(d.k)&d.swing_path_tilt.notna()&d.plate_z.notna()]; r=np.random.default_rng(3).permutation(len(d)); a,h=d.iloc[r[:40000]],d.iloc[r[300000:420000]]; X=lambda x:(x.swing_path_tilt.values.astype(float),x.plate_z.values.astype(float)); D,Z=U.arr(a),U.arr(h); XA,XZ=X(a),X(h); b=['A','B0','s0','sl','kk','inn']
    J=[('rule8',"rule",b+['g','q'],D,XA)]+[(f'{m}: {n}',m,b+e,D,XA) for m in('swing','height') for n,e in(('tan alone',[]),('tan x c',['c']),('tan x c, curve',['c','q']))]
    with Pool(4) as P: R=P.map(fit,J,chunksize=1)
    f=Z[6]; la,ev,z=h.launch_angle.values,h.launch_speed.values,h.plate_z.values; base=None; L=((-91,-40),(-40,-20),(-20,-10),(-10,0),(0,10),(10,25),(25,40),(40,60)); HB=(1,2,2.5,2.9,3.2,4.2)
    for n,mode,F,v in R:
        c=nll(v,Z,XZ,mode)/len(la); base=c if base is None else base; m,s=ms(v,Z,XZ,mode); A,B=norm.cdf((Z[8]-m)/s),norm.cdf((Z[9]-m)/s); t=m+s*norm.ppf(np.clip(A+np.random.default_rng(1).random(len(m))*(B-A),1e-9,1-1e-9)); gap=lambda w:abs(np.percentile(t[w],U.R.Q)-np.percentile(Z[0][w],U.R.Q)).mean()
        G=np.mean([gap(f&(la>=x)&(la<y)) for x,y in L]); K=np.mean([gap(f&(la>=x)&(la<y)&(z>=i)&(z<j)) for i,j in zip(HB,HB[1:]) for x,y in((-91,0),(0,20),(20,60))]); hf=f&(ev>=95)&(la>=20)&(la<40)
        print('%-22s'%n,len(F),'fitted | surprise a ball unseen, less rule8\'s %+.4f | gap by launch %.2f, by launch and height %.2f | hard flies 12+ told %.1f (%.1f), other %.1f (%.1f) |'%(c-base,G,K,100*(t[hf]>=12).mean(),100*(Z[0][hf]>=12).mean(),100*(t[hf]<=-9).mean(),100*(Z[0][hf]<=-9).mean()),' '.join('%s %.3g'%(q,v[q]) for q in F))
