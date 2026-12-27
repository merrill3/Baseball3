# 7b2f's shared parts: MLB's low balls (prep.py) beside the same balls through a field of ours (toss.js).   from lib import *
import pandas as pd,numpy as np,sys,os
D=np.arange(-48,49,6.); LA=[-25,-10,0,4,8,14.01]; EV=[0,80,90,98,130]; OC='i code who t x yy sp r sx sy ft s ix iy m foul dive air tb _'.split()
def mlb(): return pd.read_pickle('/root/w/low.pkl')
def ours(name,L):   # one row a tossed ball that stayed fair, beside what MLB's was
    o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%name,'f4').reshape(-1,20).astype('f8'),columns=OC); o=o[o.foul==0].copy(); q=L.iloc[o.i.astype(int).values]
    o=o.rename(columns={'yy':'y_'})
    for c in 'ev la p R b y far line'.split(): o[c]=q[c].values
    o['h']=o.tb.astype(int); o['err']=o.code==7; o['out']=(o.h==0)&~o.err; o['pos']=o.who+1; return o
GX=lambda v:np.floor(np.asarray(v)/15)*15+7.5
def plays(d=None,y=(2024,2025)):   # Savant's tracked plays (the cell's middle), or our tosses put on the same grid: off = degrees the ball's line passes from where he stood (+ toward first base), side = feet of it
    if d is None: a=pd.read_pickle('/root/w/oaa.pkl'); a=a[a.y.isin(y)&(a.way!='Back')].copy(); X=[a.sx+7,a.sy-6.5,a.ix+7,a.iy-6.5]; a['R']=a.side=='R'
    else: a=d[d.y.isin(y)&(d.r>=2)&(d.la<10)].copy() if 'y' in d else d[(d.r>=2)&(d.la<10)].copy(); a['pos']=a.r+1; a['hit']=(a.h>0)*1; X=[GX(a[c]) for c in ('sx','sy','ix','iy')]
    q=np.random.default_rng(5); X=[np.asarray(v,float)+q.uniform(-7.5,7.5,len(a)) for v in X]   # the grid spread over its cell, in both
    a['ds']=np.degrees(np.arctan2(X[0],X[1])); a['dp']=np.degrees(np.arctan2(X[2],X[3])); a['off']=a.dp-a.ds; a['feet']=np.hypot(X[0],X[1])*np.sin(np.radians(a.off)); a['rad']=np.hypot(X[2],X[3]); return a
