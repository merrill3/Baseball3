# 7b2h7, 2: 606's gates.py (515, 512, 537's spread, 545's center and shape) with the candidate in place of g4's ball; and the rows the level must not be asked to mend, before and after.   python3 -W ignore shape.py
from lib7 import *; from cand import CAND
s=open(HERE+'/gates.py').read().replace("from lib6 import *","").replace("('g',{})","('g',CAND)").replace("'/gates.pkl'","'/gates7.pkl'"); exec(s,dict(globals()))
from lib7 import D,wD,S,wS
o={'before':fl(),'after':fl(CAND)}; m=D.y!=2025; rows={'high pulled (30 to 50, pull 30 up, 95 up)':(D.la0.between(30,50)&(D.p>=30)&(D.ev0>=95)),'high to center (35 to 50, within 15, 95 up)':(D.la0.between(35,50)&(D.p.abs()<15)&(D.ev0>=95)),'hardest high (40 to 60, 100 up)':(D.la0.between(40,60)&(D.ev0>=100)),'other line (20 to 40, past 30)':(D.la0.between(20,39)&(D.p<-30))}
print('\nrows not to be mended, median feet less MLB\'s: 2024, 2026, 2025, all; balls'); [print('  %-46s %-6s'%(n,k),T([((a.r-D.dist)[q&(D.y==y if y else D.y>0)]).median() for y in (2024,2026,2025,0)],'%+5.1f'),int(q.sum())) for n,q in rows.items() for k,(a,b) in o.items()]
wd=lambda r,q:np.subtract(*np.nanpercentile((r-Y7)[q],[90,10])); Y7=fly(D.assign(la=D.la0,ev=D.ev0,spinZ=0.,cutZ=0.,dragZ=0.,airZ=0.),'y7',parks=1).r
print('\nspread at like launch and speed (90 to 104 mph), 10 25 50 75 90 of feet round the row\'s own middle, by launch'); 
for a,b in ((15,20),(20,25),(25,30),(30,35),(35,40),(40,50)):
    q=(D.la0>=a)&(D.la0<b)&D.ev0.between(90,104)&(D.p.abs()<40); z=lambda r:(lambda x:np.nanpercentile(x,[10,25,50,75,90])-np.nanmedian(x))((r-Y7)[q]); print('  %d-%d MLB'%(a,b),T(z(D.dist),'%+5.0f'),'| before',T(z(o['before'][0].r),'%+5.0f'),'| after',T(z(o['after'][0].r),'%+5.0f'))
