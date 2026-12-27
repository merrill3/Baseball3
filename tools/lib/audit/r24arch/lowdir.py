# Is the low-ball gap one of direction? MLB's hits at our directions, and ours at MLB's, by launch (state.md 534).   python3 -I lowdir.py LOWBIP.pkl OURS.tsv ..
import pandas as pd,numpy as np,sys
d=pd.read_pickle(sys.argv[1]); d=d[d.hc_x.notna()&d.launch_angle.between(-40,20)].copy(); d['h']=100.*d.events.isin(['single','double','triple','home_run']); d['la']=d.launch_angle+np.random.default_rng(1).uniform(-.5,.5,len(d)); d['ev']=d.launch_speed
d['dir']=np.degrees(np.arctan2(d.hc_x.astype(float)-125.42,198.27-d.hc_y.astype(float)))*np.where(d.stand=='R',-1,1)
o=pd.concat([pd.read_csv(f,sep='\t',names=['la','ev','dir','res','fl','on']) for f in sys.argv[2:]]); o=o[o.res.notna()].copy(); o['h']=100.*o.res.isin(['1B','2B','3B','HR'])
L=[-40,-25,-15,-10,-6,-3,0,2,4,6,8,10,13,20]; E=[0,80,88,95,102,125]; R=[-90,-36,-28,-20,-12,-4,4,12,20,28,36,90]
for D in (d,o): D['l']=pd.cut(D.la,L,labels=False); D['e']=pd.cut(D.ev,E,labels=False); D['r']=pd.cut(D.dir,R,labels=False)
print('launch from             '+' '.join('%5d'%x for x in L[:-1]))
W=o.groupby(['l','e']).size(); w=W/W.groupby(level=0).transform('sum')
def rate(D,mix=None):
    if mix is None: q=D.groupby(['l','e']).h.mean()
    else:
        s=mix.groupby(['l','e','r']).size(); s=s/s.groupby(level=[0,1]).transform('sum'); h=D.groupby(['l','e','r']).h.mean(); f=D.groupby(['l','e']).h.mean(); h=h.reindex(s.index); h=h.fillna(pd.Series(f.reindex(s.index.droplevel(2)).values,s.index)); q=(s*h).groupby(level=[0,1]).sum()
    return (q*w).groupby(level=0).sum()
p=lambda n,s:print('%-24s'%n+' '.join('%5.1f'%x for x in s))
p('MLB',rate(d)); p('ours',rate(o)); p('MLB at our directions',rate(d,o)); p('ours at MLB directions',rate(o,d)); p('gap now',rate(o)-rate(d)); p('gap, same directions',rate(o,d)-rate(d))
print('\nshares by direction (opposite - to pulled +), edges',R[1:-1])
for a,b in ((-15,-6),(-6,0),(0,3),(3,7),(7,12)):
    for n,D in (('MLB',d),('ours',o)): q=D[D.la.between(a,b)&D.ev.ge(80)]; s=q.groupby('r').size()/len(q)*100; h=q.groupby('r').h.mean(); print('%3d..%-3d %-4s share '%(a,b,n)+' '.join('%4.0f'%s.get(i,0) for i in range(11))+' | hits '+' '.join('%4.0f'%h.get(i,np.nan) for i in range(11)))
