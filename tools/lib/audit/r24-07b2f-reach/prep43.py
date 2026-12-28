# 7b2f (543): MLB's low balls (launch under 10, no bunts, not Denver) at their true places (low.py's q) for toss43.js: /root/w/q.f32 (ev la direction aa L bases feet), rows beside it in /root/w/q.pkl.   python3 -I -W ignore prep43.py
import pandas as pd,numpy as np
d=pd.read_pickle('/root/w/lowc.pkl'); d=d[(d.la<10)].copy(); d['ab']=d.game_pk*1000+d.at_bat_number; b=pd.read_pickle('/root/w/b.pkl')[['ab','b','home_team','attack_angle','h','err']].rename(columns=dict(h='tb',err='fe')); d=d.merge(b.drop_duplicates('ab'),on='ab'); d=d[(d.home_team!='COL')&(d.q.abs()<45.3)].reset_index(drop=True)
d['aa']=d.attack_angle.fillna(9.); d['far']=np.where(d.cx.notna(),np.hypot(d.cx,d.cy).clip(90,180),np.where(d.pos>=7,200.,60.)); d['out']=(d.hit==0)&(d.err==0)
r=np.random.default_rng(7); d['lj']=d.la+r.uniform(-.5,.5,len(d))   # Savant rounds launch to a degree here
d.to_pickle('/root/w/q.pkl'); d[['ev','lj','q','aa','R','b','far']].assign(R=lambda x:1.-x.R).values.astype('f4').tofile('/root/w/q.f32'); print(len(d),d.groupby('y').size().to_dict())
