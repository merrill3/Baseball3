# Are MLB's speeds on steep mishits real, or filled in where the cameras lost the ball? (state.md 535a)   python3 -I steepspeed.py SCRATCH
# Reads fair balls 2024 to 2026: repeated (speed, launch) pairs, and whole curves of speed by launch without them, beside a season of ours.
import sys, glob, pandas as pd, numpy as np
S=sys.argv[1]; C=['game_type','description','launch_speed','launch_angle','bb_type','events']
def mlb(y):
    f=sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*.tsv.gz'%y)); o=[]
    for p in f:
        d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
        if 'game_type' in d: d=d[d.game_type=='R']
        o.append(d[d.description.astype(str).str.startswith('hit_into_play')])
    d=pd.concat(o); d['launch_speed']=pd.to_numeric(d.launch_speed,errors='coerce'); d['launch_angle']=pd.to_numeric(d.launch_angle,errors='coerce'); return d
Z=[-90,-40,-25,-10,0,10,20,30,40,50,90]; Q=[.05,.2,.4,.5,.6,.8,.95]
def show(n,d):
    d=d.dropna(subset=['launch_speed','launch_angle']); z=pd.cut(d.launch_angle,Z)
    for k,g in d.groupby('z' if 'z' in d else z,observed=False):
        if len(g)>30: print('  %-9s %-11s n %6d  %4.1f of 100  mean %.1f  quantiles %s'%(n,k,len(g),100*len(g)/len(d),g.launch_speed.mean(),g.launch_speed.quantile(Q).round(0).astype(int).tolist()))
for y in (2024,2025,2026):
    d=mlb(y); miss=d.launch_speed.isna()|d.launch_angle.isna()
    print(y,'fair balls',len(d),'without speed or launch %.2f%%'%(100*miss.mean()),d[miss].bb_type.value_counts().to_dict())
    v=d.dropna(subset=['launch_speed','launch_angle']).groupby(['launch_speed','launch_angle']).size().sort_values(ascending=False)
    print('  most repeated pairs',[(a,b,int(n)) for (a,b),n in v.head(8).items()])
    bad=set(v[v>=25].index); k=pd.Series(list(zip(d.launch_speed,d.launch_angle)),index=d.index).isin(bad)
    print('  pairs seen 25 times or more hold %.2f%% of balls'%(100*k.mean())); show('MLB',d[~k]) if y!=2026 else show('MLB 26',d[~k])
import os
for n in sys.argv[2:]:
    p=glob.glob(n+'/*'); print(n,[os.path.basename(x) for x in p][:5])
