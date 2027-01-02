import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v34/selection/code")
from lib import *
d=load(); B=d.hi&d.ev88
x=d[B].dropna(subset=['ad','swing_path_tilt','attack_angle'])
print('bat direction outliers: |ad|>40: %d of %d; |climb|>40: %d; tilt <5 or >60: %d'%((x.ad.abs()>40).sum(),len(x),(x.attack_angle.abs()>40).sum(),((x.swing_path_tilt<5)|(x.swing_path_tilt>60)).sum()))
ok=(d.ad.abs()<=40)&(d.attack_angle.abs()<=40)&d.swing_path_tilt.between(5,60)
row(d,'8a. claim fit with swing outliers dropped',B&ok)
row(d,'8b. with bat direction, outliers dropped: tilt; ad',B&ok,cols=('attack_angle','swing_path_tilt','ad'),show=['swing_path_tilt','ad'])
print('8c. the pure-conditioning artifact if tilt only moved landing (2g: -6.3 deg per 10 deg) and carry followed the start direction: +0.63 x slope of carry on landing in the bin')
for a,b_ in SIDE:
    xx=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=['attack_angle','swing_path_tilt']); X=design(xx); bb,se,sec,e=ols(X,xx.hit_distance_sc.values.astype(float),xx.batter.values)
    print('  %4d/%-4d %+5.1f (%.1f)'%(a,b_,.628*bb[6],.628*sec[6]))
