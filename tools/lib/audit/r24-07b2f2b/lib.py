# 7b2f2b's shared parts: MLB's hits an outfielder had (inputs.py) beside our clock for the same balls (field.js), and the meter.   from lib import *
import pandas as pd,numpy as np,sys,os
from math import erf
COL='i who t x yy sx sy ft back2 bat2 back3 bat3 back4 home ang turn charged wall t90 t125 t150 t200 t250 t300 dir130 stop d2 pc need xfer vball ready'.split(); JU=.14
BANDS=[('left line',-47,-42),('left',-42,-38),('left in',-38,-32),('left gap',-24,-10),('center',-10,10),('right gap',10,24),('right in',32,38),('right',38,42),('right line',42,47)]
def load(name='il',base='hl'):   # one row a toss: MLB's ball (h, p, ev, la, v, R ..) and ours
    L=pd.read_pickle('/root/w/%s.pkl'%base); o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%name,'f4').reshape(-1,32).astype('f8'),columns=COL); o=o[o.who>=0].reset_index(drop=True); q=L.iloc[o.i.astype(int).values].reset_index(drop=True)
    d=pd.concat([o,q[[c for c in q if c not in o and c not in ('t','x')]]],axis=1); d['m2']=d.back2-d.bat2; d['m3']=d.back3-d.bat3; d['m4']=d.back4-d.home; d['x2']=(d.h>1)|d.out2; d['far0']=np.hypot(d.x,d.yy); d['a']=d.p.abs()
    f='/root/w/t/%s.f32'%('pl' if base=='hl' else 'ph')
    if os.path.exists(f): P=pd.DataFrame(np.fromfile(f,'f4').reshape(-1,32).astype('f8'),columns=COL); P=P[P.who>=0].drop_duplicates('i').set_index('i'); P['m2']=P.back2-P.bat2; d=d.merge(P[['ang','d2','m2','t','ft','charged','turn','x','yy','sx','sy','vball','wall','dir130','stop','need']].add_prefix('q_'),left_on='i',right_index=True,how='left'); d['q_out']=np.hypot(d.q_x,d.q_yy)
    return d
from numpy import vectorize; N=lambda z:.5*(1+vectorize(erf)(np.clip(z,-8,8)/2**.5))
def pr(m,s,w,dare=.08): return N((np.asarray(m)+s-dare)/np.sqrt(JU**2+w*w))
def late(d,m='m2',y='x2',dare=.08,w=0.,lo=-3,hi=5):   # seconds added to every ball that make ours as many as MLB's on the same balls; its error; ours before; MLB's
    d=d[d[m].notna()]; H=d[d.h>0]; n=H.i.nunique(); q=H[y].astype(float).mean(); M=d[m].values; W=(1-d.pc).values   # MLB's: its hits; ours: each ball as far as ours doesn't catch it
    if n<25: return np.nan,np.nan,np.nan,np.nan,n
    f=lambda s:np.average(pr(M,s,w,dare),weights=W); e=np.sqrt(max(q*(1-q),.25/n)/n); a,b=lo,hi
    for _ in range(26): c=(a+b)/2; a,b=(c,b) if f(c)<q else (a,c)
    s=(a+b)/2; g=(f(s+.1)-f(s-.1))/.2; return s,e/max(g,1e-3),100*f(0),100*q,n
def ml(d,m='m2',y='x2',dare=.08,S=np.arange(-2,4.01,.1),Ws=(0,.2,.4,.6,.8,1.,1.3,1.7,2.2,3.)):   # most likely (seconds, width) by the balls one by one
    d=d[d[m].notna()&(d.h>0)]; M=d[m].values; x=d[y].values.astype(bool); b=(-1e18,0,0)
    for w in Ws:
        for s in S: p=np.clip(pr(M,s,w,dare),1e-4,1-1e-4); l=np.where(x,np.log(p),np.log(1-p)).sum()/2; b=max(b,(l,round(s,2),w))
    return b
def show(t,r): print('%-24s'%t+' | '.join('  .                   ' if x[0]!=x[0] else '%5.2f (%.2f) %3.0f>%3.0f %4d'%x for x in r))
