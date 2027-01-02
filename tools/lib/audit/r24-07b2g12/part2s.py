# 7b2g12 (755) part 2, slopes: the fair share of touched balls a mph of d.   python3 -I -B -W ignore part2s.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib755 import *
M,U=own(theirs(),lim=10),own(mine(),lim=10); H=lambda q:(q.kind==0)&(q.ins.abs()<=.558)&q.z.between(1.83,3.17)&(q.st<2)
for t,f in (('all',lambda q:q.kind>=0),('fastballs',lambda q:q.kind==0),('breaking',lambda q:q.kind==1),('off-speed',lambda q:q.kind==2),('the reader\'s cell',H)):
    print('==',t)
    for n,q in (('MLB',M),('ours',U)):
        q=q[f(q)&(q.res>0)&q.dep.notna()&q.ad.notna()].reset_index(drop=True); y=100.*(q.res==2).values; c=cell84(q); b=np.digitize(q.ad,DE5); b2=np.digitize(q.ad,np.arange(-40,41,5)); r=np.where((q.res==1)&q.la.isna(),np.nan,y); g=grid(q)
        for l,k,v in (('raw',c*0,y),('same depth',c,y),('depth, direction (5 bands)',c*5+b,y),('depth, direction (5 degrees)',c*20+b2,y),('same depth, unread fouls out',c,r),('same pitch (grid, count)',g,y),('same pitch and depth',g*14+dst(q),y)): print('  %-5s %-30s'%(n,l),f3(fe(q,v,k)))
