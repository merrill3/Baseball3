import pandas as pd,glob,numpy as np
c=['game_date','pitcher','stand','p_throws','pitch_type','release_speed','arm_angle','ivb','hb','plate_x','zone','swing','whiff','delta_run_exp','balls','strikes']
d=pd.concat([pd.read_csv(f,sep='\t',usecols=c) for f in sorted(glob.glob('/root/b3-audit/cache/pitches-20*.tsv.gz'))])
d['y']=d.game_date.str[:4]; d=d[d.pitch_type.notna()]
d['same']=d.stand==d.p_throws
n=d.groupby('y').size()
print((d[d.pitch_type.isin(['SL','ST','SV','CU','KC'])].groupby(['pitch_type','y']).size().unstack()/n*100).round(2))
g=d[d.pitch_type.isin(['SL','ST','SV','CU','KC'])].groupby('pitch_type')
o=g.agg(v=('release_speed','mean'),ivb=('ivb','mean'),hb=('hb','mean'),arm=('arm_angle','mean'),same=('same','mean'),sw=('swing','mean'),rv=('delta_run_exp','mean'))
o['whiff']=g.whiff.sum()/g.swing.sum()*100; o['rv']*=100
z=d[d.zone.notna()]
out=d[~d.zone.astype(str).str.replace('.0','',regex=False).isin([str(i) for i in range(1,10)])]
print(d.zone.unique()[:12]); print(o.round(2))
u=d.groupby(['pitcher','y','pitch_type']).size().unstack(fill_value=0); t=u.sum(axis=1); u=u[t>=500]; 
h=u.gt(0) & (u.div(u.sum(axis=1),axis=0)>=.03)
print(len(u), h[['SL','ST','SV','CU','KC']].mean().round(3).to_dict(),'both',(h.SL&h.ST).mean().round(3),'neither',(~h.SL&~h.ST).mean().round(3))
sh=u.div(u.sum(axis=1),axis=0)*100
for k in ['SL','ST','SV']: print(k,'usage when thrown',sh[k][h[k]].mean().round(1))
q=d.groupby(['pitcher','y','pitch_type']).agg(n=('ivb','size'),ivb=('ivb','mean'),hb=('hb','mean'),v=('release_speed','mean'),arm=('arm_angle','mean')).reset_index();q=q[q.n>=50]
q['hb']=q.hb.abs()
print(q[q.pitch_type.isin(['SL','ST','SV'])].groupby('pitch_type')[['ivb','hb','v','arm']].agg(['count','mean','std']).round(2).to_string())
print('pitchers with ST>=50 in 2+ yrs etc', q[q.pitch_type=='ST'].groupby('pitcher').size().value_counts().to_dict())
