# How far under or over the ball MLB's bats are, by the ball's height, read back through a ball-bat collision (Nathan's constants, from Gemini's note; state.md 507f). Balls in play, 2024 to 2026.   python3 -I offset.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
R=2.70; Q=1.20; B=.33
def out(D,vb,va,g,p,spin):   # launch and exit speed. D: ball centre over bat centre, inches; g: descent; p: attack; spin: mph of surface, + backspin
    th=np.arcsin(np.clip(D/R,-.999,.999)); g,p=np.radians(g),np.radians(p); n=(np.cos(th),np.sin(th)); t=(-np.sin(th),np.cos(th)); b=(-vb*np.cos(g),-vb*np.sin(g)); a=(va*np.cos(p),va*np.sin(p))
    bn,bt=b[0]*n[0]+b[1]*n[1],b[0]*t[0]+b[1]*t[1]; an,at=a[0]*n[0]+a[1]*n[1],a[0]*t[0]+a[1]*t[1]; vn=bn+Q*(an-bn); vt=bt+B*(at-bt-spin); x,z=vn*n[0]+vt*t[0],vn*n[1]+vt*t[1]; return np.degrees(np.arctan2(z,x)),np.hypot(x,z)
W='pitch_type release_speed launch_speed launch_angle inplay bunt plate_z plate_x strikes bat_speed attack_angle vaa release_spin_rate swing whiff miss_distance intercept_ball_minus_batter_pos_y_inches'.split()
def load(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in W,low_memory=False)
    for c in d.columns:
        if c!='pitch_type': d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); return d[(d.swing==1)&(d.bunt!=1)&(d.plate_x.abs()<.9)&d.plate_z.between(1.5,3.6)&(d.bat_speed>50)]
if __name__=='__main__':
    print("Nathan's four points (8 98, 22 96, 11 98, 26 100):",' '.join('%.1f %.0f'%out(np.float64(D),84,70,6,p,19) for p,D in((0,.5),(0,1.),(17,.5),(17,1.))))
    with Pool(4) as p: d=pd.concat(p.map(load,[f for y in(2024,2025,2026) for f in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]))
    S={'FF':19,'SI':14,'FC':8,'SL':2,'ST':-4,'CU':-17,'CH':10,'FS':7}; G=np.arange(-2.65,2.66,.05); H=[1.5,2,2.5,2.9,3.2,3.6]
    x=d[(d.inplay==1)&(d.launch_angle.abs()<=85)].dropna(subset=['launch_angle','launch_speed','attack_angle','vaa']).copy(); x['vb']=x.release_speed*.915; x['sp']=x.pitch_type.map(S); x=x[x.sp.notna()]
    L=np.stack([out(D,x.vb.values,x.bat_speed.values,-x.vaa.values,x.attack_angle.values,x.sp.values)[0] for D in G],1); L=np.maximum.accumulate(L,1); x['D']=[np.interp(l,r,G) for l,r in zip(x.launch_angle.values,L)]
    x['ev']=out(x.D.values,x.vb.values,x.bat_speed.values,-x.vaa.values,x.attack_angle.values,x.sp.values)[1]; z=x[(x.launch_speed/x.ev>.93)]; print('exit speed, collision minus real, hits near the sweet spot: launch under 0 %.1f, 0-30 %.1f, 30+ %.1f'%tuple((z.ev-z.launch_speed)[m].mean() for m in(z.launch_angle<0,z.launch_angle.between(0,30),z.launch_angle>30)))
    print('offset in inches (+ bat under the ball), balls in play, by height',H,': mean and spread; slope an inch a foot')
    for t in S:
        q=x[x.pitch_type==t]; w=[q[q.plate_z.between(a,b)] for a,b in zip(H,H[1:])]; print(t,'mean',' '.join('%+.2f'%v.D.mean() for v in w),'| spread',' '.join('%.2f'%v.D.std() for v in w),'| slope %.2f'%np.polyfit(q.plate_z,q.D,1)[0],'| attack',' '.join('%.0f'%v.attack_angle.mean() for v in w))
    print('high curves, 2.9 to 3.6 ft, by strikes: n, bat, attack, out front, launch, under 0, 50+')
    for n,m in(('0-1 strikes',x.strikes<2),('2 strikes',x.strikes==2)): q=x[m&(x.pitch_type=='CU')&(x.plate_z>=2.9)]; print(n,len(q),'%.1f %.1f %.1f'%(q.bat_speed.mean(),q.attack_angle.mean(),q.intercept_ball_minus_batter_pos_y_inches.mean()),'%.0f %.2f %.2f'%(q.launch_angle.median(),(q.launch_angle<0).mean(),(q.launch_angle>=50).mean()))
    print('early or late (contact point against the usual at that height, 4 in): launch angle for early minus late; curves low and high, fastballs')
    for t,a,b in(('CU',1.5,2.2),('CU',2.9,3.6),('FF',1.5,2.2),('FF',2.9,3.6)):
        q=x[(x.pitch_type==t)&x.plate_z.between(a,b)].dropna(subset=['intercept_ball_minus_batter_pos_y_inches']); y=q.intercept_ball_minus_batter_pos_y_inches-q.intercept_ball_minus_batter_pos_y_inches.mean(); print(t,a,b,'early %.1f, usual %.1f, late %.1f'%tuple(q.launch_angle[m].mean() for m in(y>4,y.abs()<=4,y<-4)),'offset %+.2f %+.2f %+.2f'%tuple(q.D[m].mean() for m in(y>4,y.abs()<=4,y<-4)))
