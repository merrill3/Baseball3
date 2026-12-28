# 7b2r4c (570): the clocks added up: from the ball in the glove to its leaving the hand, and to the tag less the flight; what the game has (XF, gather or turn, .05), what the fit adds. 10 50 90 of the plays.   python3 -W ignore sums70.py
from ex70 import *
for k,n in (('f3h','a fly, home'),('f2t','a fly, third'),('s2h','a hit, home (two out)'),('s13','a hit, third (two out)')):
    x=QF[(QF.kind==k)&((QF.la<=50) if k[0]=='f' else (QF.outs==2))]; r=np.clip((x.ang.values-30)/90,0,1); xf=x.who.map(XF).values; hm=TO[k]==4; ours=xf+.05+np.where(k=='f2t',0,.5*r); fit_=xf+.05+.35*r+(.43 if hm else .10)+(.35 if k[0]!='f' else 0)
    print('%-24s share of a full turn %s | ours, glove to hand %s | what the plays say, glove to hand and anything more at the base %s | the fit adds %+.2f in the middle'%(n,pc(r,x.w,(10,50,90)),pc(ours,x.w,(10,50,90)),pc(fit_,x.w,(10,50,90)),np.average(fit_-ours,weights=x.w)))
