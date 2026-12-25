# Exit speed of balls in play, played seasons beside MLB: mean, percentiles, 95+ and 110+, and the recorded places (soft flies, hard flies, liners, soft grounders).   python3 -I ev19.py NAME=GLOB ..    MLB: the older ruler, 2024-26
import pandas as pd,numpy as np,glob,sys
G={'MLB':'/root/b3-audit/ruled/pitches-*.tsv.gz'}; G.update(a.split('=',1) for a in sys.argv[1:]); R={}
for n,g in G.items():
    d=pd.concat([pd.read_csv(f,sep='\t',usecols='inplay bunt launch_speed launch_angle events'.split(),low_memory=False) for f in sorted(glob.glob(g))]); d=d[(d.inplay==1)&(d.bunt!=1)].dropna(subset=['launch_speed','launch_angle']); e=d.launch_speed; a=d.launch_angle; H=d.events.isin(['single','double','triple','home_run']); hr=d.events=='home_run'
    s=lambda k:'%.2f'%(100*k.mean()); w=lambda k:'%.3f of %.2f %%'%(H[k].mean(),100*k.mean()); o={'balls':len(d),'mean':'%.2f'%e.mean()}
    for p in (1,10,25,50,75,90,99): o['%dth'%p]='%.1f'%np.percentile(e,p)
    o.update({'95+ %':s(e>=95),'105+ %':s(e>=105),'110+ %':s(e>=110)})
    o['flies 60-75 mph, 25-50 deg, hits']=w(e.between(60,75)&a.between(25,50)); o['flies 75-90, hits']=w(e.between(75,90)&a.between(25,50)); k=e.between(100,105)&a.between(25,35); o['flies 100-105, 25-35, hits']=w(k); o['  homers']='%.3f'%hr[k].mean(); o['liners (10-25) 90-100']=w(e.between(90,100)&a.between(10,25)); o['grounders under 75']=w((e<75)&(a<10)); R[n]=o
print(pd.DataFrame(R).to_string())
