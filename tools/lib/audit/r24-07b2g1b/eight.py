from door import *
d=swings(200000,seed=31); write(d); ty=np.array(d.pitch_type.map(TM)); print('FF SI FC SL ST CU CH FS, n',np.bincount(ty)); m=lambda c:np.array([100*(c[ty==t]==0).mean() for t in range(8)]); print('MLB  ',T(m(d.c.values)))
for nm in ['base']+sys.argv[1].split(','): e=told(d,run({} if nm=='base' else setup(json.load(open('out/door-%s.json'%nm))),'ty')); print('%-6s less MLB'%nm,T(m(e.c.values)-m(d.c.values),'%+6.1f'))
