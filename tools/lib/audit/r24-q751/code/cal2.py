import sys,glob
sys.argv=['x']
import numpy as np
from scipy.stats import chi2
sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v751/code/my')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import cal
files=cal.files
for name,fs in (('16 seeds',files),('8',files[:8]),('4',files[:4]),('2',files[:2]),('1',files[:1])):
    st=cal.load(fs); A,Bv,m=cal.run(st,20000); d=m['mean_exact']
    print('%s: df = cells - kept shares = %.1f: chi-square 95th %.1f, sound 95th %.1f, share of sound past it %.4f; past the 99th %.4f'%(name,d,chi2.ppf(.95,d),np.quantile(A,.95),(A>chi2.ppf(.95,d)).mean(),(A>chi2.ppf(.99,d)).mean()))
# per-seed: 16 seeds, each against its own simulated distribution: done in ana.py (14 of 16 A). Here: all 16 per-seed p by the df=mean rule
ins=0
for f in files:
    st=cal.load([f]); A,Bv,m=cal.run(st,4000); o=cal.obs(st)[0]
    ins+= o<=chi2.ppf(.95,m['mean_exact'])
print('seeds inside the chi-square 95th pct with df = cells - kept shares: %d of %d'%(ins,len(files)))
