# Launch angle by the ball's height, degrees a foot, 1.5 to 3.6 ft, balls in play: ours beside MLB; and how much of it holds within the same hitters and counts (state.md 507e).   python3 -I heightslope.py SEASONDIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitch_type launch_speed launch_angle inplay bunt plate_z plate_x strikes batter attack_angle release_speed vaa'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in d.columns:
        if c!='pitch_type': d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); return d[(d.inplay==1)&(d.bunt!=1)&d.plate_z.between(1.5,3.6)&(d.plate_x.abs()<.9)].dropna(subset=['launch_angle','launch_speed'])
with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
D={'MLB':pd.concat(A[:3]),'ours':pd.concat(A[3:])}; print('degrees a foot: all | same hitter | exit 95+ | exit under 80 ; spread at one height ; MLB attack angle a foot; mean vertical approach')
for t in('CU','ST','SL','CH','FS','FC','SI','FF'):
    r=[]
    for n,d in D.items():
        x=d[d.pitch_type==t]; f=lambda q:np.polyfit(q.plate_z,q.launch_angle,1)[0]; w=x.copy(); 
        for c in('plate_z','launch_angle'): w[c]=x[c]-x.groupby('batter')[c].transform('mean')
        z=x[x.plate_z.between(2.2,2.6)].launch_angle.std(); a=x.dropna(subset=['attack_angle']) if 'attack_angle' in x else x[:0]; r.append('%5.1f |%5.1f |%5.1f |%5.1f ; %4.1f ; %s ; %.1f'%(f(x),f(w),f(x[x.launch_speed>=95]),f(x[x.launch_speed<80]),z,'%.1f'%np.polyfit(a.plate_z,a.attack_angle,1)[0] if len(a)>500 and a.attack_angle.std()>0 else '-',x.vaa.mean()))
    print(t,'  MLB',r[0],'   ours',r[1])
