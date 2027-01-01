# 7b2g4a (728), parts 4 and 6: topped balls by the bat's direction; hitters' own pull shares on grounders.   python3 -I -W ignore part46.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib728 import *
ok=lambda d:d[~d.high&d.ad.notna()&d.la.notna()&(d.bs>=50)].copy()
S=[('MLB',ok(mlb())),('ours',ok(ours())),('ours, camera',ok(ours(err=1))),('ours, camera, fouls in',ok(ours(True,1)))]
print("4. balls of 100 launched under a line, by fifths of the bat's own direction (opposite way .. pull)")
for R in (True,False):
    for line in (-10,0):
        for t,d in S:
            d=d[d.R==R]; g=np.searchsorted(np.percentile(d.ad,[20,40,60,80]),d.ad.values); x=(d.la<line).values*1.; y=d.y.values
            v=[share(x[g==i],y[g==i]) for i in range(5)]; f=[x[(g==4)&(y==k)].mean()-x[(g==0)&(y==k)].mean() for k in np.unique(y)]
            print('  %-5s under %3d %-23s'%('right' if R else 'left',line,t),' '.join('%5.1f'%a for a,_ in v),'| top less bottom %+.1f (%.1f)'%(100*np.mean(f),max(100*np.std(f,ddof=1)/np.sqrt(len(f)),np.hypot(v[0][1],v[4][1]))),'| middles of fifths',' '.join('%.0f'%d.ad.values[g==i].mean() for i in range(5)))
print("   launch less the bat's climb (the turn), middle of each fifth, both sides together")
for t,d in S: d=d[d.aa.notna()]; g=np.searchsorted(np.percentile(d.ad,[20,40,60,80]),d.ad.values); print('  %-24s'%t,' '.join('%+.1f'%np.median((d.la-d.aa).values[g==i]) for i in range(5)),'| climb',' '.join('%+.1f'%np.median(d.aa.values[g==i]) for i in range(5)))
print("\n6. hitters with 100 or more grounders (launch under 10) in a season: share to pull, of 100")
def spread(d,line,ev=None):
    d=d[~d.high&d.la.notna()&d.p.notna()&(d.la<10)].copy(); d['x']=(d.p>line)*1.; out=[]
    for y,q in d.groupby('y'):
        h=q.groupby(['who','R']).x.agg(['mean','size']); h=h[h['size']>=100]; p=h['mean']; L=[*np.percentile(p,[10,50,90])*100,p.std()*100,100*np.sqrt(max(0,p.var()-(p*(1-p)/(h['size']-1)).mean())),len(h),h['size'].mean()]; out.append(L)
    a=np.array(out); return a.mean(0),a.std(0,ddof=1)/np.sqrt(len(a)),np.mean([v[2]-v[0] for v in a]),np.std([v[2]-v[0] for v in a],ddof=1)/np.sqrt(len(a))
M,O=mlb(),ours()
for line in (15,0):
    for R in (None,True,False):
        for t,d in (('MLB',M),('ours',O)): a,e,w,we=spread(d if R is None else d[d.R==R],line); print('  past %2d %-5s %-4s 10 50 90: %.1f %.1f %.1f | 10th to 90th %.1f (%.1f) | sd %.2f (%.2f), luck off %.2f (%.2f) | hitters a season %.0f, balls each %.0f'%(line,{None:'both',True:'right',False:'left'}[R],t,a[0],a[1],a[2],w,we,a[3],e[3],a[4],e[4],a[5],a[6]))
