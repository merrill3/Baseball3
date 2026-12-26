# Why do our flies fall less? Hits on balls in play at 25 to 50 degrees (homers out), split into the balls we hit and what the field does with them (state.md 518a).   python3 -I flysplit.py DIR..   DIR: a folder of our pitches files
import pandas as pd,numpy as np,glob,sys
H={'single','double','triple'}; C='game_pk events launch_speed launch_angle hc_x hc_y inplay bunt stand hit_distance_sc spray'.split()
def load(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for p in ps]); d=d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.notna()&d.launch_angle.between(25,50)&(d.spray.notna() if 'spray' in d else d.hc_x.notna())].copy()
    d['hr']=d.events=='home_run'; d['hit']=d.events.isin(H); a=d.spray.astype(float) if 'spray' in d else np.degrees(np.arctan2(d.hc_x.astype(float)-126,205-d.hc_y.astype(float))); d['pull']=np.where(d.stand=='R',-a,a); d['dist']=pd.to_numeric(d.hit_distance_sc,errors='coerce').astype(float); return d
M=load([p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]); O=load([p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')])
for n,d in (('MLB',M),('ours',O)): print(n,'balls',len(d),'homers %.3f'%d.hr.mean(),'hits when it stays in %.4f'%d[~d.hr].hit.mean())
def split(names,ks):
    m=M[~M.hr]; o=O[~O.hr]; km=[pd.cut(m[c],b,labels=False) for c,b in ks]; ko=[pd.cut(o[c],b,labels=False) for c,b in ks]
    a=m.groupby(km).hit.agg(['mean','size']); b=o.groupby(ko).hit.agg(['mean','size']); a.index.names=b.index.names=[c for c,_ in ks]; j=a.join(b,lsuffix='m',rsuffix='o',how='outer').fillna(0); j=j[(j.sizem>=15)&(j.sizeo>=5)]; pm=j.sizem/j.sizem.sum(); po=j.sizeo/j.sizeo.sum()
    print('  %-34s in shared cells: MLB %.4f ours %.4f | the balls %+.4f | the field %+.4f'%(names,(pm*j.meanm).sum(),(po*j.meano).sum(),((po-pm)*(j.meanm+j.meano)/2).sum(),((j.meano-j.meanm)*(pm+po)/2).sum())); return j
E=('launch_speed',np.r_[0,60:101:5,105,125]); L=('launch_angle',np.r_[25:51:5]); P=('pull',np.r_[-90,-30,-15,0,15,30,90]); X=('dist',np.r_[0,150:451:20,600])
split('speed',[E]); split('launch',[L]); split('speed, launch',[E,L]); split('speed, launch, direction',[E,L,P]); split('where it comes down: distance, side',[X,P])
m,o=M[~M.hr],O[~O.hr]; print('by exit speed: share % MLB, ours; hits MLB, ours')
for a,b in zip(E[1][:-1],E[1][1:]): u,v=m[m.launch_speed.between(a,b,inclusive='left')],o[o.launch_speed.between(a,b,inclusive='left')]; print('   %3d-%3d  %5.1f %5.1f   %.3f %.3f'%(a,b,100*len(u)/len(m),100*len(v)/len(o),u.hit.mean(),v.hit.mean()))
print('by distance: share % MLB, ours; hits MLB, ours')
for a,b in ((0,150),(150,200),(200,240),(240,280),(280,320),(320,360),(360,400),(400,600)): u,v=m[m.dist.between(a,b,inclusive='left')],o[o.dist.between(a,b,inclusive='left')]; print('   %3d-%3d  %5.1f %5.1f   %.3f %.3f'%(a,b,100*len(u)/len(m),100*len(v)/len(o),u.hit.mean(),v.hit.mean()))
