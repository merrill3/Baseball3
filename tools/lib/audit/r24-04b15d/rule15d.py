# The direction rule as one formula, fitted on half of MLB's balls (2024 to 2026), fair and foul together, and told on the other half.   SCR=.. python3 rule15d.py [OUT.json] [free letters]    after back15d.py (dirk.pkl)
#   pull = A + gl x min(u,0) + gh x max(u,0) + (B0 + B1 x u) x bat direction, spread (s0 + s2 u^2 / 1000)(1 + kk (1-k)^2). u: launch less the bat's angle, held to cap; k: exit speed over the collision's. Fouls count where a glancing-back ball can't be (u under -10, or faster than the pitch).
import os,sys,json,numpy as np,pandas as pd; from scipy.optimize import minimize; from scipy.stats import norm; from multiprocessing import Pool
S=os.environ['SCR']; Q=[10,25,50,75,90]; N=['A','gl','gh','B0','B1','s0','s2','kk','cap','Bm','inn','ev']; P0=[16,-.45,-.95,1.72,.0145,8.8,4,10,60,2.6,0,0]
def ms(v,u,a,k,inn=0,ev=0): w=np.clip(u,-v[8],v[8]); return v[0]+v[1]*np.minimum(w,0)+v[2]*np.maximum(w,0)+np.clip(v[3]+v[4]*w,.5,v[9])*a+v[10]*inn+v[11]*ev,(v[5]+v[6]*w*w/1000)*(1+v[7]*np.clip(1-k,0,.7)**2)
def nll(v,D):
    p,u,a,k,inn,ev,f,cl=D
    if v[5]<2 or v[6]<0 or v[7]<0 or v[8]<20: return 1e12
    m,s=ms(v,u,a,k,inn,ev); K=norm.cdf((45-m)/s)-norm.cdf((-45-m)/s)+1e-12; g=f&~cl; h=f&cl; o=~f&cl; return -(np.sum(norm.logpdf(p[f],m[f],s[f]))-np.sum(np.log(K[g]))+1.0*np.sum(np.log(1-K[o]+1e-9)))
def arr(x): q=x.launch_speed/(.915*x.release_speed); f=x.fair.values; return (np.nan_to_num(x.pull.values.astype(float)),x.u.values.astype(float),x.a.values.astype(float),x.k.values.astype(float),x.inn.values.astype(float),((x.launch_speed-88)/10).values.astype(float),f,((x.u<-10)|(q>1.02)).values)
def fit(free,D,v0):
    I=[N.index(c) for c in free]; v=np.array(v0,float); st=np.array([2,.1,.1,.1,.004,1,1,2,8,.2,1,1])[I]
    def g(x): w=v.copy(); w[I]=x; return nll(w,D)
    x=v[I]
    for r in range(3): x=minimize(g,x,method='Nelder-Mead',options=dict(maxiter=350,initial_simplex=np.vstack([x]+[x+np.eye(len(I))[i]*st[i]*(1 if r==0 else .4) for i in range(len(I))]))).x
    v[I]=x; return v,g(x)
def tell(v,x,g): m,s=ms(v,x.u.values,x.a.values,x.k.values,x.inn.values,((x.launch_speed-88)/10).values); lo,hi=norm.cdf((-45-m)/s),norm.cdf((45-m)/s); return m+s*norm.ppf(np.clip(lo+g.random(len(m))*(hi-lo),1e-9,1-1e-9))
def check(v,x,say=True):
    x=x[x.fair]; t=tell(v,x,np.random.default_rng(1)); r=[]; z=lambda q:'/'.join('%.0f'%w for w in q); la,ev=x.launch_angle.values,x.launch_speed.values; tp=x.t.values; st=x.stand.values
    for n,L in(('launch',[(la>=a)&(la<b) for a,b in((-91,-40),(-40,-20),(-20,-10),(-10,0),(0,10),(10,25),(25,40),(40,60))]),('exit',[(ev>=a)&(ev<b) for a,b in((0,60),(60,85),(85,95),(95,130))]),('grounders by exit',[(la<10)&(ev>=a)&(ev<b) for a,b in((0,60),(60,75),(75,85),(85,95),(95,130))]),('type',[tp==k for k in 'FF SI FC SL ST CU CH FS'.split()]),('side R L',[st=='R',st=='L']),('place, in to out',[(x.inn.values>=a)&(x.inn.values<b) for a,b in((.6,2),(.2,.6),(-.2,.2),(-.6,-.2),(-2,-.6))])):
        G=[abs(np.percentile(t[m],Q)-np.percentile(x.pull.values[m],Q)) for m in L]; r.append(np.mean(G))
        if say: print('  %-18s gap %.2f |'%(n,np.mean(G)),' | '.join('%s %s'%(z(np.percentile(x.pull.values[m],Q)),z(np.percentile(t[m],Q))) for m in L))
    h=(ev>=95)&(la>=20)&(la<40)
    if say: print('  95+ at 20 to 40 pulled 15+: seen %.1f told %.1f; other 15+ %.1f %.1f'%(100*(x.pull.values[h]>=15).mean(),100*(t[h]>=15).mean(),100*(x.pull.values[h]<=-15).mean(),100*(t[h]<=-15).mean()))
    return r
def run(a):
    n,free,D=a; v=np.array(P0,float); [v.__setitem__(N.index(c),dict(zip(N,P0))[c]) for c in N]
    if n=='one B': v[4]=0
    if n=='no loss': v[7]=0
    return n,*fit(free,D,v)
if __name__=='__main__':
    d=pd.read_pickle(S+'/m/dirk.pkl'); d=d[(d.k>.3)&np.isfinite(d.k)]; r=np.random.default_rng(3).permutation(len(d)); A,H=d.iloc[r[:45000]],d.iloc[r[300000:420000]]; D=arr(A); base=['A','gl','gh','B0','B1','s0','s2','kk']
    J=[('eight',base,D),('one B',[c for c in base if c!='B1'],D),('no loss',[c for c in base if c!='kk'],D),('+ caps',base+['cap','Bm'],D),('+ place',base+['inn'],D),('+ exit',base+['ev'],D)]
    with Pool(4) as P: R=P.map(run,J,chunksize=1)
    for n,v,c in R: print('%-8s misfit %.0f'%(n,c-R[0][2]),' '.join('%s %.4g'%z for z in zip(N,v)),'| gaps',' '.join('%.2f'%g for g in check(v,H,False)))
    v=R[0][1]; print('eight, on balls it never saw: seen, told, 10/25/50/75/90, + to the pull side'); check(v,H); json.dump(dict(zip(N,map(float,v))),open(sys.argv[1] if len(sys.argv)>1 else S+'/rule.json','w'))
