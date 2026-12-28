# The architect's check of 560's two missed percentiles (560a): how steady are MLB's own percentiles of where a center fielder starts, read in
# Savant's 15 ft cells, from one season to the next and between halves of the teams? Home fielders, less the mean of park, batter's side, position, season.
import json,glob,numpy as np,pandas as pd
R=[]
for f in sorted(glob.glob('/root/w/oaa/*.json')):
    for r in json.load(open(f)):
        if r.get('intercept_fielder_role_pos') in (7,8,9) and str(r.get('is_home_fld')) in ('1','True','true','1.0') and r.get('intercept_fielder_starting_position_x') is not None:
            R.append((r['year'],r['fld_name_abbrev'],r['resp_bat_side'],r['intercept_fielder_role_pos'],float(r['intercept_fielder_starting_position_x']),float(r['intercept_fielder_starting_position_y'])))
d=pd.DataFrame(R,columns='y team side pos sx sy'.split()); d['r']=np.hypot(d.sx,d.sy); d['a']=np.degrees(np.arctan2(d.sx,d.sy))
K=['team','side','pos','y']; g=d.groupby(K); d=d[g.r.transform('size')>=30].copy(); g=d.groupby(K); d['dr']=d.r-g.r.transform('mean'); d['da']=(d.a-g.a.transform('mean'))*np.pi/180*d.r
P=[10,25,75,90]; q=lambda v:' '.join('%6.1f'%x for x in np.percentile(v,P))
from scipy.stats import kurtosis
for p,n in ((7,'left'),(8,'center'),(9,'right')):
    e=d[d.pos==p]; print('%-7s all      n %6d sd deep %.1f across %.1f | deep 10 25 75 90: %s | across: %s | excess kurtosis %.2f %.2f'%(n,len(e),e.dr.std(),e.da.std(),q(e.dr),q(e.da),kurtosis(e.dr),kurtosis(e.da)))
    for y in sorted(e.y.unique()): x=e[e.y==y]; print('          %s    n %6d sd deep %.1f across %.1f | deep %s | across %s'%(y,len(x),x.dr.std(),x.da.std(),q(x.dr),q(x.da)))
    t=sorted(e.team.unique()); rng=np.random.default_rng(7); L=[]
    for i in range(40):
        h=set(rng.choice(t,len(t)//2,replace=False)); a=e[e.team.isin(h)]; b=e[~e.team.isin(h)]; L.append(np.abs(np.percentile(a.dr,P)-np.percentile(b.dr,P)))
    L=np.array(L); print('          halves of the teams, 40 draws: deep percentiles apart, middle %s | 90th of the draws %s'%(' '.join('%.1f'%x for x in np.median(L,0)),' '.join('%.1f'%x for x in np.percentile(L,90,0))))
