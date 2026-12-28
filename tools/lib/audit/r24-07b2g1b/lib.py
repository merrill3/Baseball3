# 7b2g1b's shared parts: MLB's swings (prep.py) and ours (rec.js), with the same names.   from lib import *
import pandas as pd,numpy as np,sys,os,json
Q5=[.1,.25,.5,.75,.9]; KD='four-seam sinker cutter slider curve change'.split(); GB=[-9,-1.5,1.5,4,6.5,9,11.5,14,17,40]; GL=['<-1.5','-1.5-1.5','1.5-4','4-6.5','6.5-9','9-11.5','11.5-14','14-17','17+']
T=lambda a,k='%6.1f':' '.join(k%x if x==x else ' '*(len(k%0)-1)+'.' for x in a); q5=lambda v,least=60:np.quantile(v,Q5) if len(v)>=least else np.full(5,np.nan)
OC='batter pitcher game park t v fb pv perc tm balls strikes ins z R tR read off r la aa ev p hx vz seen tsd tlean ttop csd path front dep bat p1 p2 npa mv em esd own relief half haa'.split(); TK=[0,1,2,3,3,4,5,5]
def mlb(y=(2024,2025),least=50): d=pd.read_pickle('/root/w/sw.pkl'); d=d[d.yr.isin(y)&d.front.notna()&(d.bat_speed>=least)].copy(); d['g']=np.clip(np.digitize(d.gap,GB)-1,0,8); d['c']=np.array([0,0,1,2])[d.r]; return d.reset_index(drop=True)     # c: 0 missed (a tip into the glove is a miss, as Savant counts it), 1 foul, 2 fair
def ours(arm,seeds=None,mtl=False):
    seeds=seeds or [int(x) for x in os.environ.get('SEEDS','104 105 106 107').split()]
    o=[]
    for s in seeds: d=pd.DataFrame(np.fromfile('/root/w/ours/%s-%d.f32'%(arm,s),'f4').reshape(-1,44).astype('f8'),columns=OC); P=json.load(open('/root/w/ours/%s-%d.parks'%(arm,s))); d['yr']=s; d=d if mtl else d[~d.park.isin([i for i,p in enumerate(P) if 'Vieux-Port' in p])]; o.append(d)
    d=pd.concat(o,ignore_index=True); d['k']=np.array(TK)[d.t.astype(int)]; f=d[d.k<2].groupby(['yr','pitcher']).v.agg(['mean','size']); f=f[f['size']>=20]['mean'].rename('fm'); d=d.join(f,on=['yr','pitcher']); d=d[d.fm.notna()].reset_index(drop=True); d['gap']=d.fm-d.v; d['gapd']=d.fb-d.v; d['g']=np.clip(np.digitize(d.gap,GB)-1,0,8); d['same']=d.R==d.tR; d['c']=np.array([0,1,1,2])[d.r.astype(int)]; return d
def steps(x,b): i=np.clip(np.digitize(x,b)-1,0,len(b)-2); return [(i==j)*1. for j in range(1,len(b)-1)]
def fit(y,cols): M=np.column_stack([np.ones(len(y))]+cols); b=np.linalg.lstsq(M,y,rcond=None)[0]; return b,y-M@b
def meets(d):   # arm a's place in front (SWING.bat): the base's, a ms worth other inches, and each type's own place by hand (pitch.js resolve, `meets`)
    J=json.load(open('/home/user/Baseball3/tools/lib/audit/r24-07b2g1/arms/a.json'))['SWING.bat']; N=dict(FF=[-.002,15.777,-8.215],SI=[.652,8.024,-14.93],FC=[4.672,7.199,2.458],SL=[7.928,1.39,4.63],ST=[11.815,.238,14.147],CU=[14.502,-9.292,10.439],CH=[8.05,5.15,-14.137],FS=[9.395,3.002,-10.522])
    g=d.fb.values-d.v.values; h=d.hx.values*np.where(d.tR==1,1,-1); D=np.stack([(((g-c[0])/1.642)**2+((d.vz.values-c[1])/4.199)**2+((h-c[2])/3.701)**2)/(2*.64) for c in N.values()],1); W=np.exp(D.min(1)[:,None]-D); W/=W.sum(1)[:,None]; t=lambda k:W@np.array([J[k][x] for x in N]); v=86/d.v.values
    return d.front.values+(d.dep.values-30)*.886*(J['ms']*v**J['pow']-v**.8857)+np.where(d.same,t('same'),t('other'))+np.where(d.R==1,0,t('left'))
