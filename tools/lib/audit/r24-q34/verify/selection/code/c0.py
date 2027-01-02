import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v34/selection/code")
from lib import *
d=load(); print('kept',len(d))
B=d.hi&d.ev88
row(d,'0. reproduce A2 (launch 30-45, 88 up): tilt coef, ols se; batter-clustered se; by year',B)
print('outcome mix by side (hr, caught, landed, other):')
for a,b_ in SIDE:
    x=d[B&(d.p>=a)&(d.p<b_)&d.swing_path_tilt.notna()&d.attack_angle.notna()]; print('  %4d/%-4d'%(a,b_),x.out3.value_counts().to_dict(),'events',x.events.value_counts().head(8).to_dict())
print('hit_distance_sc vs hc radius (ft, scale 2.495) by outcome, launch 30-45 88 up: mean diff, sd, corr, n')
for o in ('hr','caught','landed'):
    x=d[B&(d.out3==o)]; print('  %-7s %+6.1f sd %5.1f corr %.3f n %d | dist mean %.0f p5 %.0f p95 %.0f'%(o,(x.hit_distance_sc-x.hcr).mean(),(x.hit_distance_sc-x.hcr).std(),np.corrcoef(x.hit_distance_sc,x.hcr)[0,1],len(x),x.hit_distance_sc.mean(),x.hit_distance_sc.quantile(.05),x.hit_distance_sc.quantile(.95)))
for o in ('double','triple','single'):
    x=d[B&(d.events==o)]; print('  %-7s %+6.1f sd %5.1f corr %.3f n %d | dist mean %.0f'%(o,(x.hit_distance_sc-x.hcr).mean(),(x.hit_distance_sc-x.hcr).std(),np.corrcoef(x.hit_distance_sc,x.hcr)[0,1],len(x),x.hit_distance_sc.mean()))
