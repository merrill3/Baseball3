# Hits on grounders, tossed cells beside MLB 2025: by exit speed, by degrees from the nearest spot (each side's own spots), by direction (state.md 507b).   python3 -I infield.py 'bip-*.csv' DIR CELL..
import numpy as np,sys,pandas as pd,glob
d=pd.concat([pd.read_csv(f,usecols=['game_pk','at_bat_number','events','des','stand','launch_speed','launch_angle','hc_x','hc_y','on_1b','on_2b','on_3b']) for f in glob.glob(sys.argv[1])]).drop_duplicates(['game_pk','at_bat_number']); d=d[~d.des.fillna('').str.contains('bunt')].dropna(subset=['hc_x','launch_speed','launch_angle']); d=d[d.on_1b.isna()&d.on_2b.isna()&d.on_3b.isna()]
D={'MLB':(np.degrees(np.arctan2(d.hc_x-125.96,204.0-d.hc_y)).values,d.events.isin(['single','double','triple']).values,(d.stand=='L').values,d.launch_angle.values,d.launch_speed.values)}
for c in sys.argv[3:]: q=np.fromfile(f'{sys.argv[2]}/{c}.bip','<f4').reshape(-1,18); q=q[q[:,0]==0,1:]; D[c]=(q[:,2],np.array([0]*8+[1,2,3,4])[q[:,5].astype(int)]>0,q[:,4]>0,q[:,1],q[:,0])
T=[[32.5,11.,-36.5,-18.3],[37.7,19.5,-27.2,-6.1]]; E=[0,2,4,6,8,10,60]; V=[60,75,85,95,100,130]
w=np.arange(-45,45.1,5); ml=D['MLB']; mg=(ml[3]<10)&(ml[4]>=85); share=[np.histogram(ml[0][mg&(ml[2]==b)],w)[0] for b in(False,True)]
print('nobody on. hits by exit speed 60-75 75-85 85-95 95-100 100+ | 100+ mph by degrees from the nearest spot (2B 11 against right-handers) 0-2 .. 10+ | 85+ mph gap by direction, weighted as MLB (R, L)')
for n,(s,h,l,la,ev) in D.items():
    g=la<10; f=np.array([min(abs(x-a) for a in T[int(k)]) for x,k in zip(s,l)]); rate=[[h[g&(ev>=85)&(l==b)&(s>=a)&(s<a+5)].mean() for a in w[:-1]] for b in(False,True)]
    if n=='MLB': M=rate
    print('%-10s'%n,' '.join('%.3f'%h[g&(ev>=a)&(ev<b)].mean() for a,b in zip(V,V[1:])),'|',' '.join('%.3f'%h[g&(ev>=100)&(f>=a)&(f<b)].mean() for a,b in zip(E,E[1:])),'|',' '.join('%.3f'%np.average(abs(np.array(rate[i])-M[i]),weights=share[i]) for i in(0,1)))
    print('   R',' '.join('%.2f'%x for x in rate[0]),'\n   L',' '.join('%.2f'%x for x in rate[1]))
