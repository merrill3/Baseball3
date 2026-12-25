# MLB grounders the scorer calls "deflected by" an infielder, by exit speed, from the written play descriptions (state.md 508).   SCR=.. python3 deflect.py
import sys,glob,os,re,numpy as np,pandas as pd; S=os.environ['SCR']
W=['game_pk','at_bat_number','events','des','hit_location','launch_speed','launch_angle','hc_x','hc_y']
d=pd.concat([pd.read_csv(f,usecols=W,encoding='utf-8-sig') for f in sorted(glob.glob(S+'/des/bip-*.csv')) if os.path.getsize(f)>2000],ignore_index=True).drop_duplicates(['game_pk','at_bat_number']); d['des']=d.des.fillna(''); d=d[d.launch_speed.notna()&(d.launch_angle<10)&~d.des.str.contains('bunt')]
for w in('deflect','dive','diving','knock','off the'): print(w,d.des.str.contains(w).sum())
x=d[d.des.str.contains('deflect')]; print(x.des.sample(8,random_state=1).tolist()); d['df']=d.des.str.contains('deflect'); d['hit']=d.events.isin(['single','double','triple']); d['of']=d.hit_location>=7
d['e']=pd.cut(d.launch_speed,[20,60,75,85,95,100,105,125],right=False)
print(d.groupby('e',observed=False).apply(lambda q:pd.Series(dict(n=len(q),deflected=1000*q.df.mean(),defl_hit_infield=1000*(q.df&q.hit&~q.of).mean(),defl_hit_outfield=1000*(q.df&q.hit&q.of).mean(),defl_out=1000*(q.df&~q.hit).mean(),ih=1000*(q.hit&~q.of).mean()))).round(1).to_string())
by=x.des.str.extract(r'deflected by (\w+(?: \w+)?)')[0]; print(by.value_counts().head(12).to_dict())
