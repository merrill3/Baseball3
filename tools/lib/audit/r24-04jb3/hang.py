# Do our balls hang as long as MLB's? Savant's seconds from the pitch's release to the catch (or the ground, for hits), less the pitch's own flight, beside our flight's hang for the same exit speed, launch and direction.   SCR=.. python3 hang.py   (match.pkl, match.out)
import os,numpy as np,pandas as pd; S=os.environ['SCR']; m=pd.read_pickle(S+'/m/match.pkl').reset_index(drop=True); o=np.fromfile(S+'/match.out','<f4').reshape(-1,6); m['r'],m['h'],m['h5'],m['r5']=o[:,:4].T
m['lr']=np.hypot(m.lx,m.ly); m['fl']=53./(m.release_speed*1.4667*.955)   # the pitch's flight, release to bat
m['g']=m.t-m.fl-np.where(m.out==1,m.h5,m.h); m['x']=m.hit_distance_sc-np.where(m.out==1,m.r5,m.r)
E=[10,14,18,22,26,30,35,40,45,50,60]
print('launch       balls | MLB hang less ours, s: as it is (middle, spread) | at our distance (the balls that go as far as ours say) | feet MLB less ours | seconds a 10 ft longer')
for a,b in zip(E,E[1:]):
    q=m[(m.launch_angle>=a)&(m.launch_angle<b)&(m.x.abs()<40)]; X=np.c_[np.ones(len(q)),q.x/10]; k=np.linalg.lstsq(X,q.g,rcond=None)[0]; e=q.g-X@k; ok=e.abs()<3*1.48*e.abs().median(); k=np.linalg.lstsq(X[ok],q.g[ok],rcond=None)[0]
    print('%2d to %2d  %8d | %+.2f %.2f | %+.3f (%.3f) | %+.1f | %+.3f'%(a,b,len(q),q.g.median(),q.g.std(),k[0],(q.g[ok]-X[ok]@k).std()/ok.sum()**.5,q.x.median(),k[1]))
