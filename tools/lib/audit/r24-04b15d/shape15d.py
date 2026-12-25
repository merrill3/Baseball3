# Which shape of the direction rule tells both MLB's fair balls and the share the lines take, by launch less the bat's angle; where the ball leaves the bat (our bend off).   SCR=.. python3 shape15d.py OUT.json CHOICE
#   Terms tried beside unbend.py's nine: gq (a topped ball's turn grows with the square), hq (the same under the ball), kc (the share of speed lost turns balls hit under), sl/sh (spread growing apart over and under).
import os,sys,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import unbend as U; from scipy.stats import norm; from scipy.optimize import minimize; from multiprocessing import Pool
S=os.environ['SCR']; N=['A','gl','gh','B0','B1','s0','sl','sh','kk','inn','gq','hq','kc','kp']; V0=dict(A=14.8,gl=-.55,gh=-.72,B0=1.28,B1=.006,s0=6.3,sl=4.7,sh=4.7,kk=11,inn=7.7,gq=0,hq=0,kc=0,kp=2); ST=dict(A=2,gl=.1,gh=.1,B0=.1,B1=.004,s0=1,sl=1,sh=1,kk=2,inn=1,gq=3,hq=3,kc=.4,kp=.3)
def ms(v,u,a,k,inn): w=np.clip(u,-70,70); lo,hi=np.minimum(w,0),np.maximum(w,0); q=np.clip(1-k,0,.7); return v['A']+v['gl']*lo+v['gh']*hi+v['gq']*lo*lo/1000+v['hq']*hi*hi/1000+v['kc']*hi*q+np.clip(v['B0']+v['B1']*w,.5,2.6)*a+v['inn']*inn,(v['s0']+(v['sl']*lo*lo+v['sh']*hi*hi)/1000)*(1+v['kk']*q**v['kp'])
def nll(v,D):
    p,u,a,k,inn,ev,f,cl,lo,hi=D
    if v['s0']<2 or v['sl']<0 or v['sh']<0 or v['kk']<0 or not .8<v['kp']<5: return 1e12
    m,s=ms(v,u,a,k,inn); K=norm.cdf((hi-m)/s)-norm.cdf((lo-m)/s)+1e-12; g=f&~cl; o=~f&cl; return -(np.sum(norm.logpdf(p[f],m[f],s[f]))-np.sum(np.log(K[g]))+np.sum(np.log(1-K[o]+1e-9)))
def fit(z):
    n,F,D,tie=z; v=dict(V0); x=np.array([v[c] for c in F])
    def g(x):
        w={**v,**dict(zip(F,x))}
        if tie: w['sh']=w['sl']
        return nll(w,D)
    for r in range(4): x=minimize(g,x,method='Nelder-Mead',options=dict(maxiter=300,initial_simplex=np.vstack([x]+[x+np.eye(len(F))[i]*ST[c]*(1 if r==0 else .4) for i,c in enumerate(F)]))).x
    v.update(zip(F,map(float,x))); v['sh']=v['sl'] if tie else v['sh']; return n,F,v,g(x)
def keep(v,D): m,s=ms(v,*D[1:5]); return norm.cdf((D[9]-m)/s)-norm.cdf((D[8]-m)/s)
if __name__=='__main__':
    d=pd.read_pickle(S+'/m/dirk.pkl'); d=d[(d.k>.3)&np.isfinite(d.k)]; r=np.random.default_rng(3).permutation(len(d)); D=U.arr(d.iloc[r[:40000]]); h=d.iloc[r[300000:]]; Z=U.arr(h); b=['A','gl','gh','B0','B1','s0','sl','kk','inn']
    J=[('nine',b,D,True),('+gq',b+['gq'],D,True),('+gq hq',b+['gq','hq'],D,True),('+kc',b+['kc'],D,True),('+sh',b+['sh'],D,False),('+kp',b+['kp'],D,True),('+gq kc',b+['gq','kc'],D,True),('+gq sh kc',b+['gq','sh','kc'],D,False),('all',N,D,False)]
    with Pool(4) as P: R=P.map(fit,J,chunksize=1)
    E=[-90,-60,-45,-35,-25,-15,-5,5,15,25,35,45,60]; cl=Z[7]; f=Z[6]; I=[(Z[1]>=a)&(Z[1]<c)&cl for a,c in zip(E,E[1:])]; print('share in play of balls that can\'t have gone back, unseen half, by launch less bat',E); print('%-10s'%'MLB',' '.join('%.2f'%f[i].mean() for i in I))
    for n,F,v,c in R:
        k=keep(v,Z); m,s=ms(v,*Z[1:5]); g=np.random.default_rng(1); a=norm.cdf((Z[8]-m)/s); t=m+s*norm.ppf(np.clip(a+g.random(len(m))*k,1e-9,1-1e-9)); la=h.launch_angle.values; G=np.mean([abs(np.percentile(t[f&w],U.R.Q)-np.percentile(Z[0][f&w],U.R.Q)).mean() for x,y in((-91,-40),(-40,-20),(-20,-10),(-10,0),(0,10),(10,25),(25,40),(40,60)) for w in[(la>=x)&(la<y)]]); hf=f&(h.launch_speed.values>=95)&(la>=20)&(la<40)
        print('%-10s'%n,' '.join('%.2f'%k[i].mean() for i in I),'| misfit %+.0f | gap %.2f | hard flies past 15: %.1f (%.1f), other %.1f (%.1f)'%(c-R[0][3],G,100*(t[hf]>=12).mean(),100*(Z[0][hf]>=12).mean(),100*(t[hf]<=-9).mean(),100*(Z[0][hf]<=-9).mean()),' '.join('%s %.3g'%(q,v[q]) for q in F))
        if len(sys.argv)>2 and n==sys.argv[2]: json.dump(v,open(sys.argv[1],'w'))
