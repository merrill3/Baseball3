# Why one place and a normal scatter can miss MLB's zone share: MLB's own pitches redrawn step by step.   python3 zonewhy.py MLB.pkl
from lib10b import *
M=armfill(fast(pd.read_pickle(sys.argv[1]))); rng=np.random.default_rng(3); R=resid(M); R['cg']=np.select([R.c%10==2,R.c.isin([20,30,31])],['two','hit'],'else'); u,v=uv(R); R=R.assign(u=u,v=v)
print('spread along / across by count group: else | behind (2-0, 3-0, 3-1) | two strikes 0-2, 1-2, 2-2 | 3-2'); 
for t in T: q=R[R.t==t]; f=lambda k:'%.2f/%.2f'%(np.sqrt((q.u[k]**2).mean()),np.sqrt((q.v[k]**2).mean())); print('  ',t,f(q.cg=='else'),f(q.cg=='hit'),*[f(q.c==c) for c in (2,12,22,32)],end=';')
print(); th=np.radians(R.arm_angle.values+15); co,si=np.cos(th),np.sin(th)
def draw(gc):
    g=R.groupby(gc); L,A=np.sqrt((R.u**2).groupby([R[c] for c in gc]).transform('mean')).values,np.sqrt((R.v**2).groupby([R[c] for c in gc]).transform('mean')).values; p,q=rng.normal(size=len(R))*L,rng.normal(size=len(R))*A; return p*co-q*si,p*si+q*co
k=np.sqrt(1-1/R.m.values)*1.0; row=lambda D:' '.join('%.1f'%(100*inz(D)[D.c==c].mean()) for c in CS)+'  %.1f'%(100*inz(D).mean())
print('zone share by count: MLB (cells of 8+)     ',row(R))
g=R.groupby(['t','same','c']); la,lz=g.a.transform('mean').values,g.z.transform('mean').values
for n,(ga,gz),gc in (('his own cell mean, normal by type',(R.ga.values,R.gz.values),['t']),('same, spread by type and count',(R.ga.values,R.gz.values),['t','c']),('same, spread by pitcher and type',(R.ga.values,R.gz.values),['y','pitcher','t']),('league place for all, normal by type',(la,lz),['t'])):
    x,z=draw(gc); f=k if 'league' not in n else 1; print('%-42s'%n,row(R.assign(a=ga+x*f,z=gz+z*f)))
# the league's own cells around their place: how flat (kurtosis) and two-humped side and height are, two strikes
for t in T:
    q=R[(R.t==t)&(R.c%10==2)&(R.c<30)]; print(t,'two strikes, share of pitches by height off the place, MLB less a normal of the same spread, points:',end=' ')
    for s in (True,False): w=(q.z-q.gz)[q.same==s]; h=w/w.std(); e=np.array([-9,-1.5,-.75,0,.75,1.5,9]); from math import erf; cdf=lambda x:.5*(1+erf(x/2**.5)); print(' '.join('%+.1f'%(100*(h.between(a,b).mean()-(cdf(b)-cdf(a)))) for a,b in zip(e,e[1:])),'|',end=' ')
    print()
