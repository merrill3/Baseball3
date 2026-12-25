# Exit speed for each mph of a hitter's own bat speed, inside a hitter, fair balls: MLB (own.pkl's balls) and played arms (the lever drops effortBar).   SCR=.. python3 ownbat.py ARM:901,902
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']; W=lambda d,k:d[k]-d.groupby('h')[k].transform('mean')
f=lambda d:np.polyfit(W(d,'bat'),W(d,'ev'),1)[0]
m=pd.read_pickle(S+'/m/own.pkl'); m=pd.DataFrame(dict(h=m.batter.astype(str)+m.y.astype(str),bat=m.bat_speed,ev=m.launch_speed)).dropna(); g=(W(m,'bat').abs()<12); print('MLB %.2f (swings within 12 mph of his usual %.2f)'.replace('his','the hitter\'s')%(f(m),f(m[g])))
for a in sys.argv[1:]:
    n,s=a.split(':'); L=[]
    for i in s.split(','): p=f'{S}/pit16/{n}-{i}'; x=np.fromfile(p+'.s15','<f4').reshape(-1,20); k=x[:,0].astype(int); w=np.fromfile(p+'.s12','<f4').reshape(-1,24)[k]; h=np.fromfile(p+'.s14','<f4').reshape(-1,5)[k]; L.append(pd.DataFrame(dict(h=[f'{i}-{int(v)}' for v in h[:,0]],bat=w[:,2].astype(float),ev=x[:,12].astype(float))))
    d=pd.concat(L,ignore_index=True); print(n,'%.2f (within 12: %.2f)'%(f(d),f(d[W(d,'bat').abs()<12])))
