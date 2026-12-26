# Every swing (no bunts), MLB's or ours, small columns: strikes, type group, place, the bat's direction (MLB), miss (foul tips count), foul, contact.   from swings import load
import pandas as pd,numpy as np,glob,os; from multiprocessing import Pool
C='game_pk game_date batter pitcher stand p_throws balls strikes pitch_type release_speed plate_x plate_z description events launch_speed launch_angle hc_x hc_y spray bat_speed attack_direction attack_angle miss_distance swing_path_tilt intercept_ball_minus_batter_pos_y_inches swing whiff bunt'.split(); T='FF SI FC SL ST CU CH FS'.split(); GR=np.array([0,0,0,1,1,1,2,2]); GN=['fast','break','change']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False); de=d.description.fillna(''); d=d[(pd.to_numeric(d.swing,errors='coerce')==1)&~de.str.contains('bunt')&(d.bunt!=1)].copy(); t=d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'}); d['t']=t.map({k:i for i,k in enumerate(T)}); d=d[d.t.notna()&d.plate_x.notna()&d.plate_z.notna()]
    if not len(d): return None
    f=lambda c:pd.to_numeric(d[c],errors='coerce').values.astype(float) if c in d else np.full(len(d),np.nan)
    st=np.where(d.stand=='R',1.,-1.); de=d.description.fillna(''); X=de.str.startswith('hit_into').values; sp=f('spray') if 'spray' in d and d.spray.notna().any() else np.degrees(np.arctan2(f('hc_x')-126.,205.-f('hc_y')))
    return pd.DataFrame(dict(y=int(str(d.game_date.iloc[0])[:4]),src=os.path.dirname(p),game=f('game_pk'),bat=f('batter'),t=d.t.values.astype(int),b=f('balls').astype(int),s=np.minimum(f('strikes'),2).astype(int),same=(d.stand==d.p_throws).values,v=f('release_speed'),in_=-f('plate_x')*st,z=f('plate_z'),miss=(f('whiff')==1)|(de=='foul_tip').values,X=X,ev=np.where(X,f('launch_speed'),np.nan),la=np.where(X,f('launch_angle'),np.nan),pull=np.where(X,-sp*st,np.nan),hr=(d.events=='home_run').values,bs=f('bat_speed'),ad=f('attack_direction'),aa=f('attack_angle'),md=f('miss_distance'),iy=f('intercept_ball_minus_batter_pos_y_inches')))
def load(x):
    with Pool(4) as P: d=pd.concat(P.map(one,[f for p in x.split(',') for f in sorted(glob.glob(p+'/pitches-*.gz'))]),ignore_index=True)
    d['g']=GR[d.t.values]; d['c']=cell(d); return d
XB=[-1.2,-.83,-.3,.3,.83,1.2]; ZB=[.6,1.2,1.6,2.2,2.9,3.5]
def cell(d): return (d.t.values*7+np.digitize(d.z.values,ZB))*7+np.digitize(d.in_.values,XB)     # 6 of 49 places a type (bystrikes.py's)
def weights(d,key,ref):
    "weights that give each group of `key` the reference swings' mix of type and place"
    n0=np.bincount(d.c.values[ref],minlength=400).astype(float); w=np.zeros(len(d))
    for k in np.unique(key): m=key==k; n=np.bincount(d.c.values[m],minlength=400); w[m]=(n0/np.maximum(n,1))[d.c.values[m]]*(n[d.c.values[m]]>=5)
    return w
