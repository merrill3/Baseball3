# 7b2g1 part 1.7: how much of his own lean: hitters' spread in direction and in pulled low balls, by the lever's size.   python3 -W ignore own46.py Q.json
from sim46 import *
d=prep(ours('r2','104 105')); m=real(); q=json.load(open(sys.argv[1]))
def pulled(x): 
    e=x[(x.la<10)&x.p.notna()]; e=e.assign(v=(e.p>15)*100.); g=e.groupby(['batter','y']).v.agg(['mean','size']); g=g[g['size']>=100]; v=g['mean']; return np.sqrt(max(0,v.var()-(v*(100-v)/g['size']).mean()))
f=lambda x:(pulled(x),*[split(S(x,R),'ad',('k',),least=100)[0] for R in (True,False)],split(x,'aa',('k',),least=100)[0])
def line(n,x): v=f(x); g=x.groupby(['batter','y']).agg(ad=('ad','mean'),aa=('aa','mean'),n=('ad','size')); g=g[g.n>=150]; print('%-10s pulled low balls %.1f | direction R %.2f L %.2f | climb %.2f | direction with climb, hitters %.2f'%(n,*v,np.corrcoef(g.ad,g.aa)[0,1]))
line('MLB',m)
for o in (0,1.,1.6,2.0,2.3,2.6): x=replay(d,{**q,'own':o}); line('own %.1f'%o,x[x.fair])
