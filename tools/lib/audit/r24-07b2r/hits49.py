# 7b2r (549): MLB's singles and doubles an outfielder had, with a runner on, for field49.js: /root/w9/h.f32, and which play each is (/root/w9/h.pkl).   python3 -I -W ignore hits49.py
import pandas as pd,numpy as np
R=pd.read_pickle('/root/w9/m.pkl'); R=R[(R.pos>=7)&R.events.isin(['single','double'])&~R.bunt&~R.err&~R.dgr&R.ev.notna()&R.la.notna()&R.p.notna()&(R.home_team!='COL')].copy()
W=R.pivot_table(index='ab',columns='frm',values='v',aggfunc='first',dropna=False).reindex(columns=[1,2,3]); H=R.drop_duplicates('ab').set_index('ab'); V=R.groupby('batter').size()
sp=pd.concat([pd.read_csv('/root/w%s/sprint-%d.csv'%('21' if y<2024 else '',y),encoding='utf-8-sig').assign(y=y) for y in range(2021,2027)]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).sprint_speed
H['vb']=sp.reindex(pd.MultiIndex.from_arrays([H.batter,H.y])).values
for k in (1,2,3): H['v%d'%k]=np.where(H['on_%s'%('1b','2b','3b')[k-1]].notna(),W[k].reindex(H.index).fillna(27.3),0)
H['h']=np.where(H.events=='single',1,2); H=H.reset_index(); H[['ab','y','h']].to_pickle('/root/w9/h.pkl')
H.assign(L=(H.stand=='L')*1.,s=0.,vb=H.vb.fillna(27.3))[['ev','la','p','L','outs','far','v1','v2','v3','vb','h','s']].values.astype('f4').tofile('/root/w9/h.f32'); print(len(H),H.groupby('y').size().to_dict())
