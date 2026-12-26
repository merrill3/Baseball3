# Grounders and liners from -40 to 20 degrees: hits by launch and exit speed, MLB beside ours (even clubs).   python3 -I lowwide.py 'MLB glob' OURS.tsv ...
import pandas as pd, numpy as np, sys, glob
d=pd.concat([x[(x.type=='X')&(x.bunt.astype(str).str.lower().isin(['0','false','0.0']))&x.launch_speed.notna()&x.launch_angle.between(-40,20)&x.events.notna()] for x in (pd.read_csv(f,sep='\t',usecols=['type','bunt','events','launch_speed','launch_angle','outs_when_up','on_1b']) for f in glob.glob(sys.argv[1]))],ignore_index=True)
d['la']=d.launch_angle+np.random.default_rng(1).uniform(-.5,.5,len(d)); d['ev']=d.launch_speed; d['h']=100.*d.events.isin(['single','double','triple','home_run'])
o=pd.concat([pd.read_csv(f,sep='\t',names=['la','ev','pull','res','fl','on']) for f in sys.argv[2:]],ignore_index=True); o=o[o.res.notna()].copy(); o['h']=100.*o.res.isin(['1B','2B','3B','HR'])
L=[-40,-25,-15,-10,-6,-3,0,2,4,6,8,10,13,16,20]; E=[0,70,80,88,95,102,125]
print('MLB balls',len(d),'ours',len(o)); print('launch from    '+' '.join('%5d'%x for x in L[:-1]))
def t(D): return D.groupby([pd.cut(D.ev,E),pd.cut(D.la,L)],observed=False).h.agg(['mean','size'])
M,O=t(d),t(o)
for e in M.index.levels[0]:
    m,q=M.loc[e],O.loc[e]; print('%-10s MLB '%e+' '.join('%5.0f'%x for x in m['mean'])); print('%-10s ours'%''+' '.join('%5.0f'%x for x in q['mean'])); print('%-10s +-  '%''+' '.join('%5.1f'%x for x in 100*np.sqrt(.24/q['size'].clip(1))))
wm=d.groupby(pd.cut(d.la,L),observed=False); W=O['size']; a=(M['mean']*W).groupby(level=1,observed=False).sum()/W.groupby(level=1,observed=False).sum(); b=(O['mean']*W).groupby(level=1,observed=False).sum()/W.groupby(level=1,observed=False).sum()
print('all, our speeds: MLB '+' '.join('%5.1f'%x for x in a)); print('                 ours'+' '.join('%5.1f'%x for x in b)); print('share of these balls MLB '+' '.join('%4.1f'%x for x in 100*wm.size()/len(d))); print('                    ours '+' '.join('%4.1f'%x for x in 100*W.groupby(level=1,observed=False).sum()/len(o)))
