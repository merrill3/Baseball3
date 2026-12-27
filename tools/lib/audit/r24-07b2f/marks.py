# 7b2f, 1.2: is an out's direction written where the ball was, or where the fielder stood? Savant's tracked pick-up point (oaa.pkl, on a 15 ft grid, spread over its cell) beside the direction written in the search files, by who had it; and the bat's own direction.   python3 -W ignore marks.py
from lib import *; r=np.random.default_rng(1); a=pd.read_pickle('/root/w/oaa.pkl'); a=a[a.y<2026].copy(); a['p']=np.degrees(np.arctan2(a.ix+r.uniform(-7.5,7.5,len(a)),a.iy+r.uniform(-7.5,7.5,len(a)))); b=pd.read_pickle('/root/w/b.pkl'); b=b[(b.y<2026)&(b.la<14)&(b.home_team!='x')]
E=np.arange(-51,52,3.); s=lambda v:' '.join('%4.1f'%x for x in v)
for R in 'RL':
    for pos,n in ((5,'3B'),(6,'SS'),(4,'2B'),(3,'1B')):
        x=a[(a.side==R)&(a.pos==pos)&(a.out==1)&(a.ev>=75)&(np.hypot(a.ix,a.iy)<200)&(a.way!='Back')]; q=b[(b.stand==R)&(b.pos==pos)&b.out&(b.ev>=75)&(b.la<10)]
        k=(E[:-1]>=x.p.quantile(.01)-6)&(E[:-1]<x.p.quantile(.99)+3); h=lambda v:100*np.histogram(v,E)[0][k]/len(v); print('%s %s outs, 75+ mph: tracked mean %.1f sd %.1f (%d), written %.1f sd %.1f (%d) | from'%(R,n,x.p.mean(),x.p.std(),len(x),q.p.mean(),q.p.std(),len(q)),s(E[:-1][k])); print('    tracked',s(h(x.p)),'\n    written',s(h(q.p)))
# the bat: attack direction told from the hits, then outs and hits with the same written direction
q=b[b.attack_direction.notna()&b.intercept_ball_minus_batter_pos_y_inches.notna()&(b.ev>=80)&b.la.between(-15,13)].copy(); sg=np.where(q.R,1,-1); q['pp']=q.p*sg; q['ad']=q.attack_direction*sg; q['px']=q.plate_x*sg; q['iy']=q.intercept_ball_minus_batter_pos_y_inches
X=lambda d:np.column_stack([np.ones(len(d)),d.ad,d.px,d.la,d.iy,d.release_speed,d.ad*d.ad,d.ad*d.px]); q=q[np.isfinite(X(q)).all(1)]; h=q; c=np.linalg.lstsq(X(h),h.pp,rcond=None)[0]; q['t']=X(q)@c
print('\nthe bat says (degrees, + away from the pull side) for balls written at each direction: outs | hits, right-handers then left-handers'); 
for R in (True,False):
    d=q[q.R==R]; g=d.groupby([pd.cut(d.pp,np.arange(-48,49,3)),d.h>0],observed=False).t.agg(['mean','size']).unstack(); print(g.round(1).head(14).to_string())
