# How far a fly must carry to leave each MLB park, by where it goes: the mean of the parks, how much they differ, and how gradual one park is by itself (its corners, walls, and Savant's error in feet).   SCR=.. python3 fences.py
import os,numpy as np,pandas as pd; S=os.environ['SCR']; d=pd.read_pickle(S+'/m/air.pkl'); d=d[(d.la>=20)&(d.la<=40)&(d.ev>=88)]; a=np.where(d.L,d.pull,-d.pull)
def half(x,y):
    G=np.column_stack([np.ones(len(x)),(x-380)/10]); t=np.array([-1.,1.])
    for _ in range(60): p=1/(1+np.exp(-np.clip(G@t,-30,30))); t=t+np.linalg.solve((G*(p*(1-p))[:,None]).T@G+np.diag([.01,.05]),G.T@(y-p)-np.array([0,.05*(t[1]-2)]))
    return 380-10*t[0]/t[1],10*4.39/t[1]
for u,v in((-45,-38),(-38,-30),(-30,-20),(-20,-8),(-8,8),(8,20),(20,30),(30,38),(38,45)):
    k=(a>=u)&(a<v); o=[half(g.dist.values,(g.k==4).values*1.) for h,g in d[k].groupby('home') if (g.k==4).sum()>=15]; z=np.array(o); w=half(d.dist.values[k],(d.k.values[k]==4)*1.)
    print('%4d to %3d (left to right field) | parks %d, half leave at %.0f, between parks %.1f, %.0f to %.0f | one park, 10 to 90 %%: %.0f ft | all parks together %.0f, %.0f ft'%(u,v,len(z),z[:,0].mean(),z[:,0].std(),z[:,0].min(),z[:,0].max(),np.median(z[:,1]),*w))
