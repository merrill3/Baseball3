# 7b2g1's shared parts: MLB's balls the bat met (b.pkl: in play; m.pkl: all touched) and ours (rec.js), with the same names.   from lib46 import *
import pandas as pd,numpy as np,sys,os,json
Q5=[.1,.25,.5,.75,.9]; KD='four-seam sinker cutter slider curve change'.split(); KM=dict(FF=0,FA=0,SI=1,FC=2,SL=3,ST=3,SV=3,CU=4,KC=4,CS=4,CH=5,FS=5,FO=5,SC=5)   # slider with sweeper, change with split
T=lambda a,k='%6.1f':' '.join(k%x if x==x else ' '*(len(k%0)-1)+'.' for x in a); S=lambda d,R:d[d.R==R]; q5=lambda v:np.quantile(v,Q5) if len(v)>=60 else np.full(5,np.nan)
OC='R t ad ins z aa mla ev bat_speed release_speed glanced spot end x r p hit front fall spin sq paid along usual pm ps pq pk mev sev la top tR pull'.split(); DC='lean wild dv tm0 mid y meant bell bid pid'.split(); BC='batter tm b s un hx vz haa tlean loft path lsd tsd ttop spray csd half pv'.split(); FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split()
def ours(a,seeds,D='/root/w/r2/'):   # every ball our bats touched; r: 0 glanced away, 1 past a line, 2 fair
    r=[]
    for s in seeds.split() if isinstance(seeds,str) else seeds:
        f='%s%s-%s'%(D,a,s); x=pd.DataFrame(np.fromfile(f+'.f32','f4').reshape(-1,34).astype('f8'),columns=OC); y=pd.DataFrame(np.fromfile(f+'.dir','f4').reshape(-1,10).astype('f8'),columns=DC); z=pd.DataFrame(np.fromfile(f+'.bat','f4').reshape(-1,18).astype('f8'),columns=BC); assert len(x)==len(y)==len(z); d=pd.concat([x,y,z],axis=1)
        w=pd.DataFrame(np.fromfile(f+'.fly','f4').reshape(-1,24).astype('f8'),columns=FC); i=d.index[d.r>0]; assert len(i)==len(w); d['park']=np.nan; d.loc[i,'park']=w.park.values; d['seed']=int(s); r.append(d)
    d=pd.concat(r,ignore_index=True); d['R']=d.R==1; d['fair']=d.r==2; d['same']=d.R==(d.tR==1); d['k']=d.t.map({0:0,1:1,2:2,3:3,4:3,5:4,6:5,7:5}); d['y']=d.seed; d['hr']=(d.hit==4)*1.; return d
def real(y=(2024,2025),f='/root/w/b.pkl',lah=True):
    d=pd.read_pickle(f); d=d[d.y.isin(y)].copy(); d['k']=d.pitch_type.map(KM); d=d[d.k.notna()&d.ad.notna()&d.aa.notna()&d.front.notna()&d.la.notna()]; d['la']=d.la+np.random.default_rng(9).uniform(-.5,.5,len(d)); d['p']=np.where(d.p.abs()>50,np.nan,d.p) if 'p' in d else np.nan; d['hr']=(d.events=='home_run')*1.; return d.reset_index(drop=True)
def split(d,c,by=(),half=1,least=60):   # hitter to hitter and swing to swing: true spread across hitters (split halves), and within one, both SDs, degrees. by: taken out first (cell means)
    v=d[c]-(d.groupby(list(by))[c].transform('mean') if by else 0); g=pd.DataFrame(dict(b=d.batter,y=d.y,v=v)).dropna(); r=np.random.default_rng(3); g['h']=r.integers(0,2,len(g)); a=g.groupby(['b','y','h']).v.agg(['mean','size']).unstack(); a=a[(a['size']>=least/2).all(axis=1)]; m=a['mean']; co=np.cov(m[0],m[1])[0,1]; w=g.groupby(['b','y']).v; n=w.transform('size'); wi=np.sqrt(((g.v-w.transform('mean'))**2)[n>=least].sum()/(n[n>=least].size-(w.size()>=least).sum())); return np.sqrt(max(co,0)),wi,len(a)
