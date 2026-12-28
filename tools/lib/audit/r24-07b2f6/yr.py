# 7b2f6c (574), 4 and 5: MLB's own cells year against year, and where MLB's infielders start (feet from home, degrees; middle, and 10 to 90 of the degrees) by batter's side and year, beside ours: does 2026 differ, or do we?   python3 -W ignore yr.py ARM-3
import sys; from lib66 import *; import lib43; W0=np.random.default_rng; G_={}
for j in range(1,11):
    np.random.default_rng=lambda s=None:W0((s or 0)+1000*j); A=sav((2024,2025,2026))
    for y in ((2024,),(2025,),(2026,),(2024,2025)):
        for p in (5,6,4):
            for e in MPH: g,k=reach(A[A.y.isin(y)],p,e); G_.setdefault((y,p,e[0]),[]).append(g.where(k>=50).values)
np.random.default_rng=W0; m=lambda y,p,e:np.nanmean(np.array(G_[(y,p,e)]),0)
print('MLB outs of 100, 2026 less 2024-25, by feet from the spot',s4(F[:-1]+2.5))
for p in (5,6,4):
    for e in MPH: print('  %s %d up %s'%(PN[p],e[0],s4(m((2026,),p,e[0])-m((2024,2025),p,e[0]),'%+4.0f')))
A=pd.read_pickle('/root/w/oaa.pkl'); o=pd.concat([toss(ARM[0],(2024,2025,2026))])
print('where they start: feet 50, degrees 10 25 50 75 90')
for p,(x,y) in zip((5,6,4,3),(('x5','y5'),('x6','y6'),('x4','y4'),('x3','y3'))):
    for R in (True,False):
        for t,d,X,Y_ in [('MLB %d'%q,A[(A.y==q)&(A.pos==p)&((A.side=='R')==R)],None,None) for q in (2024,2025,2026)]+[('ours',o[o.R==R],x,y)]:
            a,b=(d.sx+7,d.sy-6.5) if X is None else (d[X],d[Y_]); q=np.degrees(np.arctan2(a,b)); print('  %s against %s %-8s n %6d ft %4.0f deg %s'%(PN[p],'LR'[R],t,len(d),np.hypot(a,b).median(),f5(q.quantile(P5),'%6.1f')))
