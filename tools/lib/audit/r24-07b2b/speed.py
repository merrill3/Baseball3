# 7b2b: fair and foul balls by launch and speed: MLB 2026 beside a fitted rule.   python3 speed.py FILE.json [KEY]
from paper import *; EV=np.array([0,60,65,70,75,80,85,90,95,100,130.]); LB=[-91,-25,-10,10,25,50,70,91]
def tab(l,e,w): h=np.histogram2d(l,e,[LB,EV],weights=w)[0]; return h
qb,sb=load([2026],8000,2); B=prep(sb); f=qb.fair.values; o=qb.la.notna().values&qb.ev.notna().values
for a in sys.argv[1:]:
    p=json.load(open(a)); p=list(p.values())[-1]; F,L,G=map(np.asarray,parts(p,B)); g=np.asarray(B['gl']).ravel(); eg=np.asarray(B['eg']).ravel(); m1=np.asarray(miss(p,B['fl'])); m2=np.asarray(miss(p,B['gl'])); fl=np.asarray(B['fl']).ravel(); e=np.asarray(B['e']).ravel(); print(a)
    for n,m,r in (('fair',tab(qb.la[f&o],qb.ev[f&o],None)/len(qb)*100,tab(fl,e,F.ravel())/len(sb)*100),('foul',tab(qb.la[~f&o],qb.ev[~f&o],None)/len(qb)*100,(tab(fl,e,(L*(1-m1)).ravel())+tab(g,eg,(G*(1-m2)).ravel()))/len(sb)*100)):
        for i in range(7): print('%s %4d..%3d  all %5.1f / %5.1f | %% at speed from 0 60 65 .. 100: MLB '%(n,LB[i],LB[i+1],m[i].sum(),r[i].sum())+' '.join('%4.0f'%x for x in m[i]/m[i].sum()*100)+' | rule '+' '.join('%4.0f'%x for x in r[i]/r[i].sum()*100))
