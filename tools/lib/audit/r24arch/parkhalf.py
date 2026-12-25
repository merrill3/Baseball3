# How far a fly of 20 to 40 degrees must reach to leave each MLB park, by direction: mean and spread of 29 parks (no Coors).   python3 -I parkhalf.py
import pandas as pd,numpy as np,glob
N=['launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc'];o=[]
for p in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*')):
    d=pd.read_csv(p,sep='\t',usecols=['inplay','home_team','events']+N,low_memory=False); d[N]=d[N].apply(pd.to_numeric,errors='coerce').astype(float); o.append(d[(pd.to_numeric(d.inplay,errors='coerce')==1)&d.launch_angle.between(20,40)&(d.hit_distance_sc>290)&(d.home_team!='COL')].dropna(subset=N))
d=pd.concat(o); d['a']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['hr']=d.events.eq('home_run')
for u,v in((-45,-38),(-38,-30),(-30,-20),(-20,-8),(-8,8),(8,20),(20,30),(30,38),(38,45)):
    r=[]
    for t,g in d[(d.a>=u)&(d.a<v)].groupby('home_team'):
        if g.hr.sum()<12: continue
        x,y=g.hit_distance_sc.values,g.hr.values; c=np.arange(300,440.); e=[(y&(x<k)).sum()+(~y&(x>=k)).sum() for k in c]; m=min(e); r.append(np.mean([k for k,q in zip(c,e) if q==m]))
    r=np.array(r); print('%4d..%3d MLB parks %d cut mean %.0f sd %.1f min %.0f max %.0f'%(u,v,len(r),r.mean(),r.std(),r.min(),r.max()))
