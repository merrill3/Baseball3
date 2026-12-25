# Does the lower launch of early swings come from the same place on the bat?  The miss (middle, spread; + bat under the ball) by inches along the bat and by depth.   SCR=.. python3 low.py
import os,numpy as np,pandas as pd; S=os.environ['SCR']; d=pd.read_pickle(S+'/m/cause.pkl'); f=np.radians(-d.attack_direction); d['al']=d.side*np.cos(f)+d.front*np.sin(f); d.to_pickle(S+'/m/cause.pkl'); E=[-9,30,34,38,42,46,50,54,58,99]; C=[-9,18,24,28,32,36,40,44,48,99]
def tab(q,a,A,b,B,v,g):
    t=q.groupby([pd.cut(q[a],A,labels=A[:-1]),pd.cut(q[b],B,labels=B[:-1])],observed=False)[v]; m=(t.mean() if g=='mean' else t.std() if g=='std' else t.median()).where(t.size()>80).unstack(); print(m.round(2).to_string())
for k in('fast','breaking','slow'):
    q=d[d.k==k]; print(k,'miss middle: rows depth (in), columns along'); tab(q,'front',C,'al',E,'miss','mean'); print(k,'spread'); tab(q,'front',C,'al',E,'miss','std')
print('depth x direction of the bat, breaking: middle'); tab(d[d.k=='breaking'],'front',C,'attack_direction',[-60,-25,-15,-8,0,8,15,60],'miss','mean')
q=d.dropna(subset=['miss','al','front','ins','plate_z','attack_angle','attack_direction','swing_path_tilt','bat_speed']); 
for k in('fast','breaking','slow'):
    g=q[q.k==k]; Z=lambda x:(x-x.mean())/x.std(); N=['al','front','ins','plate_z','attack_angle','attack_direction','swing_path_tilt','bat_speed','strikes']; X=np.column_stack([Z(g[n]) for n in N]+[Z(g[n])**2 for n in N]+[np.ones(len(g))]); b=np.linalg.lstsq(X,g.miss,rcond=None)[0]; r=g.miss-X@b; print(k,'miss on z-scores:',' '.join('%s %+.2f %+.2f²'%(n,b[i],b[i+len(N)]) for i,n in enumerate(N)),'| R2 %.3f'%(1-r.var()/g.miss.var())); 
    X2=np.column_stack([Z(g[n]) for n in N]+[np.ones(len(g))]); b2=np.linalg.lstsq(X2,abs(r),rcond=None)[0]; print('   |residual| :',' '.join('%s %+.3f'%(n,b2[i]) for i,n in enumerate(N)))
