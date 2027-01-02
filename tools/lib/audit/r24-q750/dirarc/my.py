# independent readers (checker). Counts and fitted numbers only.
import sys,os,glob,json,numpy as np,pandas as pd
from multiprocessing import Pool
W='/root/w'
NM='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm'.split()
UC='game_pk game_year at_bat_number pitch_number batter des description stand home_team launch_speed launch_angle hc_x hc_y attack_angle attack_direction swing_path_tilt swing_length intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed bat_speed balls strikes pitch_type events bb_type'.split()
def _rd(f):
    h=pd.read_csv(f,nrows=0,encoding='utf-8-sig').columns
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=[c for c in UC if c in h])
    x=d.des.fillna('').str.lower(); d['bunt']=x.str.contains('bunt'); d['fterr']=x.str.contains('foul territory')|x.str.contains(' foul ')
    return d.drop(columns=[c for c in ('des',) if c in d])
def mlb_raw():
    L=[]
    with Pool(4) as P:
        for k,key in (('bip',['game_pk','at_bat_number']),('foul',['game_pk','at_bat_number','pitch_number'])):
            fs=sorted(glob.glob(W+'/%s/%s-*.csv'%(k,k))); d=pd.concat(P.map(_rd,fs),ignore_index=True); n0=len(d); d=d.drop_duplicates(key); d['fair']=(k=='bip'); d['dup']=n0-len(d); L.append(d)
    return L
def mlb():
    b,f=mlb_raw(); info=dict(bip_rows=len(b),bip_dups=int(b.dup.iloc[0]),bip_bunt=int(b.bunt.sum()),foul_rows=len(f),foul_dups=int(f.dup.iloc[0]),foul_desc=f.description.value_counts().to_dict(),bip_desc=b.description.value_counts().to_dict())
    b=b[~b.bunt]; f=f[f.description=='foul']; d=pd.concat([b,f],ignore_index=True); info['col']=int((d.home_team=='COL').sum()); d=d[d.home_team!='COL'].reset_index(drop=True)
    R=(d.stand=='R').values; s=np.where(R,-1.,1.); pt=d.pitch_type.fillna('')
    m=pd.DataFrame(dict(y=d.game_year,game=d.game_pk,R=R,mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,aa=d.attack_angle,ad=-d.attack_direction,tilt=d.swing_path_tilt,sl=d.swing_length,dep=d.intercept_ball_minus_batter_pos_y_inches,dx=d.intercept_ball_minus_batter_pos_x_inches,la=d.launch_angle,ev=d.launch_speed,
        p=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))*s,p2=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*s,hcd=np.hypot(d.hc_x-125.42,198.27-d.hc_y)*2.5,fair=d.fair.values,fterr=d.fterr.values,st=d.strikes,bl=d.balls,pt=pt,ev_=d.events.fillna('') if 'events' in d else '',bb=d.bb_type.fillna('') if 'bb_type' in d else ''))
    m['kind']=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1)); m['who']=pd.factorize(d.batter)[0]; m['unit']=m.who*2+R
    return m,info
def ours():
    L=[]
    for s in (631,632,633,634):
        a=np.fromfile(W+'/s749/joined3-%d.f32'%s,'f4').reshape(-1,41).astype(float); d=pd.DataFrame(a,columns=NM); d['y']=s; L.append(d)
    o=pd.concat(L,ignore_index=True); o['R']=o.R==1; o['high']=o.high==1; o['who']=o.who.astype(int); o['route']=o.route.round().astype(int)
    t=o.type.round().astype(int); o['kind']=np.where(t.isin([0,1,2]),0,np.where(t.isin([6,7]),2,1)); o['unit']=pd.factorize(o.y*1e5+o.who*2+o.R)[0]
    return o
def cl_mean(x,c): # mean, cluster-robust error
    x=np.asarray(x,float); c=pd.factorize(np.asarray(c))[0]; n=len(x)
    if n<2: return np.nan,np.nan,n
    r=np.bincount(c,x-x.mean()); return x.mean(),np.sqrt((r**2).sum())/n,n
def ys_mean(x,y): # mean, error from seasons' spread
    x=np.asarray(x,float); g=pd.Series(x).groupby(np.asarray(y)).mean(); return x.mean(),(g.std(ddof=1)/np.sqrt(len(g)) if len(g)>1 else np.nan),len(x)
T=lambda v,f='%.1f':' '.join(f%x for x in v)
