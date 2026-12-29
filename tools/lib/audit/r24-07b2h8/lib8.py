# 7b2h8: shared parts: MLB's chops and the bench's, one row a ball.   from lib8 import *
import os,sys,json,numpy as np,pandas as pd
OC='i code who t x yy tb r sx sy ft s ix iy go foul dive how bases _ x3 y3 x4 y4 x5 y5 x6 y6'.split(); E=((30,40),(40,50),(50,60),(60,70),(70,80),(80,95)); GR=(('C',(2,)),('P',(1,)),('3B',(5,)),('1B',(3,)),('2B SS',(4,6)),('OF',(7,8,9))); YS=(2024,2025,2026)
Q=pd.read_pickle('/root/w/q.pkl'); Q['v']=np.fromfile('/root/w/sp.f32','f4'); Q.loc[Q.v==0,'v']=np.nan; Q['i']=np.arange(len(Q)); Q['band']=pd.cut(Q.ev,[30,40,50,60,70,80,95],right=False,labels=False)
KEEP=(Q.la<-30)&(Q.ev>=30)&(Q.ev<95)
def real(y=YS): d=Q[KEEP&Q.y.isin(y)&(Q.pos>0)].copy(); d['x_'],d['y_']=d.wx,d.wy; d['r_']=np.hypot(d.wx,d.wy); d['err']=(d.err>0)*1; d['hit']=(d.hit>0)*1; d['w']=1.; return d
def toss(n,y=YS):   # who, hit, where; foul balls left out, each arm's own
    o=pd.DataFrame(np.fromfile('/root/w/t8/%s.f32'%n,'f4').reshape(-1,28).astype('f8'),columns=OC); j=o.i.astype(int).values
    for c in 'y R ev la b ab batter v band aa'.split(): o[c]=Q[c].values[j]
    o=o[(o.foul==0)&o.y.isin(y)].copy(); o['pos']=o.who+1; o['hit']=(o.bases>0)*1; o['err']=(o.code==7)*1; o['x_'],o['y_']=o.x,o.yy; o['r_']=np.hypot(o.x,o.yy); return o
f0=lambda v,k='%3.0f':' '.join(k%x if x==x else '  .' for x in v)
pc=lambda v,k='%3.0f',m=30:f0(np.percentile(v,[10,25,50,75,90]),k) if len(v)>=m else '. (%d)'%len(v)
