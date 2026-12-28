# 7b2f6h (594), 5: are Savant's lost balls through the ones far from the men? A lost ball still has its direction: coverage (rows weighted up / balls in the pitch files) by feet from the rule's nearest start (short, second, third) to the ball's line, 85 up, through.   python3 -W ignore cover3.py [YEARS=2026]
from gone import *
i=pd.Series(np.arange(len(pd.read_pickle('/root/w/q.pkl'))),pd.read_pickle('/root/w/q.pkl').ab).groupby(level=0).first().reindex(x.index).values; S_=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16)[i]
print('=== 5'); z=np.array([np.abs(S_[:,4*k+1]*np.sin(np.radians(x.q.values-S_[:,4*k]))) for k in range(4)]); x['near']=z.min(0); h=x[(x.ev>=85)&x.thru]; s=x[(x.ev>=85)&~x.thru]
for n,h in (('through',h),('stopped',s)): print(' ',n,' | '.join('%d-%d ft n %d %.2f'%(a,b,len(t),t.nw.mean()) for a,b in zip((0,5,10,15,20,25,30),(5,10,15,20,25,30,60)) for t in [h[(h.near>=a)&(h.near<b)]] if len(t)>40))
h=x[(x.ev>=85)&x.thru]; print('  through by direction',' | '.join('%d %d %.2f'%(a,len(t),t.nw.mean()) for a in range(-45,45,6) for t in [h[(h.q>=a)&(h.q<a+6)]] if len(t)>40))
