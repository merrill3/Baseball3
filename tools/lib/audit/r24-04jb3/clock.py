import os,numpy as np,pandas as pd; S=os.environ['SCR']; m=pd.read_pickle(S+'/m/match.pkl').reset_index(drop=True); o=np.fromfile(S+'/match.out','<f4').reshape(-1,6); m['r'],m['h']=o[:,0],o[:,1]
m['fl']=53./(m.release_speed*1.4667*.955); m['x0']=m.lr-m.r if 'lr' in m else np.hypot(m.lx,m.ly)-m.r
E=[14,18,22,26,30,35,40,45,50,61]
for nm,k in (('all',m.release_speed>0),('90+ mph',m.release_speed>=90),('under 90',m.release_speed<90),('outs',m.out==1)):
    q=m[k&m.launch_angle.between(14,60)&(m.x0.abs()<40)].dropna(subset=['fl']); L=pd.get_dummies(pd.cut(q.launch_angle,E)).values.astype(float); ev=(q.launch_speed.values-93)/10; la=(q.launch_angle.values-32)/10
    X=np.c_[L,L*ev[:,None],L*ev[:,None]**2,L*q.x0.values[:,None]/10,L*la[:,None],q.fl]; y=(q.t).values; 
    for _ in range(3): b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; ok=e.abs()<.5 if hasattr(e,'abs') else abs(e)<.5; X,y=X[ok],y[ok]
    b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; print(nm,len(y),'slope %.2f +- %.2f, spread %.3f'%(b[-1],e.std()*np.sqrt(np.linalg.pinv(X.T@X)[-1,-1]),e.std()))
