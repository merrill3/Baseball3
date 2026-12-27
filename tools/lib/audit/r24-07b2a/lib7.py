# 7b2a's shared parts: whole.py's curves, MLB's touched balls (prep7.py) and ours (rec7.js).   from lib7 import *
import pandas as pd,numpy as np,sys,os,glob
E8=np.arange(-48,49,8.); H=lambda v:np.histogram(np.clip(v,-47.99,47.99),E8)[0]; KIND=(('grounders',-91,10),('liners',10,25),('flies',25,50))
def tv(a,b): a,b=np.asarray(a,float),np.asarray(b,float); return 50*np.abs(a/a.sum()-b/b.sum()).sum()
def show(v,w=8): h=np.histogram(np.clip(v,-47.99,47.99),np.arange(-48,49,w))[0]; return ' '.join('%4.1f'%x for x in h/h.sum()*100)
def mlb(f='/root/w/m.pkl'): d=pd.read_pickle(f); d['u']=d.la-d.aa; return d
OC='R t ad ins z aa la ev bat_speed release_speed kept spot end hin p0 r p hit x front'.split()
def ours(*F):
    d=pd.concat([pd.DataFrame(np.fromfile(f,'f4').reshape(-1,20).astype('f8'),columns=OC) for f in F],ignore_index=True); d['u']=d.la-d.aa; d['fair']=d.r==2; d['R']=d.R==1; return d
