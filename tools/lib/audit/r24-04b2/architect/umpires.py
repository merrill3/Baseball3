import sys,glob,pandas as pd,numpy as np
for y in (2025,2026):
  d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','plate_x','plate_z','sz_top','sz_bot','description'],low_memory=False) for f in glob.glob(f'{sys.argv[1]}/pitches-{y}*')]).dropna()
  d=d[d.description.isin(['ball','called_strike','blocked_ball'])]; r=.12
  a=d.plate_x.abs()-.7083-r; b=np.maximum(d.sz_bot-r-d.plate_z,d.plate_z-d.sz_top-r); m=np.maximum(a,b); cs=d.description=='called_strike'
  wrong=(cs&(m>0))|(~cs&(m<0)); d['w']=wrong; d['cs']=cs; near=m.abs()<.3; d['near']=near
  g=d.groupby('game_pk').w.agg(['sum','count']); g=g[g['count']>100]
  print(y,len(g),'games; takes a game',round(g['count'].mean()),'wrong a game',round(g['sum'].mean(),1),'middle 80%',g['sum'].quantile([.1,.9]).tolist(),'accuracy %',round(100*(1-d.w.mean()),1))
  p=d[near].groupby('game_pk'); n=p.w.count(); w=p.w.mean(); c=p.cs.mean()
  for nm,x in(('wrong share on close pitches',w),('called-strike share on close pitches (wide or tight zone)',c)):
    x=x[n>25]; k=n[n>25]; mu=x.mean(); v=x.var()-(mu*(1-mu)/k).mean(); print('  ',nm,round(100*mu,1),'% ; spread by game',round(100*x.std(),1),'; beyond coin-flip luck',round(100*max(v,0)**.5,1))
