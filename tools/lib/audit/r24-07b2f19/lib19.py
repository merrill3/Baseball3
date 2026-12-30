# 7b2f19 (685): shared: our rows (rec19.js's OUT.q) and MLB's low balls. Counts only.
import glob,os,sys,numpy as np,pandas as pd
N='ev la L px code who past inf mx my mt ox oy ot side end tend s14 s30 s60 s90 t14 atc tc b1 b1t vin down rim von nb e1 s1 e2 s2 e3 s3 tend3 v h2f'.split(); SEEDS=(631,632,633,634); YRS=(2024,2025,2026)
KN=16.0 # placeholder, set in ours()
def ours(a='t3e'):
    q=pd.concat([pd.DataFrame(np.fromfile('/root/w/s15/%s-%d.f32.q'%(a,s),'f4').reshape(-1,40).astype(float),columns=N).assign(y=s) for s in SEEDS],ignore_index=True)
    q['hit']=q.code>=8; return q
def mlb():
    p='/root/w/mlb19.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]; C='launch_angle launch_speed hit_location des home_team game_year events hc_x hc_y stand plate_x game_pk at_bat_number bb_type'.split()
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=C); d=d[~d.des.fillna('').str.lower().str.contains('bunt')&(d.home_team!='COL')&(d.events!='home_run')&(d.launch_angle<10)&d.launch_speed.notna()].drop_duplicates(['game_pk','at_bat_number'])
        L.append(pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,L=(d.stand=='L')*1,px=d.plate_x,man=d.hit_location.fillna(0).astype(int),x=(d.hc_x-126)*2.375,yy=(205-d.hc_y)*2.375,y=d.game_year,hit=d.events.isin(['single','double','triple']))))
    m=pd.concat(L,ignore_index=True); m.to_pickle(p); return m
