# Do pitchers differ in the contact they allow? True sd between pitchers (even against odd games): exit speed, hard balls, grounders, pop-ups, launch, expected and real results; MLB and ours (state.md 531a).   python3 -I pitcontact.py NAME=GLOB,GLOB ..
import pandas as pd,numpy as np,glob,sys
from multiprocessing import Pool
C=['game_pk','game_date','pitcher','batter','events','type','description','launch_speed','launch_angle','stand','p_throws','home_team']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False); d=d[d.description.astype(str).str.startswith('hit_into')&pd.to_numeric(d.launch_speed,errors='coerce').notna()].copy(); d['s']=p.rsplit('/',1)[0] if '/ruled/' not in p else 'mlb'; return d
def go(a):
    n,x=a.split('=')
    with Pool(3) as P: d=pd.concat(P.map(one,[f for g in x.split(',') for f in sorted(glob.glob(g))]),ignore_index=True)
    d['ev']=d.launch_speed.astype(float); d['la']=d.launch_angle.astype(float); e=d.events.astype(str); d['hr']=e.eq('home_run')*100.; d['hit']=e.isin(['single','double','triple'])*100.; d['u']=d.pitcher.astype(str)+d.s+d.game_date.astype(str).str[:4]; d['b']=d.batter.astype(str)+d.s+d.game_date.astype(str).str[:4]; d['g']=pd.factorize(d.game_pk)[0]%2
    d['hard']=(d.ev>=95)*100.; d['soft']=(d.ev<75)*100.; d['gb']=(d.la<10)*100.; d['ld']=d.la.between(10,25)*100.; d['pop']=(d.la>50)*100.; d['babip']=np.where(d.hr>0,np.nan,d.hit)
    cell=[pd.cut(d.ev,[0,60,70,80,88,95,102,130]),pd.cut(d.la,[-91,-25,-10,0,5,10,15,20,25,30,35,40,50,91])]; d['x']=np.where(d.hr>0,np.nan,d.groupby(cell,observed=False).babip.transform('mean')); d['past']=d.babip-d.x
    c=d.groupby('u').size(); d=d[d.u.isin(c.index[c>=200])]; r=[]
    for v in ('ev','hard','soft','gb','ld','pop','la','hr','babip','x','past'):
        q=d.groupby(['u','g'])[v].mean().unstack().dropna(); cov=lambda q:np.cov(q[0],q[1])[0,1]; z=lambda q:np.sign(cov(q))*abs(cov(q))**.5; rng=np.random.default_rng(1); r.append('%s %.2f+-%.2f'%(v,z(q),np.std([z(q.iloc[rng.integers(0,len(q),len(q))]) for _ in range(50)])))
    print('%s (%d pitchers, 200 up; babip %.1f): '%(n,q.shape[0],d.babip.mean())+', '.join(r),flush=True)
for a in sys.argv[1:]: go(a)
