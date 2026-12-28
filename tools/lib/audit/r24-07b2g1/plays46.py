# 7b2g1 part 1.7: what the plays would do: homers, hits, doubles by our own played shares at the same launch, speed and direction; fouls and strikeouts by the touched balls' change; runs by weights.   python3 -W ignore plays46.py Q.json
from sim46 import *
SE='104 105 106 107'; d=prep(ours('r2',SE)); q=json.load(open(sys.argv[1])); f=d[d.fair]
def key(e): return (np.clip((e.la+50)//4,0,30)*10000+np.clip((e.ev-50)//5,0,13)*100+np.clip((e.p.abs()*0+e.p+45)//7.5,0,11)).astype(int).values
f=f.assign(q=key(f)); G=f.groupby('q'); n=G.size(); s={c:(f.hit==i).astype(float).groupby(f.q).mean() for c,i in (('1B',1),('2B',2),('3B',3),('HR',4))}
def tell(x): x=x[x.fair]; k=key(x); o={c:pd.Series(k).map(v).values for c,v in s.items()}; return len(x),{c:100*np.nanmean(v) for c,v in o.items()},100*np.nanmean((o['1B']+o['2B']+o['3B']+o['HR'])[(x.la<10).values])
b,a=[(lambda x:(len(x),(~x.fair).mean(),tell(x)))(replay(d,z)) for z in ({},q)]
print('fouls of touched %.4f to %.4f'%(b[1],a[1])); print('of 100 fair balls:',' | '.join('%s %.2f to %.2f (x %.3f)'%(c,b[2][1][c],a[2][1][c],a[2][1][c]/b[2][1][c]) for c in s),'| hits on low balls %.1f to %.1f'%(b[2][2],a[2][2]))
r=lambda o:.47*o['1B']+.78*o['2B']+1.05*o['3B']+1.40*o['HR']+.0; w=lambda o:r(o)-.27*(100-sum(o.values())); print('runs of 100 fair balls %+.2f; about %+.2f a team a game at 24.5 fair balls'%(w(a[2][1])-w(b[2][1]),(w(a[2][1])-w(b[2][1]))*.245))
