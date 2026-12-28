# 7b2p2 (555): what a spread of each hidden draw is worth in launch, on d1's own balls (hitters of the eight leagues, by balls hit), and so what levelling the fixed deal should have moved.   python3 -W ignore launch55.py z.json
import sys,json,numpy as np,pandas as pd
Z=json.load(open(sys.argv[1])); K=['loft','high or low ball','early or late','steady timing','swing varies']; T={}
for a in ('d1','v3'):
    d=pd.read_pickle('/root/w/v/f-%s.judge.pkl'%a); d=d[d.inplay.astype(float).eq(1)&(d.bunt!=1)].copy(); d['la']=pd.to_numeric(d.launch_angle,errors='coerce'); d['ev']=pd.to_numeric(d.launch_speed,errors='coerce'); d['hr']=100.*(d.events=='home_run'); g=d.groupby(['yr','batter']).agg(n=('la','size'),la=('la','mean'),ev=('ev','mean'),hr=('hr','mean')).reset_index()
    T[a]=(g,np.array([Z['fixed' if a=='v3' else str(y)][str(b)] for y,b in zip(g.yr,g.batter)]))
for y in ('la','ev','hr'):
    out=[]
    for a in ('d1','v3'):
        g,z=T[a]; X=np.column_stack([np.ones(len(g)),z]); w=g.n.values; XW=X*w[:,None]; A=np.linalg.inv(X.T@XW); b=A@(XW.T@g[y].values); r=g[y].values-X@b; e=np.sqrt(np.diag(A@(XW.T@(XW*(r**2)[:,None]))@A)); out.append((b,e)); print('%-3s on %s, a spread is worth: '%(y,a)+', '.join('%s %+.2f (%.2f)'%(k,q,s) for k,q,s in zip(K,b[1:],e[1:])))
    b=(out[0][0]+out[1][0])/2; m=[np.average(T[a][1],axis=0,weights=T[a][0].n) for a in ('d1','v3')]; D=m[0]-m[1]; print('   the deal moved by '+', '.join('%s %+.3f'%(k,x) for k,x in zip(K,D))+': should bring %+.3f; played %+.3f'%((b[1:]*D).sum(),np.average(T['d1'][0][y],weights=T['d1'][0].n)-np.average(T['v3'][0][y],weights=T['v3'][0].n)))
