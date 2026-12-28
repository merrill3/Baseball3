# 7b2f6c (574), 4: why MLB's third baseman makes so few outs toward the hole when he plays in: who's on, and how fast the batter is.   python3 -W ignore shallow.py ARM-3
from lib66 import *; from margin import add
m,g=add(mlbplays()),add(ourplays(ARM[0])); print(YR,'third baseman, 7.5 to 22.5 ft toward the hole, 90 mph up; outs of 100 (plays, weighted for MLB)')
g['out']=g.out.astype(float); m['out']=m.out.astype(float)
S=lambda d:d[(d.pos==5)&(d.ev>=90)&(d.feet>=7.5)&(d.feet<22.5)]; a,b=S(m),S(g)
def row(t,k):
    x,y=a[k(a)],b[k(b)]
    if len(x)<15 or not len(y): return
    p,q=100*wm(x.out,x.w),100*wm(y.out,y.w); T=lambda d:100*np.average(d.thru,weights=d.w); print('  %-52s MLB %3.0f (n %4d) ours %3.0f (n %5d), %+3.0f (%.0f) | through MLB %3.0f ours %3.0f'%(t,p,len(x),q,len(y),q-p,100*(.22/len(x))**.5,T(x),T(y)))
for n,k in (('nobody on',lambda d:d.b==0),('men on',lambda d:d.b!=0)):
    row(n,k)
    for lo,hi in ((80,110),(110,120),(120,130),(130,160)): row(n+', started %d to %d ft'%(lo,hi),lambda d:k(d)&(d.deep>=lo)&(d.deep<hi))
v=m.v.quantile([.33,.67]).values
for i,n in enumerate(('slow third','middle','fast third')):
    row('nobody on, batter: '+n,lambda d:(d.b==0)&d.v.notna()&(np.digitize(d.v,v)==i))
row('nobody on, vs R',lambda d:(d.b==0)&d.R); row('nobody on, vs L',lambda d:(d.b==0)&~d.R)
for r0,r1 in ((.2,.5),(.5,.8),(.8,1.1),(1.1,1.4)): row('nobody on, ball level with him at %.1f to %.1f s'%(r0,r1),lambda d:(d.b==0)&(d.tline>=r0)&(d.tline<r1))
