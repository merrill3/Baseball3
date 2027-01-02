import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v34/selection/code")
from lib import *
d=load(); B=d.hi&d.ev88
print('CHECK 1. outcome subsets (launch 30-45, 88 up). tilt coef per 10 deg: (ols se; batter-cluster se), yearly, sd of years')
for o in ('caught','hr','landed'):
    row(d,'1.%s only'%o,B&(d.out3==o),minn=150)
row(d,'1.not hr (caught + landed + other)',B&(d.out3!='hr'))
row(d,'1.field_out only (no sac fly)',B&(d.events=='field_out'))
print('1x. same fit, but outcome = feet from hit coordinates (hcr), all / caught only')
d2=d.copy(); d2['hit_distance_sc']=d2.hcr
row(d2,'1x.all, hc radius as the carry',B)
row(d2,'1x.caught, hc radius as the carry',B&(d2.out3=='caught'))
print('1y. is the outcome mix itself moved by tilt? linear prob of hr / of landed per 10 deg tilt, same controls')
for o in ('hr','landed'):
    d3=d.copy(); d3['hit_distance_sc']=(d3.out3==o)*100.
    row(d3,'1y. percent %s per 10 deg tilt'%o,B,byyear=False)
print('1z. launch 20-29, 88 up, by outcome')
L=(d.launch_angle>=20)&(d.launch_angle<30)&d.ev88
row(d,'1z.all',L)
for o in ('caught','hr','landed'): row(d,'1z.%s'%o,L&(d.out3==o),minn=150)
