# Hits on grounders by exit speed for toss18.js cells, MLB 2025 beside (state.md 507a).   python3 hardsoft.py TOSS_DIR CELL,CELL..
import sys,glob,numpy as np,pandas as pd
m=pd.concat([pd.read_csv(f,sep='\t',usecols=['inplay','bunt','events','launch_speed','launch_angle','hc_x','hc_y','stand'],low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-2025-*'))]).reset_index(drop=True)
for c in('inplay','bunt','launch_speed','launch_angle','hc_x','hc_y'): m[c]=pd.to_numeric(m[c],errors='coerce').astype(float)
m=m[(m.inplay==1)&(m.bunt!=1)&m.launch_speed.notna()&m.launch_angle.notna()&m.hc_x.notna()]; m=m.rename(columns={'launch_speed':'ev','launch_angle':'la'}); m['pull']=np.degrees(np.arctan2(m.hc_x-125.42,198.27-m.hc_y))*np.where(m.stand=='R',-1,1)
K=np.array([0]*8+[1,2,3,4]); EV={'single':1,'double':2,'triple':3,'home_run':4}; X={'MLB':(m.la.values,m.pull.values,m.events.map(EV).fillna(0).values,m.ev.values)}
for c in sys.argv[2].split(','): a=np.fromfile(f'{sys.argv[1]}/{c}.bip','<f4').reshape(-1,18); q=a[a[:,0]==0,1:]; X[c]=(q[:,1],np.where(q[:,4]>0,q[:,2],-q[:,2]),K[q[:,5].astype(int)],q[:,0])
E=[(20,60),(60,75),(75,85),(85,95),(95,100),(100,105),(105,125)]; print('hits on grounders by mph  '+' '.join('%8s'%('%d-%d'%e) for e in E)+'     all  doubles in 1,000 of all balls')
for n,(l,p,k,e) in X.items(): g=(l<10)&(l>=-91); print('%-26s'%n+' '.join('%8.3f'%(k[g&(e>=a)&(e<b)]>0).mean() for a,b in E)+'  %.3f  %.1f'%((k[g]>0).mean(),1000*(k==2).mean()))
