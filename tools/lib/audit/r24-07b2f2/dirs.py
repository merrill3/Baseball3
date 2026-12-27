# 7b2f2: doubles and triples of 100 hits an outfielder has, bases empty, every 4 degrees over the whole field, by launch and exit speed: MLB, ours, and the balls (no distances: a mark's distance isn't always the pick-up).   python3 -W ignore dirs.py LOW HIGH [YEARS]
from lib import *; Y=[int(y) for y in (sys.argv[3] if len(sys.argv)>3 else '2024,2025').split(',')]; E=np.arange(-46,47,4); s=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v)
D_={}
for k,n in (('low',sys.argv[1]),('high',sys.argv[2])): L=mlb(k); O=ours(n,L); O['y']=L.y.values[O.i.astype(int)]; O['w']=O.sp; L['w']=L.p; f=lambda d:d[d.y.isin(Y)&(d.b==0)&d.h.between(1,3)&(d.pos>=7)]; D_[k]=(f(L),f(O))
print('direction from             ',s(E[:-1]))
for k,a,b,u,v in (('low',-25,0,0,130),('low',0,7,0,130),('low',7,14.01,0,130),('low',-25,14.01,0,90),('low',-25,14.01,90,100),('low',-25,14.01,100,130),('high',14.01,20,0,130),('high',20,28,0,130),('high',28,46,0,130)):
    z=[]
    for d in D_[k]: q=d[(d.la>=a)&(d.la<b)&(d.ev>=u)&(d.ev<v)]; w=pd.cut(q.w,E,labels=False,right=False); g=(100.*(q.h>1)).groupby(w).agg(['mean','size']).reindex(range(len(E)-1)); z.append(g)
    print('launch %3.0f to %2.0f, %3d to %3d MLB '%(a,b,u,v)+s(z[0]['mean'])+'\n'+' '*27+'ours '+s(z[1]['mean'])+'\n'+' '*26+'balls '+s(z[0]['size'])+'\n'+' '*31+' '+s(z[1]['size']))
