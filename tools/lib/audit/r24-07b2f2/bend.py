# 7b2f2: tail.py's reading beside ours: by direction at the infield (MLB: Savant's tracked cell; ours: at 130 ft), low hits an outfielder has: how far it is written to the side of that, and doubles up of 100; by launch; then by how far out it is written.   python3 -W ignore bend.py NAME
from lib import *; L=mlb(); O=ours(sys.argv[1],L); J=pd.read_pickle('/root/w/join.pkl'); J=J[J.hit&(J.hit_location>=7)&(J.launch_angle<14)]; J=J.assign(g=J.p-J.q,la=J.launch_angle,R=J.side=='R',far=J.far); J=J[J.g.abs()<25]; r=np.random.default_rng(2)
O=O[(O.h>0)&(O.pos>=7)].copy(); O['g']=O.sp-O.q; O['far']=np.hypot(O.x,O.y_); E=np.arange(-48,49,6); s=lambda v,k='%5.1f':' '.join(k%x if x==x else '    .' for x in v)
for R in (True,False):
    for a,b in ((-25,14),(-25,0),(0,7),(7,14)):
        print('\n%s-handed, launch %d to %d, at the infield from   '%('Right' if R else 'Left',a,b)+s(E[:-1],'%5d'))
        for nm,d in (('MLB',J),('ours',O)): d=d[(d.R==R)&(d.la>=a)&(d.la<b)]; w=pd.cut(d.q,E,labels=False); g=d.groupby(w); n=g.size().reindex(range(16)); k=n>=12; print('%-5s bend %s\n      doubles %s\n      balls   %s'%(nm,s(g.g.median().reindex(range(16)).where(k)),s(g.h.apply(lambda x:100*(x>1).mean()).reindex(range(16)).where(k),'%5.0f'),s(n,'%5.0f')))
print('\nbend by feet out where written (150 190 230 270 310 up), |direction at the infield| 12 to 40, + toward the nearer line')
for nm,d in (('MLB',J),('ours',O)): d=d[d.q.abs().between(12,40)]; print('%-5s'%nm,s((d.g*np.sign(d.q)).groupby(pd.cut(d.far,[150,190,230,270,310,400])).median()))
