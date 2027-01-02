import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v34/selection/code")
from lib import *
import lib
d=load(); B=d.hi&d.ev88
print('CHECK 2. landing-direction conditioning (launch 30-45, 88 up)')
row(d,'2a. cubic in direction inside each bin, with direction x speed and x launch',B,pfine=3)
print('2b. 5-degree bins (linear direction inside each)')
S0=lib.SIDE
lib.SIDE=[(a,a+5+(0.01 if a==40 else 0)) for a in range(-45,45,5)]
row(d,'2b.',B,minn=300)
lib.SIDE=[(-45,-40),(-40,-30),(-30,-15),(-15,0),(0,15),(15,30),(30,40),(40,45.01)]
row(d,'2c. the lines cut off: -40/-30 and 30/40 against the outer 5 degrees (foul censoring)',B)
lib.SIDE=S0
row(d,'2d. with the bat level direction (ad, pull plus) added: tilt; then ad',B,cols=('attack_angle','swing_path_tilt','ad'),show=['swing_path_tilt','ad'])
row(d,'2e. with ad, ad^2, and contact point (intercept x,y) added',B,cols=('attack_angle','swing_path_tilt','ad'),need=('intercept_ball_minus_batter_pos_x_inches','intercept_ball_minus_batter_pos_y_inches'),
    extra=lambda x:[((x.ad-x.ad.mean())/10)**2,(x.intercept_ball_minus_batter_pos_x_inches-x.intercept_ball_minus_batter_pos_x_inches.mean())/10,(x.intercept_ball_minus_batter_pos_y_inches-x.intercept_ball_minus_batter_pos_y_inches.mean())/10])
print('2f. NOT conditioning on landing at all: bins by the bat level direction (ad sextiles), no landing direction in the fit. tilt coef')
x=d[B].dropna(subset=['attack_angle','swing_path_tilt','ad']).copy()
qs=x.ad.quantile([0,1/6,2/6,3/6,4/6,5/6,1]).values
def fitnop(xx,cols=['attack_angle','swing_path_tilt'],yr=True,withad=True):
    v=(xx.launch_speed-97)/10; l=(xx.launch_angle-35)/10
    X=[np.ones(len(xx)),v,v*v,l,l*l,v*l]
    if withad: X+=[(xx.ad-xx.ad.mean())/10]
    if yr: X+=[(xx.y==2025)*1.,(xx.y==2026)*1.]
    k0=len(X); X+=[(xx[c]-xx[c].mean()).values/10 for c in cols]
    b,se,sec,e=ols(X,xx.hit_distance_sc.values.astype(float),xx.batter.values); return b[k0:],se[k0:],sec[k0:]
for i in range(6):
    xx=x[(x.ad>=qs[i])&(x.ad<=qs[i+1])]; b,se,sec=fitnop(xx); ys=[fitnop(xx[xx.y==yy],yr=False)[0][1] for yy in (2024,2025,2026)]
    print('  ad %+5.1f to %+5.1f n %5d mean landing %+5.1f | tilt %+5.1f (%.1f; cl %.1f) yrs %+.1f %+.1f %+.1f sd %.1f | climb %+5.1f (%.1f)'%(qs[i],qs[i+1],len(xx),xx.p.mean(),b[1],se[1],sec[1],ys[0],ys[1],ys[2],np.std(ys,ddof=1),b[0],se[0]))
b,se,sec=fitnop(x); print('  all directions together, bat direction as the only direction control: tilt %+.1f (%.1f; cl %.1f), n %d'%(b[1],se[1],sec[1],len(x)))
b,se,sec=fitnop(x,withad=False); print('  all directions, no direction control at all: tilt %+.1f (%.1f; cl %.1f)'%(b[1],se[1],sec[1]))
print('2g. how far does tilt move the LANDING direction at like bat direction, climb, speed, launch? (degrees of landing, pull plus, per 10 deg tilt)')
def fitp(xx,yr=True):
    v=(xx.launch_speed-97)/10; l=(xx.launch_angle-35)/10
    X=[np.ones(len(xx)),v,v*v,l,l*l,v*l]
    if yr: X+=[(xx.y==2025)*1.,(xx.y==2026)*1.]
    k0=len(X); X+=[(xx[c]-xx[c].mean()).values/10 for c in ['attack_angle','swing_path_tilt','ad']]
    b,se,sec,e=ols(X,xx.p.values.astype(float),xx.batter.values); return b[k0:],se[k0:],sec[k0:]
b,se,sec=fitp(x); ys=[fitp(x[x.y==yy],yr=False)[0][1] for yy in (2024,2025,2026)]
print('  launch 30-45: tilt %+.2f (%.2f; cl %.2f) yrs %+.2f %+.2f %+.2f | bat direction %+.2f (%.2f) | climb %+.2f (%.2f)'%(b[1],se[1],sec[1],ys[0],ys[1],ys[2],b[2],se[2],b[0],se[0]))
for s in 'RL':
    b,se,sec=fitp(x[x.stand==s]); print('    bats %s: tilt %+.2f (%.2f)'%(s,b[1],sec[1]))
xl=d[(d.launch_angle>=20)&(d.launch_angle<30)&d.ev88].dropna(subset=['attack_angle','swing_path_tilt','ad']); b,se,sec=fitp(xl); print('  launch 20-29: tilt %+.2f (%.2f; cl %.2f)'%(b[1],se[1],sec[1]))
xg=d[(d.launch_angle>=5)&(d.launch_angle<20)&d.ev88].dropna(subset=['attack_angle','swing_path_tilt','ad']); b,se,sec=fitp(xg); print('  launch 5-19 (little flight to curve in): tilt %+.2f (%.2f; cl %.2f)'%(b[1],se[1],sec[1]))
xg=d[(d.launch_angle>=-20)&(d.launch_angle<0)&d.ev88].dropna(subset=['attack_angle','swing_path_tilt','ad']); b,se,sec=fitp(xg); print('  launch -20 to -1 (ground balls: no curve in flight): tilt %+.2f (%.2f; cl %.2f)'%(b[1],se[1],sec[1]))
print('2h. the slope of carry on landing direction inside each bin (ft per 10 deg of landing), and tilt/landing correlation in the bin: bound on a pure direction artifact = slope x shift')
for a,b_ in S0:
    xx=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=['attack_angle','swing_path_tilt']); X=design(xx); bb,se,sec,e=ols(X,xx.hit_distance_sc.values.astype(float),xx.batter.values)
    print('  %4d/%-4d carry per 10 deg landing %+5.1f (%.1f) | corr(tilt, landing) %+.3f | mean carry residual-free mean %.0f'%(a,b_,bb[6],sec[6],np.corrcoef(xx.swing_path_tilt,xx.p)[0,1],xx.hit_distance_sc.mean()))
