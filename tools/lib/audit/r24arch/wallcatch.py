# Balls our fielders catch after they touched the wall (state.md 520d). Needs b.pkl and o0..3.f32 (deepfield.py).   python3 -I wallcatch.py DIR
import pandas as pd,numpy as np,sys
S=sys.argv[1]; b=pd.read_pickle(S+'/b.pkl'); c='i code who t x y lr lt ld wt wh fence hr caught lfx lfy cfx cfy rfx rfy'.split(); t=pd.DataFrame(np.concatenate([np.fromfile(S+'/o%d.f32'%k,'<f4').reshape(-1,20) for k in range(4)]),columns=c); t['i']=t.i.astype(int); t=t[t.code>0].join(b,on='i'); st=t[t.hr==0]
air=st[(st.wt>0)&((st['lt']<=0)|(st.wt<=st['lt']+1e-3))]; q=air[air.caught==1]; print('reach the wall in the air',len(air),'caught',len(q),'caught AFTER touching the wall',(q.t>q.wt+.005).sum(),'; seconds after',(q.t-q.wt)[q.t>q.wt+.005].describe().round(3).to_dict())
for a,z in ((-1,4),(4,8),(8,10.5),(10.5,14),(14,60)): u=air[air.wh.between(a,z)]; print(a,z,len(u),'hit %.3f'%u.code.between(8,10).mean(),'caught before %.3f after %.3f'%(((u.caught==1)&(u.t<=u.wt+.005)).mean(),((u.caught==1)&(u.t>u.wt+.005)).mean()),u.code.value_counts().to_dict())
print(air[air.wh.between(10.5,14)&(air.caught==1)][['launch_speed','launch_angle','t','lt','wt','wh','lr','fence']].head(12).round(2).to_string())
