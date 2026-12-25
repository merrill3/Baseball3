# A played arm's fair balls beside MLB's, whole: exit speed's percentiles, exit speed by launch (5 25 50 75 95), launch shares, told.py's lines.   python3 played.py ARM SEED,SEED
from told import *
y=pd.read_pickle(S+'/m/sw.pkl'); y=y[(y.inplay==1)&(y.bunt!=1)&y.launch_angle.notna()&y.launch_speed.notna()&y.hc_x.notna()]; g=np.degrees(np.arctan2(y.hc_x-126.,205.-y.hc_y)); p=np.where(y.stand=='L',g,-g); m=abs(p)<45; e,l=y.launch_speed.values[m],y.launch_angle.values[m]
b=np.concatenate([np.fromfile(f'{S}/pit/{sys.argv[1]}-{s}.bip','<f4').reshape(-1,17) for s in sys.argv[2].split(',')]); b=b[abs(b[:,3])<45]; E,L=b[:,0],b[:,1]; say('MLB',mlb()); say(sys.argv[1],lines(E,L,b[:,3],np.clip(b[:,5]-7,0,4),np.ones(len(b))))
Q=[1,5,10,25,50,75,90,95,99]; print('exit speed at 1 5 10 25 50 75 90 95 99: MLB',z(np.percentile(e,Q)),'| ours',z(np.percentile(E,Q)),'| mean %.2f %.2f, 95+ %.1f %.1f, 103+ %.1f %.1f'%(e.mean(),E.mean(),*(100*(x>=c).mean() for c in(95,103) for x in(e,E))))
for a,c in((-90,-30),(-30,-10),(-10,0),(0,10),(10,20),(20,25),(25,30),(30,40),(40,50),(50,60),(60,70),(70,91)):
    u=(l>=a)&(l<c); v=(L>=a-.5)&(L<c-.5); print('%4d %3d share %4.1f %4.1f | MLB'%(a,c,100*u.mean(),100*v.mean()),z(np.percentile(e[u],[5,25,50,75,95])),'| ours',z(np.percentile(E[v],[5,25,50,75,95])),'| 100+ %.1f %.1f'%(100*(e[u]>=100).mean(),100*(E[v]>=100).mean()))
