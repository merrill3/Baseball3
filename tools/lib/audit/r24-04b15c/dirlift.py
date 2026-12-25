# Which way fair balls go by launch less the bat's angle: MLB beside ours (an arm with .s16), and how many of ours leave past the lines before any fair chance is rolled.   SCR=.. PIT=.. python3 dirlift.py ARM SEED
import sys; from sim15c import *; from lib19 import ours,PIT
m=pd.read_pickle(S+'/m/con.pkl'); m=m[m.attack_angle.notna()&(m.inplay==1)&m.hc_x.notna()]; a=np.degrees(np.arctan2(m.hc_x-126.,205.-m.hc_y))*np.where(m.stand=='R',1,-1); n,s=sys.argv[1:3]
q=np.fromfile(f'{PIT}/{n}-{s}.s16','<f4').reshape(-1,8); w=np.fromfile(f'{PIT}/{n}-{s}.s15','<f4').reshape(-1,20); q=q[q[:,1]==0]; k=min(len(q),len(w)); assert np.allclose(q[:k,0],w[:k,0]); d=ours(n,[int(s)]).iloc[q[:,0].astype(int)]
E=[-90,-60,-45,-30,-20,-10,0,10,20,30,40,60]; Q=lambda x:'%4.0f %4.0f %4.0f (%2.0f)'%(*np.percentile(x,[25,50,75]),x.std()) if len(x)>50 else '-'
print('minus = pulled. launch less bat | MLB fair: quarter, middle, quarter (spread) | ours fair | ours as they leave, all kept in front | of those past 45 degrees'); rm=(m.launch_angle-m.attack_angle).values; ro=q[:,3]-q[:,4]; p=w[:,19]; ip=d.inplay.values
for u,v in zip(E,E[1:]): i=(rm>=u)&(rm<v); j=(ro>=u)&(ro<v); print('%4d to %3d | %s | %s | %s | %.2f'%(u,v,Q(a.values[i]),Q(p[j&ip]),Q(p[j]),(abs(p[j])>45).mean()))
