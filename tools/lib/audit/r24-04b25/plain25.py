# The gate of 520d: hits on hard flies (95+ mph, 25 to 50 degrees) that stay in, MLB's eleven plain parks beside the same balls in a copy's field; and balls caught after they touched the wall.   SCR=.. python3 plain25.py BALLS NAME=TOSS.f32 ..
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *
P=['SD','SEA','LAD','NYM','WSH','STL','ATL','PHI','CIN','MIL','TEX']; b=balls(sys.argv[1]); b=b[b.home_team.isin(P)]; H=lambda d:d[(d.ev>=95)&d.la.between(25,50)]
def row(n,d,late=''): d=H(d); s=d[d.k<4]; print('%-8s homers %.3f | stay in %.4f (se %.4f) |'%(n,(d.k==4).mean(),s.k.gt(0).mean(),(s.k.gt(0).mean()*.92/len(s))**.5),' '.join('%d: %.3f'%(u,s[s.la.between(u,v,inclusive='left')].k.gt(0).mean()) for u,v in((25,30),(30,35),(35,40),(40,50.1))),'| 2B %.4f 3B %.4f'%((s.k==2).mean(),(s.k==3).mean()),late)
row('MLB',b)
for a in sys.argv[2:]: n,v=a.split('='); t=toss(v,b); t=t[t.i.isin(b.index)]; w=t[(t.caught==1)&(t.wt>0)&(t.t>t.wt+.005)]; row(n,t,'caught off the wall %d of %d'%(len(w),((t.wt>0)&(t.hr==0)).sum()))
