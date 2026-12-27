# 7b2a: hits per 100 on low balls by where they are FIELDED (lowdir.py's rows are where ours left the bat, and ours turn 5 to 15 degrees after that), at the last arm's exit speeds.   python3 mid7.py NAME=F32,F32 ..
from lib7 import *
M=pd.read_pickle('/root/w/bip.pkl'); M=M[M.hc_x.notna()&M.launch_angle.notna()].copy(); M['h']=100.*M.events.isin(['single','double','triple','home_run']); M['la']=M.launch_angle+np.random.default_rng(1).uniform(-.5,.5,len(M)); M['ev']=M.launch_speed.astype(float); M=M.astype({'hc_x':float,'hc_y':float,'la':float}); M['p']=np.degrees(np.arctan2(M.hc_x-126,205-M.hc_y)); M['R']=M.stand=='R'; A={'MLB':M}
for a in sys.argv[1:]: t,x=a.split('='); o=ours(*x.split(',')); o=o[o.r==2].copy(); o['h']=100.*(o.hit>0); o['p']=np.where(o.R,-o.p,o.p); A[t]=o
E=[0,80,88,95,102,130]; L=[-40,-25,-10,-3,0,2,4,6,8,13]; D=[-60,-40,-32,-24,-16,-10,-4,4,10,16,24,32,40,60]
for d in A.values(): d['e']=pd.cut(d.ev,E,labels=False); d['l']=pd.cut(d.la,L,labels=False); d['c']=pd.cut(d.p,D,labels=False)
z=list(A.values())[-1]; w=z.groupby(['l','e']).size(); w=w/w.groupby(level=0).transform('sum'); f=lambda s,n:' '.join('%5.1f'%s.get(i,np.nan) for i in range(n))
R={}
for t,d in A.items(): s=d.groupby(['l','e','c']).size(); R[t]=(s/s.groupby(level=[0,1]).transform('sum'),d.groupby(['l','e','c']).h.mean(),d.groupby(['l','e']).h.mean())
print('launch from'.ljust(34)+' '.join('%5d'%x for x in L[:-1])); g=lambda q:(q*w).groupby(level=0).sum()
for t in A:
    print('%-34s'%t+f(g(R[t][2]),9))
    if t!='MLB': s,h,_=R['MLB']; s1,h1,_=R[t]; print('  the same, at MLB\'s directions'.ljust(34)+f(g((s*h1.reindex(s.index).fillna(0)).groupby(level=[0,1]).sum()),9)); print('  MLB at its directions'.ljust(34)+f(g((s1*h.reindex(s1.index).fillna(0)).groupby(level=[0,1]).sum()),9))
for a,b in ((-25,-3),(-3,0),(0,2),(2,6),(6,13)):
    print('\nlaunch %d to %d, 80+ mph: direction on the field (third-base side -), from '%(a,b),D[:-1])
    for t,d in A.items():
        q=d[(d.la>=a)&(d.la<b)&(d.ev>=80)]; W=z[(z.la>=a)&(z.la<b)&(z.ev>=80)].groupby('e').size(); W=W/W.sum(); s=q.groupby('c').size()/len(q)*100; h=q.groupby(['c','e']).h.mean().unstack(); h=(h*W).sum(axis=1)/(h.notna()*W).sum(axis=1); print('%-5s share '%t+f(s,13)+' | hits '+f(h,13))
