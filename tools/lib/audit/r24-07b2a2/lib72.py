# 7b2a2's shared parts: MLB's low balls put right (low.py), ours on the same 15 ft grid (rec.js), the steps and the wrong place.   from lib72 import *
import pandas as pd,numpy as np,sys,os
D6=np.arange(-48,49,6.); EV=((0,80),(80,90),(90,98),(98,200)); LA=((-91,-10),(-10,0),(0,10)); FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split(); WC='who t x yy code sp foul la'.split()
H=lambda v,w=None:np.histogram(np.clip(v,-47.99,47.99),D6,weights=w)[0].astype(float)
tv=lambda a,b:50*np.abs(a/a.sum()-b/b.sum()).sum(); T=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v)
def mlb(y=(2024,2025),hi=10): d=pd.read_pickle('/root/w/lowc.pkl'); return d[d.y.isin(y)&(d.la<hi)].copy()
GX=lambda v:np.round(np.asarray(v,float)/15)*15; GY=lambda v:GX(np.asarray(v,float)-.5)+.5   # MLB's own cells: middles at 15 k feet across, 15 k + .5 out (7b2f's lib put ours half a cell off)
def names(f):   # who hit each ball: 7b2e's bid is a new number for every object, so the season's own files say it (by speed, launch, direction)
    import glob; c=f+'.bat.pkl'
    if os.path.exists(c): return pd.read_pickle(c)
    d=pd.concat([pd.read_csv(p,sep='\t',usecols='batter inplay bunt launch_speed launch_angle spray'.split(),low_memory=False) for p in sorted(glob.glob(f+'/pitches-*'))]).apply(pd.to_numeric,errors='coerce'); d=d[(d.inplay==1)&d.launch_speed.notna()]; k=[(d[x]*10).round() for x in ('launch_speed','launch_angle','spray')]; d=pd.DataFrame(dict(e=k[0],l=k[1],s=k[2],batter=d.batter)).drop_duplicates(['e','l','s'],keep=False); d.to_pickle(c); return d
def ours(*F,hi=10,mtl=False):   # one row a fair low ball of ours: P where it was fielded, Q the same read as MLB's are: an infielder's ball and an infield hit on the 15 ft grid, spread over its cell; the pitcher's, the catcher's and an outfielder's hits as they are
    import json; M=json.load(open('/root/w/parks.json'))['id'].index('MTL'); r=[]
    for f in F:
        a=pd.DataFrame(np.fromfile(f+'.fly','f4').reshape(-1,24).astype('f8'),columns=FC); w=pd.DataFrame(np.fromfile(f+'.who','f4').reshape(-1,8).astype('f8'),columns=WC); assert len(a)==len(w),(len(a),len(w)); a=pd.concat([a,w[['who','x','yy','code']]],axis=1); d=pd.DataFrame(np.fromfile(f+'.f32','f4').reshape(-1,34)[:,[2,3,17,14]].astype('f8'),columns=['ad','ins','front','r']); d['bid']=np.fromfile(f+'.dir','f4').reshape(-1,10)[:,8]; d=d[d.r>0].reset_index(drop=True); assert len(d)==len(a),(len(d),len(a)); z=pd.concat([a,d[['ad','ins']]],axis=1).assign(seed=f); z['e'],z['l'],z['s']=(z.ev*10).round(),(z.la*10).round(),(z.p*np.where(z.L==1,1,-1)*10).round(); r.append(z.merge(names(f),on=['e','l','s'],how='left'))
    a=pd.concat(r,ignore_index=True); a=a[(a.foul==0)&(a.la<hi)&((a.park!=M)|mtl)].copy(); s=np.where(a.L==1,1,-1); a['R']=a.L==0; a['pos']=a.who+1; a['P']=a.p; a['p']=a.P*s; g=a.pos.between(3,6)&a.x.notna(); q=np.random.default_rng(5); u=[G(a[c])+q.uniform(-7.5,7.5,len(a)) for c,G in (('x',GX),('yy',GY))]
    a['raw']=np.degrees(np.arctan2(a.x,a.yy)); a['q']=np.where(g,np.degrees(np.arctan2(*u)),a.p); a['Q']=a.q*s; return a
S=lambda d,R:d[d.R==R]
