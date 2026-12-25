# Exit speed of balls in play by launch less the bat's angle, type by type: MLB beside ours (.s16), and the bat's speed.   SCR=.. PIT=.. python3 evtype.py ARM SEED
import sys; from sim15c import *; from lib19 import ours,PIT
m=pd.read_pickle(S+'/m/con.pkl'); m=m[m.attack_angle.notna()&(m.inplay==1)]; q=np.fromfile(f'{PIT}/{sys.argv[1]}-{sys.argv[2]}.s16','<f4').reshape(-1,8); d=ours(sys.argv[1],[int(sys.argv[2])]).iloc[q[:,0].astype(int)]; E=[-90,-45,-20,-10,0,10,20,30,40,60,90]
A=[(m.t.astype(str).values,(m.launch_angle-m.attack_angle).values,m.launch_speed.values,m.bat_speed.values),(np.array(T)[d.t.values][d.inplay.values],(q[:,3]-q[:,4])[d.inplay.values],d.ev.values[d.inplay.values],d.bat.values[d.inplay.values])]
print('mean exit, ours less MLB, by launch less bat; then 90th percentile; then bat speed ours, MLB'); print(' '*4+' '.join('%5d'%e for e in E[:-1]))
for t in T+['all']:
    B=[(np.digitize(r,E)-1,e,a==t if t!='all' else a!='',b) for a,r,e,b in A]; f=lambda g:' '.join('%+5.1f'%(g(B[1][1][B[1][2]&(B[1][0]==j)])-g(B[0][1][B[0][2]&(B[0][0]==j)])) for j in range(10)); print('%-3s '%t+f(np.mean),'|',f(lambda x:np.percentile(x,90)),'| %.1f %.1f'%(np.nanmean(B[1][3][B[1][2]]),np.nanmean(B[0][3][B[0][2]])))
