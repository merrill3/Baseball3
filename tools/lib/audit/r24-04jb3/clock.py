# Does Savant's opportunity time start at the pitch's release? At like exit speed, launch and carry, seconds more for each second the pitch is in the air (1: at the release, 0: at contact).   SCR=.. python3 clock.py
import os,numpy as np,pandas as pd; S=os.environ['SCR']; m=pd.read_pickle(S+'/m/match.pkl').reset_index(drop=True); o=np.fromfile(S+'/match.out','<f4').reshape(-1,6); m['r'],m['h']=o[:,0],o[:,1]; m['x0']=np.hypot(m.lx,m.ly)+4-m.r; m['fl']=53./(m.release_speed*1.4667*.955)
m=m[m.launch_angle.between(14,60)&m.launch_speed.between(75,112)&(m.x0.abs()<40)].dropna(subset=['fl','t','h']); FB=m.pitch_type.isin(['FF','SI','FC']) if 'pitch_type' in m else None
def fit(q,t):
    a,e,x=(q.launch_angle-30)/10,(q.launch_speed-95)/10,q.x0/10; Z=[np.ones(len(q))]
    for i in range(4):
        for j in range(4-i):
            for k in range(3-min(i+j,2)):
                if i+j+k: Z.append(a**i*e**j*x**k)
    Z=np.column_stack(Z); f=q.fl.values-q.fl.mean(); f=f-Z@np.linalg.lstsq(Z,f,rcond=None)[0]; y=t-Z@np.linalg.lstsq(Z,t,rcond=None)[0]; ok=abs(y)<.6; b=(f[ok]*y[ok]).sum()/(f[ok]**2).sum(); s=(y[ok]-b*f[ok]).std()/np.sqrt((f[ok]**2).sum()); return b,s,ok.sum(),f.std(),(y[ok]).std()
print('bat to land, all: %.2f +- %.2f (%d balls, the pitch\'s flight varies %.3f s, left over %.3f s)'%fit(m,m.t.values))
for u,v in((60,82),(82,90),(90,95),(95,105)): print('pitches %d to %d mph: %.2f +- %.2f (%d, %.3f, %.3f)'%(u,v,*fit(m[m.release_speed.between(u,v)],m.t[m.release_speed.between(u,v)].values)))
for u,v in((14,22),(22,30),(30,40),(40,60)): k=m.launch_angle.between(u,v); print('launch %d to %d: %.2f +- %.2f (%d, %.3f, %.3f)'%(u,v,*fit(m[k],m.t[k].values)))
# without holding the carry, and a free test: with no air a ball stays up 2 v sin / g; Savant's time less that, by launch, under both readings of the clock
def plain(q): a,e=(q.launch_angle-30)/10,(q.launch_speed-95)/10; Z=np.column_stack([a**i*e**j for i in range(5) for j in range(4-min(i,3))]); f=q.fl.values; f=f-Z@np.linalg.lstsq(Z,f,rcond=None)[0]; y=q.t.values-Z@np.linalg.lstsq(Z,q.t.values,rcond=None)[0]; b=(f*y).sum()/(f*f).sum(); return b,(y-b*f).std()/np.sqrt((f*f).sum())
for u,v in((14,30),(30,40),(40,60)): print('carry not held, launch %d to %d: %.2f +- %.2f'%(u,v,*plain(m[m.launch_angle.between(u,v)])))
vv=m.launch_speed*1.4667*np.sin(np.radians(m.launch_angle)); vac=(vv+np.sqrt(vv**2+2*32.17*3))/32.17
print('launch: no air at all, ours, Savant from release, from contact: s'); print(m.assign(vac=vac,rel=m.t-m.fl,con=m.t).groupby(pd.cut(m.launch_angle,[14,20,26,32,38,45,60]),observed=True)[['vac','h','rel','con']].mean().round(2).to_string())
