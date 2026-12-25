# Short flies, 200 to 260 ft and 3 to 4.5 s in our flight: is it the ball, where they stand, or the run? MLB's own chances beside the toss's.   SCR=.. python3 short.py LAWS.json NAME TOSS.f32 BALLS
import sys; F=sys.argv[3:5]; sys.path.insert(0,'tools/lib/audit/r24-04jb3')
from law15 import *
from front import toss,side
q=dict(Q0,**json.load(open(sys.argv[1]))[sys.argv[2]]); m=pd.read_pickle(S+'/m/match.pkl'); m=m[(m.home_team!='COL')&(m.launch_speed>=50)&m.launch_angle.between(15,60)&(m.pull.abs()<=45)].dropna(subset=['release_speed','t']); m['ev'],m['la'],m['p']=m.launch_speed,m.launch_angle,m.pull; m['aa']=m.attack_angle.where(m.attack_angle.between(-30,50)).fillna(4+.3*m.la); v=V(m); o=fly(v[0],v[1],start(*v,q),v[3],q); m['R'],m['H']=o[1,0],o[1,2]; m['tb']=m.t-53./(m.release_speed*1.4667*.955)
t=toss(F[0]); t['tb']=t.t-.43; t['r']=np.hypot(t.lx,t.ly); m['ss']=np.hypot(m.sx,m.sy); t['ss']=np.hypot(t.sx,t.sy); m['lr']=np.hypot(m.lx,m.ly); h=np.fromfile(F[1]+'.hang','<f4').reshape(-1,6); t['R'],t['H']=h[t.i,0],h[t.i,1]; m['g'],t['g']=side(m),side(t)
b=pd.read_pickle(F[1]+'.pkl').reset_index(drop=True); no=b.hit_location.values<7; 
for u,w in((200,220),(220,240),(240,260),(260,280)):
    for x,y in((3,3.5),(3.5,4),(4,4.5)):
        a=m[m.R.between(u,w)&m.H.between(x,y)]; c=t[t.R.between(u,w)&t.H.between(x,y)&~((t.outany==1)&(t.who<6))]
        if len(a)>30: print('%d ft %.1f s: MLB %4d caught %.2f t %.2f (ours says %.2f) lands %.0f stands %.0f d %.0f | ours %4d caught %.2f t %.2f lands %.0f stands %.0f d %.0f'%(u,x,len(a),a.out.mean(),a.tb.mean(),a.H.mean(),a.lr.mean(),a.ss.mean(),a.d.mean(),len(c),c.out.mean(),c.tb.mean(),c.r.mean(),c.ss.mean(),c.d.mean()))
