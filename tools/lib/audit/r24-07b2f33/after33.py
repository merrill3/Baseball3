# 7b2f33 (702), after rows were seen: would a refit gain (the second round's rule), and the choice of form, on every arm's balls; balls with no race by speed (ours are left out of the runner's thirds); the batter's row, arms pooled.   python3 -I -W ignore after33.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib33 import *; from multiprocessing import Pool
AR=('t8','t8n','t9'); proof(AR); m=F1(mlb27()); m6=mlb26(); O={a:F1(ours33(m6,a)) for a in AR}; O['pooled']=pd.concat([o.assign(y=o.y+10*j) for j,o in enumerate(O.values())],ignore_index=True)
rc=CUTS(m); M=nine(m,m.went.values*1.,masks(m,rc)); K={a:masks(o,rc) for a,o in O.items()}; FIT={'A':(.2357,.0936,.0318),'B':(.5023,-.1435,.0411)}
def job(t):
    a,f=t; o=O[a]; v=lambda x:mis(M,nine(o,go33(o,f,x),K[a])); s=differential_evolution(v,[(0,1) if f=='A' else (.001,1.5),(-1.,1.2),(-.1,.3)],seed=5,popsize=8,maxiter=25); r=nine(o,go33(o,f,FIT[f]),K[a])
    return '%-6s (%s) as fitted %.1f [%s]; refitted %.1f at %s'%(a,f,v(FIT[f]),' '.join('%.2f'%z[0] for z in r),s.fun,' '.join('%.3f'%z for z in s.x))
if __name__=='__main__':
    with Pool(4) as P: print('\n'.join(P.map(job,[('t8','A'),('t8n','A'),('t9','A'),('pooled','A'),('pooled','B')],chunksize=1)))
    f=lambda d:d[four(d)]; L,H=np.nanpercentile(m.r1[four(m)],[25,75])
    for a in ('t8','t9'): o=f(O[a]); print(a,'no race, of 100 (none goes to second), by speed:',' '.join('%.1f'%(100*(o.inf[(o.ev>=l)&(o.ev<h)]!=1).mean()) for l,h in EV))
    for n,d in (('MLB',m),)+tuple(O.items()):
        d=f(d); r=d.r1 if n=='MLB' else d.spd.where(d.inf==1); k=r.between(L,H); s=(d.h2f if n=='MLB' else d.tbat.where(d.inf==1)); c=np.nanpercentile(s[k],[33.3,66.7]); g=np.where(k&s.notna(),np.digitize(s,c),-1); R=[]
        for l,h in EV: x,y=[val(d.went.values[q]*1.,d.y.values[q]) for q in [((g==j)&(d.ev>=l)&(d.ev<h)).values for j in (0,2)]]; R.append('%+.1f (%.1f)'%(x[0]-y[0],np.hypot(x[1],y[1])))
        print('went, fast less slow batter, by speed:',n,' '.join(R))
