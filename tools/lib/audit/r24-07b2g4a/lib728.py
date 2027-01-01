# 7b2g4a (728): shared. MLB's balls in play (fetch.sh) and ours (play.sh) on the same names; fits with the larger of the count's and the years' (seasons') error. Counts only.   python3 -I -W ignore proof.py
import os,glob,sys,numpy as np,pandas as pd
from multiprocessing import Pool
W='/root/w'; SEEDS=(631,632,633,634); H=os.path.dirname(os.path.abspath(__file__))
C='game_pk game_year at_bat_number batter des stand home_team launch_speed launch_angle hc_x hc_y attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed bat_speed'.split()
def one(f): return pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=C)
def mlb():
    p=W+'/m728.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob(W+'/bip/bip-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
    d=d[~d.des.fillna('').str.lower().str.contains('bunt')]; s=np.where(d.stand=='R',-1.,1.)
    m=pd.DataFrame(dict(y=d.game_year,game=d.game_pk,who=d.batter,R=d.stand=='R',mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,aa=d.attack_angle,ad=-d.attack_direction,dep=d.intercept_ball_minus_batter_pos_y_inches,tl=d.swing_path_tilt,la=d.launch_angle,ev=d.launch_speed,p=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*s,high=d.home_team=='COL')).reset_index(drop=True)
    m.to_pickle(p); return m
N='game who R type mph ins z bs aa ad dep dep0 u la ev off tlz hz res p code high x1 x2'.split()
def ours(fouls=False,err=None):
    L=[]
    for s in SEEDS: d=pd.DataFrame(np.fromfile(W+'/s728/joined-%d.f32.bat'%s,'f4').reshape(-1,24).astype(float),columns=N); d['y']=s; L.append(d)
    d=pd.concat(L,ignore_index=True); d=d[(d.res>=(0 if fouls else 2))].reset_index(drop=True); d['R']=d.R==1; d['high']=d.high==1
    if err: r=np.random.default_rng(4); d['ad']+=r.normal(0,3.8*err,len(d)); d['aa']+=r.normal(0,3.6*err,len(d))
    return d
def ols(X,y): X=np.column_stack([np.ones(len(y))]+X); b,_,_,_=np.linalg.lstsq(X,y,rcond=None); e=y-X@b; return b[1:],np.sqrt(np.diag(e@e/(len(y)-X.shape[1])*np.linalg.inv(X.T@X)))[1:]
def inside(d,cols):
    d=d.copy(); g=d.groupby(['y','who','R'])
    for c in cols: d[c]=d[c]-g[c].transform('mean')
    return d
def fit(d,X,y='p'): # slopes, error, by year
    f=lambda q:ols([q[c].values for c in X],q[y].values); b,s=f(d); v=np.array([f(q)[0] for _,q in d.groupby('y')]); return b,np.maximum(s,v.std(0,ddof=1)/np.sqrt(len(v))),v
def show(t,d,X,y='p',names=None):
    b,s,v=fit(d,X,y); print('  %-30s n %6d '%(t,len(d))+' | '.join('%s %+.3f (%.3f)'%(n,q,e) for n,q,e in zip(names or X,b,s))); return b,s
def share(x,y): # mean of years of 100, error
    v=np.array([x[y==k].mean() for k in np.unique(y)])*100; p=x.mean(); return v.mean(),max(100*np.sqrt(p*(1-p)/len(x)),v.std(ddof=1)/np.sqrt(len(v)))
