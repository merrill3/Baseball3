import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
d=swings(100000,seed=5); write(d); p=json.load(open('out/door-m4.json')); e=[told(d,run(setup({**p,**{k:p[k]+s for k in p if k[0]=='m' and k[1:].isdigit()}}),'ich')) for s in (-3,3)]
for a,b in ((-9,1.5),(1.5,6.5),(6.5,12),(12,30)): m=((d.gap>=a)&(d.gap<b)).values&(e[0].c>0).values&(e[1].c>0).values; print('gap %g to %g: %.3f in a ms'%(a,b,(e[1].front[m].mean()-e[0].front[m].mean())/6))
