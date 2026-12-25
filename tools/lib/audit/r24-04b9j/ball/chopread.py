import json,numpy as np,pandas as pd,glob
S=__import__('os').environ['SCR']
print('hits under -20 by speed, by launch; then -20 to -5')
for n in 'base up3 up2 on6 onrun0'.split():
    try: d=pd.DataFrame(json.load(open(f'{S}/chopo-{n}.json')),columns='k la ev land top T0 dist pos ready t1 tb hit'.split())
    except Exception as e: print(n,e); continue
    s=d[d.la<-20]; z=d[d.la>=-20]; f=lambda c,b:(100*s.groupby(pd.cut(s[c],b)).hit.mean()).round(1).tolist()
    print(n,len(s),round(100*s.hit.mean(),1),f('ev',eb),f('la',lb),'|',round(100*z.hit.mean(),1),' through',round(100*(s.k=='h').mean(),1))
q=pd.concat([pd.read_csv(f,sep='\t',usecols=['description','events','launch_speed','launch_angle','hc_x','hc_y','bunt'],low_memory=False) for f in sorted(glob.glob(S+'/cache/pitches-*.gz'))[-6:]])
for c in ('launch_speed','launch_angle','hc_x','hc_y','bunt'): q[c]=pd.to_numeric(q[c],errors='coerce').astype(float)
q=q[(q.description=='hit_into_play')&(q.bunt!=1)&(q.launch_angle<-20)&q.hc_x.notna()]
q['dist']=2.495*np.hypot(q.hc_x-125.42,198.27-q.hc_y); q['hit']=q.events.isin(['single','double','triple'])
for c,b in (('launch_speed',eb),('launch_angle',lb)): print(q.groupby(pd.cut(q[c],b)).agg(n=('hit','size'),hit=('hit','mean'),dist=('dist','median'),far=('dist',lambda v:(v>150).mean())).round(3).to_string())
