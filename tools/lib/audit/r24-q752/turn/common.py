import os,sys,numpy as np,pandas as pd
SC=os.path.dirname(os.path.abspath(__file__))
def mlb():
    p=SC+'/mlb.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    d=pd.read_pickle(SC+'/mlb_raw.pkl'); d=d[~((d.src==2)&d.bunt)]; d=d[d.home_team!='COL'].reset_index(drop=True)
    R=(d.stand=='R').values; s=np.where(R,-1.,1.); pt=d.pitch_type.fillna('')
    m=pd.DataFrame(dict(y=d.game_year.astype(int),game=d.game_pk,who=pd.factorize(d.batter)[0],R=R,mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,zt=d.sz_top,zb=d.sz_bot,bs=d.bat_speed,sl=d.swing_length,dep=d.intercept_ball_minus_batter_pos_y_inches,ix=d.intercept_ball_minus_batter_pos_x_inches,aa=d.attack_angle,ad=d.attack_direction,tilt=d.swing_path_tilt,la=d.launch_angle,ev=d.launch_speed,balls=d.balls,st=d.strikes,res=d.src.values,tip=(d.description=='foul_tip').values,blocked=(d.description=='swinging_strike_blocked').values))
    m['kind']=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1)); m['nopt']=(pt=='').values; m['unit']=m.who*2+m.R
    m.to_pickle(p); return m
def ours():
    p=SC+'/ours.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    d=pd.read_pickle(SC+'/ours_raw.pkl'); d=d[d.high!=1].reset_index(drop=True); t=d.type.round().astype(int)
    d['R']=d.R==1; d['res']=np.where(d.route==0,0,np.where(d.route>=6,2,1)); d['kind']=np.where(t<=2,0,np.where(t>=6,2,1)); d['who']=d.who.astype(int); d['unit']=pd.factorize(d.y*1e5+d.who*2+d.R)[0]
    d['meets']=d.dep; d.loc[d.res==0,'dep']=np.nan
    d=d[['y','game','who','unit','R','type','mph','ins','z','bs','dv','dvT','hz','dep','meets','out0','la','ev','balls','st','res','kind','route','bytime','push','tm','woff','reach','mean','wide']].copy(); d.to_pickle(p); return d
def prep(q,floor=50,base='all',minn=50,lim=10,col='bs'):
    q=q[q[[col,'ins','mph','z']].notna().all(axis=1)&(q[col]>=floor)]
    b=q if base=='all' else q[q.res>0] if base=='touched' else base(q)
    g=b.groupby('unit')[col]; q=q.assign(d=q[col]-q.unit.map(g.mean()),nu=q.unit.map(g.size()).fillna(0)); q=q[(q.nu>=minn)&(q.d.abs()<=lim)].reset_index(drop=True); q['k']=np.round(q.d).astype(int); return q
def cuts(q,SI,HT):
    q['v']=np.where(q.kind==0,np.digitize(q.mph,[93,96]),3+np.digitize(q.mph,[80,86])); q['sd']=np.digitize(q.ins,SI); q['ht']=np.digitize(q.z,HT); q['two']=q.st>=2; return q
def thirds(m): return np.nanpercentile(m.ins,[100/3,200/3]),np.nanpercentile(m.z,[100/3,200/3])
# errors: MLB cluster bootstrap by batter via per-batter sums; ours: season spread
def boot_shares(q,key,vals,ncat=3,B=200,seed=1,w=None):
    """share (of 100) of res==j within each value of key; returns dict val-> (share[ncat], se[ncat]); cluster bootstrap on who"""
    f,_=pd.factorize(q.who); nb=f.max()+1; kv=q[key].values; r=q.res.values; out={}
    rng=np.random.default_rng(seed); Wt=rng.multinomial(nb,np.ones(nb)/nb,size=B).astype(float)
    for v in vals:
        i=kv==v
        if i.sum()<30: out[v]=(np.full(ncat,np.nan),np.full(ncat,np.nan)); continue
        C=np.zeros((nb,ncat)); np.add.at(C,(f[i],r[i]),1.0 if w is None else w[i]); tot=C.sum(); sh=100*C.sum(0)/tot
        S=Wt@C; bs=100*S/S.sum(1,keepdims=True); out[v]=(sh,bs.std(0))
    return out
def season_shares(q,key,vals,ncat=3):
    out={}; kv=q[key].values; r=q.res.values; ys=sorted(q.y.unique())
    for v in vals:
        i=kv==v
        if i.sum()<30: out[v]=(np.full(ncat,np.nan),np.full(ncat,np.nan)); continue
        sh=100*np.bincount(r[i],minlength=ncat)/i.sum(); Y=np.array([100*np.bincount(r[i&(q.y.values==y)],minlength=ncat)/max((i&(q.y.values==y)).sum(),1) for y in ys]); out[v]=(sh,Y.std(0,ddof=1)/np.sqrt(len(ys)))
    return out
def fmt(a,f='%5.1f'): return ' '.join('   ..' if (x is None or np.isnan(x)) else f%x for x in a)
