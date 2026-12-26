# MLB hard flies thrown through our field: at the wall or short of it. Needs b.pkl and o0..3.f32 of 4b25's toss25.js (state.md 520c).   python3 -I deepfield.py DIR
import pandas as pd,numpy as np,sys
S=sys.argv[1]; b=pd.read_pickle(S+'/b.pkl'); c='i code who t x y lr lt ld wt wh fence hr caught lfx lfy cfx cfy rfx rfy'.split(); t=pd.DataFrame(np.concatenate([np.fromfile(S+'/o%d.f32'%k,'<f4').reshape(-1,20) for k in range(4)]),columns=c); t['i']=t.i.astype(int); t=t[t.code>0].join(b,on='i'); st=t[t.hr==0].copy(); st['h']=st.code.between(8,10); L=[25,30,35,40,50.1]; A=pd.cut(st.launch_angle,L)
air=(st.wt>0)&((st['lt']<=0)|(st.wt<=st['lt']+1e-3)); st['room']=st.fence-st.lr
print('n',len(st),'hits %.4f'%st.h.mean(),'| reach the wall in the air: share %.3f, hit %.3f; share of all our hits %.3f; height q'%(air.mean(),st.h[air].mean(),air[st.h].mean()),st.wh[air].quantile([.1,.5,.9]).round(1).tolist())
q=st[air]; print('in the air at the wall, hit by height',q.groupby(pd.cut(q.wh,[-1,4,8,10.5,14,60]),observed=True).h.agg(['mean','size']).round(3).to_string())
s=st[~air]; print(s.assign(R=pd.cut(s.room,[-5,3,6,10,20,30,50,80,300]),A=A).pivot_table(index='R',columns='A',values='h',aggfunc=['mean','size'],observed=True).round(3).to_string())
c=st[st.caught==1]; r=c.fence-np.hypot(c.x,c.y); print('catch spot: feet from the fence 5 25 50 75 95',r.quantile([.05,.25,.5,.75,.95]).round(1).tolist(),'; caught share by feet of landing from fence',st.assign(R=pd.cut(st.room.where(~air,0),[-5,3,10,20,30,50,300])).groupby('R',observed=True).caught.mean().round(3).to_dict())
