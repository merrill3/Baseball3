# Distance, ours less MLB (medians), by climb and direction, and by launch and direction, under fits.   python3 resid.py [NAME=FILE.json ..]
from lib7d import *
Y=eval(os.environ.get('Y','(2024,2025)')); d,N=mlb(Y,la=(12,60),ev=88); d=d[~d.home_team.eq('COL')&d.dist.notna()&(d.dist>120)].reset_index(drop=True); D=pd.cut(d.p,[-46,-30,-15,0,15,30,46],labels=False); T=lambda a:' '.join('%5.1f'%x for x in a)
for a in ['today=']+sys.argv[1:]:
    n,f=a.split('='); q=dict(Q0,**(json.load(open(f))[n] if f else {})); x=aim(d,q); o=fly(x,q,far=True,Z=draws(len(d),3)); e=pd.Series(np.where(d.out>0,o.r5,o.r)-d.dist); print(n)
    k=d.la.between(18,42)
    for nm,c,L in (('climb -20 3 7 11 15 20 40 (launch 18-42)',pd.cut(d.aa[k],[-20,3,7,11,15,20,40],labels=False),6),('launch 12 18 22 26 30 35 42 60',pd.cut(d.la,[12,18,22,26,30,35,42,60],labels=False),7),('speed 88 94 98 102 106 125 (launch 18-42)',pd.cut(d.ev[k],[88,94,98,102,106,125],labels=False),5)):
        g=e[c.index].groupby([c,D[c.index]]).agg(['median','size']); m=g['median'].where(g['size']>=60).unstack(); print(' ',nm); [print('     ',T(r)) for r in m.values]
