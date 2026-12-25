# (506d) Where the outfielders stand, read from where balls die: hit rate by 3 degrees of direction on balls that fly to an outfielder's depth.   SCR=.. python3 valley15.py ARM:FROM-TO ..
from lib15 import *
K=np.array([0]*8+[1,2,3,4]); m=mlb([2024,2025,2026]); m=m[m.la.notna()&m.ev.notna()&(m.pull.abs()<=48)]; ev={'single':1,'double':2,'triple':3,'home_run':4}; L=m.stand=='L'
F=lambda pull,left:np.where(left,-pull,pull)   # + is left field here
D={'MLB':(m.ev.values,m.la.values,F(m.pull.values,L.values),m.events.map(ev).fillna(0).values,L.values)}
for a in sys.argv[1:]: n,s=a.split(':'); x,y=map(int,s.split('-')); q=np.concatenate([np.fromfile(f'{S}/pit/{n}-{i}.bip','<f4').reshape(-1,17) for i in range(x,y+1)]); lf=q[:,4]>0; p=np.where(lf,q[:,2],-q[:,2]); D[n]=(q[:,0],q[:,1],F(p,lf),K[q[:,5].astype(int)],lf)
B=np.arange(-46.5,47,3)
for t,a,b,c,d in (('liners 14-20 deg, 88-100 mph',14,20,88,100),('flies 24-32 deg, 85-95 mph',24,32,85,95)):
    print(t,': hits in 1,000 (homers out) by 3 degrees, + is left field'); print('%-14s'%'',' '.join('%4d'%(x+1.5) for x in B[:-1]))
    for w,z in (('left-handed',True),('right-handed',False)):
        for n,(e,l,f,k,lf) in D.items():
            g=(l>=a)&(l<b)&(e>=c)&(e<d)&(k<4)&(lf==z); i=np.digitize(f[g],B)-1; h=k[g]>0; r=np.array([1000*h[i==j].mean() if (i==j).sum()>30 else np.nan for j in range(len(B)-1)]); x=B[:-1]+1.5
            v=[]
            for lo,hi in((12,43),(-13,13),(-43,-12)):
                q=(x>lo)&(x<hi)&~np.isnan(r); w8=np.maximum(0,np.nanmax(r[q])*.75-r[q]) if t[0]=='l' else np.maximum(0,np.nanmedian(r[q])-r[q]); v.append((w8*x[q]).sum()/max(w8.sum(),1e-9))
            print('%-8s%-6s'%(w[:5],n),' '.join('%4.0f'%y for y in r),'| centres LF %.1f CF %.1f RF %.1f'%tuple(v))
