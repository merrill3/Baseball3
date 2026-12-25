# Grounders that got through (hits): how deep they are picked up, by direction, ours tossed beside MLB's (hc_x, hc_y at 2.495 ft).   SCR=.. python3 pick18.py CELL,..
import pandas as pd,numpy as np,glob,sys,os; S=os.environ['SCR']; W='stand events launch_speed launch_angle hc_x hc_y inplay bunt'.split()
d=pd.concat([pd.read_csv(f,sep='\t',usecols=W,low_memory=False) for f in glob.glob('/root/b3-audit/ruled/pitches-2025-*')]); 
for c in W:
    if c not in('stand','events'): d[c]=pd.to_numeric(d[c],errors='coerce')
d=d[(d.inplay==1)&(d.bunt!=1)&(d.launch_angle<10)&d.events.isin(['single','double','triple'])].dropna(subset=['hc_x','launch_speed']); x=2.495*(d.hc_x-125.42); y=2.495*(198.27-d.hc_y); p=np.degrees(np.arctan2(x,y))*np.where(d.stand=='R',-1,1)
D=[('MLB',d.launch_speed.values,p,np.hypot(x,y),d.events.map({'single':1,'double':2,'triple':3}).values)]
for c in sys.argv[1].split(','): q=np.loadtxt(f'{S}/pick-{c}.csv',delimiter=','); D.append((c,q[:,0],q[:,2],q[:,3],q[:,5]))
P=[-46,-35,-25,-12,0,12,25,35,46]; print('hits on grounders of 85+ mph picked up in the outfield: median feet from home (80th percentile) / %% doubles, other line to pull line, edges %s'%(P,))
for n,e,p,r,b in D: print('%-5s'%n+' '.join('%14s'%('%.0f (%.0f)/%.0f'%(np.median(r[w]),np.percentile(r[w],80),100*(b[w]>1).mean())) for a,z in zip(P,P[1:]) for w in[(e>=85)&(p>=a)&(p<z)&(r>150)]))
