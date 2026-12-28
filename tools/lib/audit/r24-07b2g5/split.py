# 7b2g5 part 2: of 100 touched, the fouls met flush (turn within 10: ours are nearly all the steer rule's), undercut, topped, and with nothing written; by depth and by height; and ours by which rule made them.   python -W ignore split.py
from s8 import *
M=mlbs(); M=M[M.c>0]; X=our8(seeds=(104,105,106,107)); X=X[X.c>0]
def row(d,i,b):
    u=(d.la-d.aa).values; f=(d.c==1).values; no=d.la.isna().values if not (d.yr<2000).all() else np.zeros(len(d),bool); return [T([100*(f&m&(i==j)).sum()/(i==j).sum() for j in range(len(b)+1)],'%.1f') for m in (np.abs(u)<=10,u>10,u<-10,no)]
for n,c,b in (('depth','front',[17,23,30,38,46]),('height','z',[1.5,1.9,2.4,2.9,3.4])):
    print('\nby %s %s: flush | undercut | topped | nothing written, fouls of 100 touched'%(n,b))
    for y in (2024,2025,2026): q=M[M.yr==y]; print('  MLB %d '%y,' | '.join(row(q,np.digitize(q[c],b),b)))
    i=np.digitize(X[c],b); print('  ours     ',' | '.join(row(X,i,b)))
    for l,k in (('glanced',1),('steered',2)): z=X.assign(c=np.where(X.r==k,1,2)); print('   %s'%l,' | '.join(row(z,i,b)[:3]))
print('\nfouls: exit speed 10 25 50 75 90, by depth'); [print('  %-9s'%l,' / '.join(T(q[(q.c==1)&(np.digitize(q.front,[17,23,30,38,46])==j)].ev.dropna().quantile([.1,.25,.5,.75,.9]).values,'%.0f') for j in range(6))) for l,q in [('MLB %d'%y,M[M.yr==y]) for y in (2024,2025,2026)]+[('ours',X)]]
print('\nwhat is missing among MLB\'s fouls (of 100, 2024 2025 2026)'); 
for n,c,b in (('height','z',[1.5,1.9,2.4,2.9,3.4]),('climb','aa',[-4,2,10,17,24]),('bat speed','bat',[60,65,70,75,80])): print('  by %s %s'%(n,b),' / '.join(T([100*q.ev[np.digitize(q[c],b)==j].isna().mean() for j in range(6)],'%.0f') for q in (M[(M.yr==y)&(M.c==1)] for y in (2024,2025,2026))))
