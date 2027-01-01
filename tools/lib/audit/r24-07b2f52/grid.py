# 7b2f52: are MLB's starts and ours on the same squares?
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib52 import *
m=M(); k=m.trk&(m.pos==m.man)&m.sx.notna(); o=O('t16f'); q=o.man.between(3,6)
for n,v in (('sx',m.sx[k]-7),('sy',m.sy[k]+6.5),('tx',m.tx[k]-7),('ty',m.ty[k]+6.5),('our sx',o.sx[q]-7),('our sy',o.sy[q]+6.5)): u=np.sort(v.unique()); print(n,'distinct',len(u),'steps',np.unique(np.round(np.diff(u),1))[:5],'nan',int(v.isna().sum()))
a=key2(m[k].assign(st=state(m[k]))); b=key2(o[q].assign(st=state(o[q])))
for p,n in MEN[:4]: A_,B_=a[a//10000000==p],b[b//10000000==p]; print(n,'MLB starts in cells we have: %.2f of 1'%A_.isin(B_.unique()).mean(),'| cells',A_.nunique(),B_.nunique(),'| start feet 10 50 90',pct(np.hypot(m.sx,m.sy)[k&(m.man==p)],f='%.0f'),'ours',pct(np.hypot(o.sx,o.sy)[q&(o.man==p)],f='%.0f'),'| bearing',pct(dg(m.sx,m.sy)[k&(m.man==p)],f='%.0f'),'ours',pct(dg(o.sx,o.sy)[q&(o.man==p)],f='%.0f'))
