# The chance a hit ball is in play, by launch less the bat's angle, type by type: MLB (fouls with a launch only) beside ours (an arm with .s16).   SCR=.. PIT=.. python3 fairtype.py ARM SEED
import sys; from sim15c import *; from lib19 import ours,PIT
m=pd.read_pickle(S+'/m/con.pkl'); print(m.columns.tolist(),len(m)); m=m[m.attack_angle.notna()&m.launch_angle.notna()]; q=np.fromfile(f'{PIT}/{sys.argv[1]}-{sys.argv[2]}.s16','<f4').reshape(-1,8); d=ours(sys.argv[1],[int(sys.argv[2])]).iloc[q[:,0].astype(int)]
E=[-90,-60,-45,-30,-20,-10,0,10,20,30,40,50,60,90]; A=[(m.t.astype(str).values,(m.launch_angle-m.attack_angle).values,m.inplay.values==1,m.plate_z.values),(np.array(T)[d.t.values],q[:,3]-q[:,4],d.inplay.values,q[:,7])]
print(' '*8+' '.join('%5d'%e for e in E[:-1]))
for t in T:
    for n,(a,r,i,z) in zip(('MLB','ours'),A): b=np.digitize(r,E)-1; k=(a==t)&(z>2)&(z<3); print('%-3s%-5s'%(t if n=='MLB' else '',n)+' '.join('%5.2f'%i[k&(b==j)].mean() for j in range(13))+'  share of contact '+' '.join('%4.1f'%(100*(k&(b==j)).sum()/k.sum()) for j in range(13)))
