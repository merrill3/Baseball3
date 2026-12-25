# The place along the bat from depth, the pitch's side and height; the exit speed kept and the miss's shift and spread by that place. MLB, fair balls, one curve for every type?   SCR=.. python3 curve.py
import os,numpy as np,pandas as pd; from scipy.optimize import least_squares
S=os.environ['SCR']; d=pd.read_pickle(S+'/m/cause.pkl'); A=np.column_stack([d.front-30,d.ins,d.plate_z-2.4,np.ones(len(d))]); 
for k in('all','fast','breaking','slow'):
    m=np.ones(len(d),bool) if k=='all' else (d.k==k).values; b=np.linalg.lstsq(A[m],d.al[m],rcond=None)[0]; r=d.al[m]-A[m]@b; print(k,'al = %.3f front-30 %+.2f ins %+.2f z %+.2f'%tuple(b),'| left spread %.2f'%r.std(),'| by depth fifth: middle',' '.join('%+.2f'%x for x in r.groupby(pd.qcut(d.front[m],5,labels=False)).mean()),'spread',' '.join('%.1f'%x for x in r.groupby(pd.qcut(d.front[m],5,labels=False)).std()))
    if k=='all': d['alm']=A@b; d['alr']=d.al-d.alm
B=[-9,24,28,32,36,40,44,47,50,53,56,60,99]; c=pd.cut(d.al,B,labels=False); print('along, from:',B[:-1])
for n,fn in(('kept: 10',lambda g:g.kept.quantile(.1)),('25',lambda g:g.kept.quantile(.25)),('50',lambda g:g.kept.quantile(.5)),('75',lambda g:g.kept.quantile(.75)),('90',lambda g:g.kept.quantile(.9))):
    print(n.rjust(10),' '.join('%5.2f'%fn(g) for _,g in d[abs(d['miss'])<1.5].groupby(c)))
for k in('fast','breaking','slow'):
    q=d[d.k==k]; Z=np.column_stack([q.plate_z-2.4,q.attack_angle-10,np.ones(len(q))]); print(k,'share',' '.join('%5.1f'%x for x in 100*np.histogram(q.al,B)[0]/len(q)),'| miss middle',' '.join('%5.2f'%x for x in q['miss'].groupby(c[q.index]).mean()),'| spread',' '.join('%5.2f'%x for x in q['miss'].groupby(c[q.index]).std()))
# by the place told from depth and side alone (what the engine can know), with the rest as noise
c=pd.cut(d.alm,[-9,24,28,32,36,40,44,48,52,99],labels=False); print('by the told place: kept 10 50 90, miss middle and spread, true place mean and spread')
for i,g in d.groupby(c): print('%2d %6d | %.2f %.2f %.2f | %+.2f %.2f | %.1f %.1f | launch %.0f'%(i,len(g),*g.kept.quantile([.1,.5,.9]),g['miss'].mean(),g['miss'].std(),g.al.mean(),g.al.std(),g.launch_angle.median()))
