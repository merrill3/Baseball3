import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
from scipy.optimize import minimize; from scipy.stats import norm
m,info=mlb(); o=ours(); pk=pd.read_pickle(W+'/o749.pkl'); o['evp']=pk.ev.values; o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la)
PC=[10,25,50,75,90]
def dist(x): x=np.asarray(x,float); x=x[~np.isnan(x)]; return 'n %6d mean %5.1f SD %4.1f | %s'%(len(x),x.mean(),x.std(),T(np.percentile(x,PC)))
def bdist(x,c,mlb_,B=200): # errors on mean and SD: cluster bootstrap by batter (MLB) or seasons' spread (ours)
    x=np.asarray(x,float); c=np.asarray(c)
    if mlb_:
        u,i=np.unique(c,return_inverse=True); n=np.bincount(i); s1=np.bincount(i,x); s2=np.bincount(i,x*x); r=np.random.default_rng(1); M=[];S=[]
        for _ in range(B): w=np.bincount(r.integers(0,len(u),len(u)),minlength=len(u)); N=(w*n).sum(); mu=(w*s1).sum()/N; M.append(mu); S.append(np.sqrt((w*s2).sum()/N-mu*mu))
        return np.std(M),np.std(S)
    g=pd.DataFrame(dict(x=x,c=c)).groupby('c').x; return g.mean().std(ddof=1)/2,g.std().std(ddof=1)/2
print('--- the bat\'s direction (pull +): distribution. percentiles 10 25 50 75 90; errors on mean, SD')
ma=m[m.ad.notna()]
sets=[('MLB all touched',ma,True),('MLB fair',ma[ma.fair],True),('MLB foul',ma[~ma.fair],True),('MLB hard air',ma[(ma.ev>=95)&(ma.la>=25)],True),('MLB hard air fair',ma[(ma.ev>=95)&(ma.la>=25)&ma.fair],True),
 ('ours all touched',o,False),('ours unglanced',o[o.route>=3],False),('ours fair(6)',o[o.route==6],False),('ours line fouls(3,4,5,7)',o[o.route.isin([3,4,5,7])],False),('ours glanced',o[o.route<=2],False),
 ('ours hard air, paid, all',o[(o.evp>=95)&(o.lar>=25)],False),('ours hard air unglanced',o[(o.ev>=95)&(o.lar>=25)&(o.route>=3)],False),('ours hard air fair',o[(o.ev>=95)&(o.lar>=25)&(o.route==6)],False),('ours hard air glanced paid',o[(o.evp>=95)&(o.lar>=25)&(o.route<=2)],False)]
for nm,q,ml in sets: e=bdist(q.ad,q.who if ml else q.y,ml); print(' %-28s'%nm,dist(q.ad),'| err mean %.2f SD %.2f'%e)
# by hand
for R in (True,False):
    print(' R=%s MLB hard air'%R,dist(ma.ad[(ma.ev>=95)&(ma.la>=25)&(ma.R==R)]),'| ours unglanced',dist(o.ad[(o.ev>=95)&(o.lar>=25)&(o.route>=3)&(o.R==R)]))
# the other covariates among hard air unglanced
for c in ('ins','z','mph','dep','aa','bs'):
    a=ma[(ma.ev>=95)&(ma.la>=25)]; b=o[(o.ev>=95)&(o.lar>=25)&(o.route>=3)]; print(' hard air %-4s MLB'%c,dist(a[c]),'| ours unglanced',dist(b[c]))
a=ma[(ma.ev>=95)&(ma.la>=25)]; b=o[(o.ev>=95)&(o.lar>=25)&(o.route>=3)]; print(' u=la-aa MLB',dist(a.la-a.aa),'| ours',dist(b.lar-b.aa))
