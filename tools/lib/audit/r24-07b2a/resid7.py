# 7b2a: where a fitted rule (map7.json) still differs from MLB's 2026 balls of a kind.   python3 resid7.py LAW.json PART [KIND 0..2]
import map7; from map7 import *; j=json.load(open(sys.argv[1]))[sys.argv[2]]; X,K=j; kd=KIND[int((sys.argv+['0'])[3])]; te=m[(m.y==2026)&(m.la>=kd[1])&(m.la<kd[2])]; E=data(te); C=np.asarray(cells(X,J.array(K),E)); f=te.fair.values; kp=np.asarray(E['kept']); L=~te.R.values
def row(n,i): h=H(te.p[i&f]); print('%-22s n%6d fair %.2f %.2f MLB '%(n,i.sum(),f[i].mean(),C[i].sum()/i.sum()),' '.join('%4.1f'%x for x in h/h.sum()*100),'\n%46s rule'%('wrong %.1f'%tv(C[i].sum(0),h)),' '.join('%4.1f'%x for x in C[i].sum(0)/C[i].sum()*100))
row('left',L); row('right',~L)
for a,b in ((-20,-10),(-10,0),(0,10),(10,20)):
    v=te.ad.values
    for n,s in (('left',L),('right',~L)): row('bat %d..%d %s'%(a,b,n),(v>=a)&(v<b)&s)
for n,v,e in (('speed lost',kp*100,(0,10,20,30,45,71)),('turn',te.u.values,(-90,-50,-30,-20,-10,0,20))):
    for a,b in zip(e,e[1:]): row('%s %g..%g'%(n,a,b),(v>=a)&(v<b))
