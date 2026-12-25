# Off the centre: does MLB's exit speed fall the way a glancing collision says, and is it the same for every pitch? And do weak grounders go the other way? (state.md 506g)   python3 -I glance.py
import pandas as pd,numpy as np,glob,gzip; from multiprocessing import Pool
H=gzip.open(sorted(glob.glob('/root/b3-audit/ruled/pitches-2025-*'))[0],'rt').readline().rstrip('\n').split('\t')
W=[c for c in H if c in 'pitch_type stand events launch_speed launch_angle hc_x hc_y inplay bunt plate_x plate_z release_speed bat_speed attack_angle attack_direction swing_path_tilt vaa vy0 vz0 ay az vaa intercept_ball_minus_batter_pos_y_inches'.split()]
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in W:
        if c not in('pitch_type','stand','events'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); return d[(d.inplay==1)&(d.bunt!=1)]
with Pool(3) as p: d=pd.concat(p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]))
print('columns',W); d=d[(d.bat_speed>=50)&(d.attack_direction.abs()<60)].dropna(subset=['launch_speed','launch_angle','attack_angle','hc_x'])
d['attack_direction']*=-1; d['sq']=d.launch_speed/(1.2277*d.bat_speed+.2277*.9*d.release_speed); d['off']=d.launch_angle-d.attack_angle; d['pull']=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))*np.where(d.stand=='R',-1,1)
T=['FF','SI','SL','CU','CH']; b=[-90,-60,-45,-30,-20,-10,0,10,20,30,45,60,90]
print('share of the most exit speed the swing could give (median | 90th percentile), by launch less the bat\'s own angle; then how often balls land there')
for lo,hi in zip(b,b[1:]):
    r=[]
    for t in T:
        x=d[(d.pitch_type==t)]; y=x[x.off.between(lo,hi,inclusive='left')]; r.append('%s %.2f|%.2f %4.1f%%'%(t,y.sq.median(),y.sq.quantile(.9),100*len(y)/len(x)))
    print('%4d to %3d '%(lo,hi),'  '.join(r))
g=d[d.launch_angle<10]; print('grounders: pull (degrees, + pull side), by exit speed, and by share of the most')
for lo,hi in((20,60),(60,75),(75,85),(85,95),(95,105),(105,125)): x=g[g.launch_speed.between(lo,hi,inclusive='left')]; print('  ',lo,hi,len(x),'%.1f'%x.pull.mean(),'bat pointing %.1f'%x.attack_direction.mean())
z=lambda c:g[c]-g[c].mean(); s=np.where(g.stand=='R',1.,-1.)
for n,cs in(('exit share alone',['sq']),('+ launch less bat angle',['sq','off']),('+ bat direction, place',['sq','off','attack_direction','px','plate_z'])):
    g=g.assign(px=g.plate_x*s).dropna(subset=['plate_z']); s=np.where(g.stand=='R',1.,-1.); A=np.c_[np.ones(len(g)),*[z(c) for c in cs]]; B=np.linalg.lstsq(A,g.pull,rcond=None)[0]; print('  ',n,'| degrees to the pull side for +.1 of the share: %.1f'%(B[1]*.1),'| R2 %.2f'%(1-np.var(g.pull-A@B)/np.var(g.pull)),dict(zip(cs,B[1:].round(2))))

# The collision itself: ball in at vaa, bat at its own angle; push along the line between centres (1 + .2277) x closing speed, and a grip of 2/7 of the sliding speed (a ball that ends up rolling: a textbook value, not fitted).
print('physics: share of the most by launch less bat angle | MLB 90th percentile over its own best')
for t in ('FF','CU','CH'):
    x=d[d.pitch_type==t]; vb=.9*x.release_speed.mean(); va=np.radians(-x.vaa.mean()); bt=x.bat_speed.mean(); aa=np.radians(x.attack_angle.mean()); ball=np.array([-vb*np.cos(va),-vb*np.sin(va)]); bat=bt*np.array([np.cos(aa),np.sin(aa)]); rel=bat-ball; O=[]
    for f in np.radians(np.arange(-70,85,.25)):
        n=np.array([np.cos(f),np.sin(f)]); u=np.array([-n[1],n[0]]); v=ball+n*1.2277*(rel@n)+u*(2/7)*(rel@u); O.append((np.degrees(np.arctan2(v[1],v[0])-aa),np.hypot(*v)))
    O=np.array(O); m=O[:,1].max(); q=x.groupby(pd.cut(x.off,b)).sq.quantile(.9); print(t,'in at %.1f, bat up %.1f, best at %+.0f |'%(np.degrees(va),np.degrees(aa),O[O[:,1].argmax(),0]),' '.join('%d: %.2f/%.2f'%((lo+hi)/2,O[np.abs(O[:,0]-(lo+hi)/2).argmin(),1]/m,q.iloc[i]/q.max()) for i,(lo,hi) in enumerate(zip(b,b[1:]))))
