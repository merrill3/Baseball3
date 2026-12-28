# 7b2g1b: every pitch and every swing MLB threw and took, 2024 to 2026, as this step wants them, from fetchday.sh's /root/b3-audit/ruled: /root/w/sw.pkl (swings) and /root/w/mix.pkl (every pitcher-season's candidates for "his fastball").   python3 -I -W ignore prep.py
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
N='game_pk at_bat_number pitch_number batter pitcher balls strikes release_speed plate_x plate_z bat_speed attack_angle attack_direction swing_path_tilt swing_length miss_distance launch_speed launch_angle hc_x hc_y spray hit_distance_sc n_thruorder_pitcher release_extension intercept_ball_minus_batter_pos_y_inches intercept_ball_minus_batter_pos_x_inches pfx_x pfx_z'.split(); C='pitch_type description stand p_throws home_team events'.split()
K=dict(FF=0,FA=0,SI=1,FC=2,SL=3,ST=3,SV=3,CU=4,KC=4,CS=4,CH=5,FS=5,FO=5,SC=5)
def one(f):
    d=pd.read_csv(f,sep='\t',usecols=lambda c:c in N+C,low_memory=False)
    if not len(d): return None
    for c in N: d[c]=pd.to_numeric(d[c],errors='coerce').astype('f4' if c not in ('batter','pitcher','game_pk') else 'i4') if c in d else np.nan
    d['yr']=int(f.split('pitches-')[1][:4]); return d
def main():
    with Pool(4) as P: d=pd.concat([x for x in P.map(one,sorted(glob.glob((sys.argv[1] if len(sys.argv)>1 else '/root/b3-audit/ruled')+'/pitches-202[456]-*')),chunksize=1) if x is not None],ignore_index=True)
    d=d.sort_values(['game_pk','at_bat_number','pitch_number']).reset_index(drop=True); d['k']=d.pitch_type.map(K); d=d.rename(columns=dict(intercept_ball_minus_batter_pos_y_inches='front',intercept_ball_minus_batter_pos_x_inches='off',release_speed='v')); print(len(d),'pitches',d.yr.value_counts().to_dict())
    g=d[d.k.notna()&d.v.notna()]; ks=['pitcher','yr']; r=pd.DataFrame(index=g.groupby(ks).size().index); r['n']=g.groupby(ks).size()
    f=g[g.k<2]; r['fb']=f.groupby(ks).v.mean(); r['nfb']=f.groupby(ks).size(); r['share']=r.nfb.fillna(0)/r.n; r['avg']=g.groupby(ks).v.mean(); r['p95']=g.groupby(ks).v.quantile(.95)
    t=g.groupby(ks+['pitch_type']).v.agg(['mean','size']).reset_index(); t=t[t['size']>=50]; r['top']=t.groupby(ks)['mean'].max()                      # his fastest kind's average
    h=t[t.pitch_type.isin(['FF','SI'])].pivot(index=ks,columns='pitch_type',values='mean'); r['ff'],r['si']=h.get('FF'),h.get('SI')
    r['most']=t.sort_values('size').groupby(ks)['mean'].last()                                                                                    # the kind he throws most
    d=d.join(r,on=ks)
    d['two']=(d.strikes==2)*1; d['cn']=np.select([d.strikes==2,d.balls>d.strikes,d.balls==d.strikes],[3,0,1],2); a=d[d.k.notna()&d.v.notna()].groupby(ks+['cn']).v.agg(['mean','size']); a=a[a['size']>=30]['mean'].rename('avgc'); d=d.join(a,on=ks+['cn'])   # by count
    a=d[d.k.notna()&d.v.notna()].groupby(ks+['stand']).v.agg(['mean','size']); a=a[a['size']>=50]['mean'].rename('avgs'); d=d.join(a,on=ks+['stand'])                                                                       # by the batter's side
    b=d.groupby(['game_pk','at_bat_number']); d['p1'],d['p2']=b.v.shift(1),b.v.shift(2); d['npa']=b.cumcount(); d['gday']=d[d.k<2].groupby(['game_pk','pitcher']).v.transform('mean'); d['gday']=d.groupby(['game_pk','pitcher']).gday.transform('max')   # his fastball that day
    e=d.description.astype(str); d['r']=np.select([e.isin(['swinging_strike','swinging_strike_blocked']),e=='foul_tip',e=='foul',e.str.startswith('hit_into_play')],[0,1,2,3],-1)       # 0 missed, 1 tipped into the glove, 2 foul, 3 in play (bunts out)
    d.loc[d.events.astype(str).str.contains('bunt'),'r']=-1
    s=d[(d.r>=0)&d.k.notna()&d.fb.notna()&(d.nfb>=50)].copy(); L=np.where(s.stand=='R',-1.,1.); s['ins']=s.plate_x*L; s['z']=s.plate_z; s['ad']=-s.attack_direction; s['aa']=s.attack_angle; s['R']=s.stand=='R'; s['same']=s.stand==s.p_throws; s['gap']=s.fb-s.v; s['p']=np.degrees(np.arctan2(s.hc_x-126,205-s.hc_y))*L
    s.drop(columns=['plate_x','plate_z','attack_direction','attack_angle','stand','description']).to_pickle('/root/w/sw.pkl'); r.to_pickle('/root/w/mix.pkl'); print(len(s),'swings; with a reading of the place',s.front.notna().mean().round(3))
    print(s.groupby(['yr','r']).agg(n=('v','size'),read=('front',lambda x:x.notna().mean()),bat60=('bat_speed',lambda x:(x>=60).mean()),bat50=('bat_speed',lambda x:(x>=50).mean()),la=('launch_angle',lambda x:x.notna().mean()),hc=('hc_x',lambda x:x.notna().mean()),dist=('hit_distance_sc',lambda x:x.notna().mean()),missd=('miss_distance',lambda x:x.notna().mean())).round(3).to_string())
if __name__=='__main__': main()
