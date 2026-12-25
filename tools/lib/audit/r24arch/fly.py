# Writes MLB's hits (2024-26, Denver out) for fly.js: ev, launch, field direction, pull direction, feet to landing.   python3 -I fly.py OUT.tsv
import pandas as pd,numpy as np,glob,sys
W='stand events launch_speed launch_angle hc_x hc_y hit_distance_sc inplay bunt home_team game_pk'.split()
d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))])
for c in W:
    if c not in('stand','events','home_team'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d=d[(d.inplay==1)&(d.bunt!=1)&d.events.isin(['single','double','triple'])&(d.home_team!='COL')].dropna(subset=['hc_x','launch_angle','launch_speed','hit_distance_sc'])
s=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y)); p=s*np.where(d.stand=='R',-1,1); d=pd.DataFrame({'ev':d.launch_speed,'la':d.launch_angle,'sp':s.round(1),'pull':p.round(1),'ft':d.hit_distance_sc,'game':d.game_pk.astype(int),'home':d.home_team}); d=d[d.la.between(3,40)&(d.ev>=60)&(d.sp.abs()<45)]; d.sample(min(len(d),40000),random_state=1).to_csv(sys.argv[1],sep='\t',index=False)
