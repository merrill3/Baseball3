# 7b2f (543): infield hits (a hit an infielder has), and what gets by, of 1,000 low balls, by exit speed, position and feet to the side.   python3 -W ignore beat.py NAME .. [YEARS=2026]
from lib43 import *
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); E=np.array([0,50,60,70,80,90,98,130.]); G=np.array([-90,-25,-15,-5,5,15,25,90.])
def rows(n,d,A=None):
    N=len(d); h=(d.hit>0)&(d.pos<7); e=np.digitize(d.ev,E)-1; print('%-6s infield hits by speed <50 50 60 70 80 90 98 | '%n+' '.join('%5.1f'%(1e3*(h&(e==k)).sum()/N) for k in range(7))+' | balls '+' '.join('%4.0f'%(1e3*(e==k).sum()/N) for k in range(7))); print('       ... of 100 such balls (all but through)    '+' '.join('%5.1f'%(1e2*(h&(e==k)).sum()/max(1,((d.pos<7)&(e==k)).sum())) for k in range(7))+' | by P C 1B 2B 3B SS '+' '.join('%5.1f'%(1e3*(h&(d.pos==p)).sum()/N) for p in range(1,7)))
def ft(n,a):
    a=a[a.pos.between(3,6)]; g=np.digitize(a.feet,G)-1
    for lo,hi in ((0,60),(60,70),(70,80),(80,90),(90,130)):
        s=(a.ev>=lo)&(a.ev<hi); print('        balls of 1,000 '+' '.join(' |%s '%PO[p-1]+' '.join('%3.0f'%(1e3*(s&(a.pos==p)&(g==k)).sum()/len(a)) for k in range(7)) for p in (5,6,4,3))); print('  %-5s %3d-%3d'%(n,lo,hi)+' '.join(' |%s '%PO[p-1]+' '.join('%3.0f'%(1e2*((a.hit>0)&~a.thru)[s&(a.pos==p)&(g==k)].mean()) if (s&(a.pos==p)&(g==k)).sum()>=40 else '  .' for k in range(7)) for p in (5,6,4,3)))
PO=['P','C','1B','2B','3B','SS','LF','CF','RF']
m,A=real(Y),sav(Y); rows('MLB',m); D_={n:toss(n,Y) for n in sys.argv[1:] if n[:6]!='YEARS='}
for n,d in D_.items(): rows(n,d)
print('hits he has, of 100 asked, by feet from the spot (toward third first: under -25, -15, -5, 5, 15, 25, over)')
try:
    j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y.isin(Y)&(j.launch_angle<10)].reset_index(drop=True); j['ev']=j.mph; j['la']=j.launch_angle; j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=(j.hit==1)&(j.hit_location>=7)
    ft('MLB',j)
    for n,d in D_.items(): ft(n,asked(d))
except Exception as e: print('feet:',repr(e),list(A.columns))
