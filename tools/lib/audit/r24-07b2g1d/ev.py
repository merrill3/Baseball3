# 7b2g1d: exit speed's shape on the bench: MLB, base, points; share of fair balls by 5 mph less MLB's.   python3 -W ignore ev.py POINT..
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); P=sys.argv[1:]; from door import *
d=swings(400000,seed=9); write(d); y=d[(d.c==2)&d.launch_speed.notna()].launch_speed; h=lambda v:100*np.histogram(np.clip(v,30,119.9),EB)[0]/len(v); print('  mph   ',T(EB[4:-1],'%5d')); print('  MLB   ',T(h(y)[4:],'%5.1f'),' q',T(np.quantile(y,[.1,.25,.5,.75,.9]),'%.1f'))
for nm in ['base']+P: e=told(d,run({} if nm=='base' else setup(json.load(open('out/door-%s.json'%nm))),'ev')); v=e[e.c==2].ev; print('  %-6s'%nm,T((h(v)-h(y))[4:],'%+5.1f'),' q',T(np.quantile(v,[.1,.25,.5,.75,.9]),'%.1f'),'wrong %.1f'%wrong(v,y,EB))
