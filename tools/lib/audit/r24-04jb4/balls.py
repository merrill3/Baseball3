# Our balls or our field?  For 100 fair balls, by launch: MLB, MLB's hitters on balls like ours (speed, launch, where it comes down), ours; from played .bip files.   SCR=.. python3 balls.py ARM:901,902 ..
import sys; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); from dp import *; from scipy.spatial import cKDTree
b=pd.read_pickle(S+'/m/bip.pkl'); b=b[~b.bunt&(b.home_team!='COL')&b.launch_speed.notna()&b.launch_angle.notna()&b.pull.notna()&(b.pull.abs()<=45)]; X=lambda e,l,p:np.c_[e,l*1.2,p*.5]; T=cKDTree(X(b.launch_speed,b.launch_angle,b.pull)); K=['single','double','triple','home_run']; H=np.column_stack([b.events.eq(k) for k in K]).astype(float); E=[-90,-20,0,5,10,15,20,25,30,35,40,50,90]
for a in sys.argv[1:]:
    d,G=ours(a.split('=')[-1]); d=d[d.pull.abs()<=45].sample(80000,random_state=1); w=H[T.query(X(d.ev,d.la,d.pull),k=15)[1]].mean(1); k=d.k.values; c=None; o=np.column_stack([k=='1B',(k=='XB')&(d.code.values==9),(k=='XB')&(d.code.values==10),k=='HR']).astype(float); n1=len(b)/100; n2=len(d)/100
    print(a,'| share MLB ours | singles, doubles, triples, homers for 100 fair balls: MLB, MLB on our balls, ours')
    for u,v in zip(E,E[1:]):
        i=b.launch_angle.between(u,v,inclusive='left').values; j=d.la.between(u,v,inclusive='left').values; print('%4d %5.1f %5.1f |'%(u,i.sum()/n1,j.sum()/n2),' | '.join('%5.2f %5.2f %5.2f'%(H[i,z].sum()/n1,w[j,z].sum()/n2,o[j,z].sum()/n2) for z in range(4)))
    print(' all             |',' | '.join('%5.2f %5.2f %5.2f'%(H[:,z].sum()/n1,w[:,z].sum()/n2,o[:,z].sum()/n2) for z in range(4)),'| hits %.2f %.2f %.2f'%(H.sum()/n1,w.sum()/n2,o.sum()/n2))
