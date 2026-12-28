# 7b2g5 part 3: the turn (launch less climb, degrees) at which half the undercut, or the topped, balls are foul, by where the bat points and by depth; MLB each year, ours; and with fouls without a launch left out or put past the edge.   python -W ignore half.py
from s8 import *
M=mlbs(); X=our8(); X['foul']=X.c==1; r=np.random.default_rng(5)
def half(d,side,back=False):   # a two-word logit of foul on turn, rows with the turn on that side only
    d=d[d.c>0]; u=(d.la-d.aa).values.copy(); no=d.la.isna().values
    if back: u=np.where(no,np.where(r.random(len(d))<.5,-60,70),u)
    k=np.isfinite(u)&((u>5) if side>0 else (u<-5)); u=abs(u[k])/10; y=(d.c.values[k]==1)*1.
    if k.sum()<400: return np.nan
    A=np.column_stack([np.ones(len(u)),u]); b=np.zeros(2)
    for _ in range(30): p=1/(1+np.exp(-A@b)); W=p*(1-p)+1e-9; b=b+np.linalg.solve(A.T@(A*W[:,None])+1e-6*np.eye(2),A.T@(y-p))
    return -b[0]/b[1]*10 if b[1]>0.02 else np.nan
AB=[-21,-11,0,13,25]; DB=[17,23,30,38,46]
sets=[('MLB %d'%y,M[M.yr==y],0) for y in (2024,2025,2026)]+[('MLB 25 back',M[M.yr==2025],1),('ours',X,0),('ours odd',X[X.yr%2==1],0)]
for n,c,b in (('where the bat points (-21 -11 0 13 25, + pull)','ad',AB),('depth (17 23 30 38 46)','front',DB)):
    for s,t in ((1,'undercut'),(-1,'topped')): print('\n%s balls, turn at which half are foul, by %s'%(t,n)); [print('  %-12s'%l,T([half(q[np.digitize(q[c],b)==i],s,bk) for i in range(6)],'%.0f')) for l,q,bk in sets]
print('\nundercut, by direction inside a depth (bat -21..-5 | -5..8 | 8..25)')
for a,b in ((17,25),(25,33),(33,42)): [print('  depth %d-%d %-9s'%(a,b,l),T([half(q[q.front.between(a,b)&q.ad.between(lo,hi)],1,bk) for lo,hi in ((-21,-5),(-5,8),(8,25))],'%.0f')) for l,q,bk in sets if l!='ours odd']
print('\nflush balls (turn -10 to 10), foul of 100 by depth; ours glanced'); [print('  %-12s'%l,T([100*(q.c[(np.digitize(q.front,DB)==i)&((q.la-q.aa).abs()<=10)]==1).sum()/(q.c[(np.digitize(q.front,DB)==i)&((q.la-q.aa).abs()<=10)]>0).sum() for i in range(6)],'%.0f')) for l,q,bk in sets if bk==0]
q=X[(X.la-X.aa).abs()<=10]; print('  glanced     ',T([100*(q.r[np.digitize(q.front,DB)==i]==1).mean() for i in range(6)],'%.0f'))
