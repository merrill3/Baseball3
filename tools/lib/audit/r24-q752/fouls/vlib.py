# independent checker's loader (fouls side). Counts and fitted numbers only.
import glob,os,sys,time
import numpy as np, pandas as pd
from multiprocessing import Pool
W='/root/w'
UC=['game_pk','game_year','at_bat_number','pitch_number','batter','des','description','stand','home_team','launch_speed','launch_angle','bat_speed','swing_length','attack_direction','attack_angle','swing_path_tilt','intercept_ball_minus_batter_pos_x_inches','intercept_ball_minus_batter_pos_y_inches','plate_x','plate_z','sz_top','sz_bot','release_speed','pitch_type','balls','strikes','events','hc_x','hc_y','bb_type','launch_speed_angle']
def _rd(a):
    f,k=a
    h=pd.read_csv(f,nrows=0,encoding='utf-8-sig').columns
    uc=[c for c in UC if c in h]
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=uc)
    for c in UC:
        if c not in d: d[c]=np.nan
    d['bunt']=d.des.fillna('').str.lower().str.contains('bunt')
    d=d.drop(columns='des'); d['src']=k
    return d
def mlb():
    L=[(f,k) for k in ('bip','foul','miss') for f in sorted(glob.glob(W+'/%s/%s-*.csv'%(k,k)))]
    with Pool(4) as P: d=pd.concat(P.map(_rd,L),ignore_index=True)
    n0=len(d); d=d.drop_duplicates(['game_pk','at_bat_number','pitch_number']); 
    d=d[d.home_team!='COL']
    d=d[~((d.src=='bip')&d.bunt)]
    d=d[~((d.src=='foul')&(d.description!='foul'))]
    R=(d.stand=='R').values; s=np.where(R,-1.,1.); pt=d.pitch_type.fillna('')
    m=pd.DataFrame(dict(y=d.game_year.values,game=d.game_pk.values,who=pd.factorize(d.batter)[0],R=R,mph=d.release_speed.values,ins=d.plate_x.values*s,z=d.plate_z.values,
        szt=d.sz_top.values,szb=d.sz_bot.values,bs=d.bat_speed.values,sl=d.swing_length.values,ad=-d.attack_direction.values,aa=d.attack_angle.values,tl=d.swing_path_tilt.values,
        dep=d.intercept_ball_minus_batter_pos_y_inches.values,ix=d.intercept_ball_minus_batter_pos_x_inches.values,la=d.launch_angle.values,ev=d.launch_speed.values,
        balls=d.balls.values,st=d.strikes.values,hcx=d.hc_x.values,hcy=d.hc_y.values,lsa=d.launch_speed_angle.values,
        res=np.where(d.src=='bip',2,np.where(d.src=='foul',1,0)),tip=(d.description=='foul_tip').values,blocked=(d.description=='swinging_strike_blocked').values))
    m['kind']=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1))
    m['bbt']=pd.Categorical(d.bb_type.values).codes
    m['top']=1.23*m.bs+.2116*m.mph; m['sq']=m.ev/m.top
    return m.reset_index(drop=True)
NM='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm'.split()
SW=NM+['balls','st','bytime','push','row']
def ours(touched_only=True):
    L=[]
    for s in (631,632,633,634):
        a=np.fromfile(W+'/s749/joined3-%d.sw.f32'%s,'f4').reshape(-1,46).astype(float)
        d=pd.DataFrame(a,columns=SW); d['y']=s
        if touched_only: d=d[d.route>0]
        L.append(d)
    d=pd.concat(L,ignore_index=True); d=d[d.high!=1].reset_index(drop=True)
    d['res']=np.where(d.route==0,0,np.where(d.route>=6,2,1)); t=d.type.round().astype(int); d['kind']=np.where(t<=2,0,np.where(t>=6,2,1))
    d['top']=1.23*d.bs+.2116*d.mph; d['sq']=d.ev/d.top; d['R']=d.R==1
    d['unit']=d.y*100000+d.who*2+d.R
    return d
PC=[10,25,50,75,90]
def pct(v,p=PC): 
    v=np.asarray(v,float); v=v[~np.isnan(v)]
    return np.percentile(v,p) if len(v) else np.full(len(p),np.nan)
def T(a,f='%5.1f'): return ' '.join(f%x for x in a)
def boot_m(q,fn,n=60,seed=1):
    # cluster bootstrap by batter for MLB: returns sd of fn(q) over draws
    r=np.random.default_rng(seed); ids=q.who.values; u,inv=np.unique(ids,return_inverse=True); order=np.argsort(inv,kind='stable'); cnt=np.bincount(inv); start=np.r_[0,np.cumsum(cnt)]
    out=[]
    for _ in range(n):
        pick=r.integers(0,len(u),len(u)); idx=np.concatenate([order[start[p]:start[p+1]] for p in pick]); out.append(fn(q.iloc[idx]))
    return np.nanstd(np.array(out,float),0)
def seas(q,fn):
    Y=np.array([fn(q[q.y==y]) for y in sorted(q.y.unique())],float); return np.nanstd(Y,0,ddof=1)/np.sqrt(len(Y))
