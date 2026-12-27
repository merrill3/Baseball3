# 7b2f2b: small tables: where low balls come down, MLB's (hit_distance_sc) and ours; the throw to second from our plain pick-up; how the marks sit (541's marks.txt has the shares).   python3 -W ignore small.py
from lib import *; L=pd.read_pickle('/root/w/hl.pkl'); L['o']=np.fromfile('/root/w/t/land.f32','f4'); q=[.05,.2,.5,.8,.95]; s=lambda v:' '.join('%4.0f'%x for x in v)
print('first landing, feet: MLB 5 20 50 80 95 % | ours | balls, by launch and exit speed')
for a,b in ((-10,-4),(-4,0),(0,4),(4,8),(8,11),(11,14)):
    for u,w in ((80,95),(95,115)): d=L[L.la.between(a,b)&L.ev.between(u,w)&L.hit_distance_sc.notna()]; print('%3d to %3d, %d to %d: %s | %s | %d'%(a,b,u,w,s(d.hit_distance_sc.quantile(q)),s(d.o.quantile(q)),len(d)))
D=load(); D=D[D.b==0]
for n,k in (('lines',D.a>=38),('gaps',D.a.between(10,24))): print(n,'throw to second, feet, 5 20 50 80 95 %:',s(D[k].d2.quantile(q)),'| to third',s(np.hypot(D[k].x+63.64,D[k].yy-63.64).quantile(q)),'| to home',s(D[k].far0.quantile(q)))
