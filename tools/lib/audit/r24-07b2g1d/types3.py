# 7b2g1d: misses by type in v3's own seasons against the bench on MLB's swings: whose fault is a type's miss, the bat's or the pitch's?   python3 -W ignore types3.py
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
o=ours('v3'); d=swings(400000,seed=41); write(d); T8=list(NT); ty=np.array(d.pitch_type.map(TM)); b=told(d,run({},'t3')); p=told(d,run(setup(json.load(open('out/door-k6.json'))),'t3')); f=lambda c,t:[100*(c[t==j]==0).mean() for j in range(8)]
ot=(o.t.map(TM) if o.t.dtype==object else o.t).values
print('type   ',T8); print('MLB    ',T(f(d.c.values,ty),'%5.1f')); print('bench base less MLB',T(np.subtract(f(b.c.values,ty),f(d.c.values,ty)),'%+5.1f')); print('k6 less MLB        ',T(np.subtract(f(p.c.values,ty),f(d.c.values,ty)),'%+5.1f')); print('v3 seasons less MLB',T(np.subtract(f(o.c.values,ot),f(d.c.values,ty)),'%+5.1f'),'all %.1f v %.1f'%(100*(o.c==0).mean(),100*(d.c==0).mean()))
