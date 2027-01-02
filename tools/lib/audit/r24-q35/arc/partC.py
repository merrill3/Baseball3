# POST (added after Part B's rows were seen): a bound on bat-speed noise from the left edge of raw speed lost. (Our model's own balls, s737, are not on this machine: not run.)
import pandas as pd, numpy as np
d=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v35/arc/slim.pkl'); d=d[(d.la>=10)&(d.la<=25)]; q=d.lost_raw.values; k=1.23/(1.23*d.bs.values+.2116*d.mph.values)
tg=np.percentile(q,[10,25,50,75]); N=len(q); z=np.random.default_rng(7).standard_normal(N); u=np.random.default_rng(8)
print('MLB la10-25 n=%d raw lost: share under 0 %.2f; p0.1 %.3f p1 %.3f p10 %.3f p25 %.3f p50 %.3f p75 %.3f'%(N,100*(q<0).mean(),*np.percentile(q,[.1,1,10,25,50,75])))
G={}
for s in (0.5,1,1.5,2,2.5):
    best=None
    for a in np.arange(0.8,4.01,.2):
        g0=np.random.default_rng(3).gamma(a,1.,N)
        for th in np.arange(.02,.16,.005):
            t=g0*th; x=t+z*s*k*(1-t); c=((np.percentile(x,[10,25,50,75])-tg)**2).sum()
            if best is None or c<best[0]: best=(c,a,th,x)
    x=best[3]; print('  noise %.1f mph, true lost gamma(%.1f, %.3f) fitted to p10-p75 (miss %.4f): share under 0 %.2f; p0.1 %.3f p1 %.3f p10 %.3f'%(s,best[1],best[2],np.sqrt(best[0]),100*(x<0).mean(),*np.percentile(x,[.1,1,10])))
