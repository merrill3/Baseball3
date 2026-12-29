# 7b2h9 part 2: how a ball is taken in the arms with luck and keep: feet of outs, and hits of 100, beside MLB (tracked places), 1B 2B 3B SS.   python3 -I -W ignore pick9.py ARM ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *
m=real(); m=m[m.trk]; S={'MLB':m}
for a in sys.argv[1:]: S[a]=toss(a)
for n,d in S.items():
    d=d[d.pos.between(3,6)&(d.hit==0)&(d.err==0)&(d.la<10)&(d.ev>=30)]; r=np.hypot(d.x,d.yy); print('%-6s feet of outs 10 25 50 75 90:'%n,' | '.join('%s %s'%(PN[p],pc(r[d.pos==p])) for p in (5,6,4,3)),'| 80 mph up, all four',pc(r[d.ev>=80]),'| under 70',pc(r[d.ev<70]))
