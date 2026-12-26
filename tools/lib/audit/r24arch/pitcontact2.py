# Where pitchers' differences in grounders, exit speed and pop-ups come from: pitch types, height, side, movement, or their own (state.md 531a). Even against odd games.   python3 -I pitcontact2.py NAME=GLOB,GLOB ..
import pandas as pd,numpy as np,glob,sys
from multiprocessing import Pool
C=['game_pk','game_date','pitcher','description','launch_speed','launch_angle','stand','p_throws','pitch_type','plate_x','plate_z','release_speed','ivb','hb','vaa']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False); d=d[d.description.astype(str).str.startswith('hit_into')&pd.to_numeric(d.launch_speed,errors='coerce').notna()].copy(); d['s']=p.rsplit('/',1)[0] if '/ruled/' not in p else 'mlb'; return d
def sd(d,v): q=d.groupby(['u','g'])[v].mean().unstack().dropna(); c=np.cov(q[0],q[1])[0,1]; return np.sign(c)*abs(c)**.5
def go(a):
    n,x=a.split('=')
    with Pool(3) as P: d=pd.concat(P.map(one,[f for g in x.split(',') for f in sorted(glob.glob(g))]),ignore_index=True); d=d[pd.to_numeric(d.launch_angle,errors='coerce').notna()]
    d['t']=d.pitch_type.replace({'KC':'CU'}); d=d[d.t.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])].dropna(subset=['plate_x','plate_z','release_speed']).copy(); d[['plate_x','plate_z','ivb','hb','vaa','release_speed']]=d[['plate_x','plate_z','ivb','hb','vaa','release_speed']].astype(float); d['ev']=d.launch_speed.astype(float); la=d.launch_angle.astype(float); d['gb']=(la<10)*100.; d['pop']=(la>50)*100.; d['la']=la; d['hbs']=d.hb.abs()
    d['u']=d.pitcher.astype(str)+d.s+d.game_date.astype(str).str[:4]; d['g']=pd.factorize(d.game_pk)[0]%2; d['same']=d.stand==d.p_throws; c=d.groupby('u').size(); d=d[d.u.isin(c.index[c>=200])].copy()
    z=pd.get_dummies(d.t+d.same.astype(str)).astype(float); F1=z.values; px=np.where(d.p_throws=='R',1,-1)*d.plate_x
    F2=np.c_[F1,F1*(d.plate_z.values-2.4)[:,None],((d.plate_z-2.4)**2),F1*np.asarray(px,dtype=float)[:,None]]; F3=np.c_[F2]+0; m=[]
    mv=d.ivb.notna().mean()>.9; d=d[d.ivb.notna()&d.hb.notna()&d.vaa.notna()].copy() if mv and False else d
    for v in (('ivb','hbs','release_speed','vaa') if mv else ('release_speed',)): r=d[v]-d.groupby(['t'])[v].transform('mean'); m.append(F1*r.fillna(0).values[:,None])
    F3=np.c_[F2,*m]; o=[]
    for v in ('gb','pop','la','ev'):
        r=['all %.2f'%sd(d,v)]
        for k,F in (('types',F1),('+ place',F2),('+ shape and speed' if mv else '+ speed',F3)): b=np.linalg.lstsq(F.astype(float),d[v].values,rcond=None)[0]; d['_e']=F@b; d['_r']=d[v]-d._e; r.append('%s: carry %.2f, left %.2f'%(k,sd(d,'_e'),sd(d,'_r')))
        o.append('   %-4s '%v+' | '.join(r))
    T=d.groupby('u').t.value_counts(normalize=True).unstack().fillna(0)*100; print('%s (%d pitchers)\n'%(n,d.u.nunique())+'\n'.join(o)+'\n   share of balls in play by type, mean and sd between pitchers: '+', '.join('%s %.0f/%.0f'%(t,T[t].mean(),T[t].std()) for t in T),flush=True)
    H=d[d.t.isin(['FF','SI'])]; print('   within type, sd between pitchers of ivb, height at plate: '+' | '.join('%s ivb %.2f, vaa %.2f, height %.3f, gb %.2f, la %.2f'%(t,*(sd(q,v) for v in ('ivb','vaa','plate_z','gb','la'))) for t in ('FF','SI','SL','CH') for q in [d[d.t==t].groupby('u').filter(lambda x:len(x)>=60)]))
for a in sys.argv[1:]: go(a)
