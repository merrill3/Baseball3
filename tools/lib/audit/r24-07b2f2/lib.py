# 7b2f2's shared parts: MLB's low balls (prep.py) beside the same balls through a field of ours (toss.js).   from lib import *
import pandas as pd,numpy as np,sys,os
D=np.arange(-48,49,6.); LA=[-25,-10,0,4,8,14.01]; EV=[0,80,90,98,130]; OC='i code who t x yy sp sx sy ft back bat wall t125 t200 q air tb r1 end'.split()
def mlb(k='low'): return pd.read_pickle('/root/w/%s.pkl'%k)
def ours(name,L):   # one row a tossed ball that stayed fair, beside what MLB's was
    o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%name,'f4').reshape(-1,20).astype('f8'),columns=OC); o=o[o.code>=0].copy(); q=L.iloc[o.i.astype(int).values]
    o=o.rename(columns={'yy':'y_'})
    for c in 'ev la p R b y far line v h pos out2'.split(): o[{'h':'mh','pos':'mpos','v':'v'}.get(c,c)]=q[c].values
    o['h']=o.tb.astype(int); o['err']=o.code==7; o['out']=(o.h==0)&~o.err; o['pos']=o.who+1; return o
