# What our swings rest on, by band and type, over the plate: the mean of the miss (inches, above 0: bat over the ball), its spread, the reach.   rests.py ARM:SEEDS
from lib9b import *
a, s = sys.argv[1].split(':'); d = ours(a, eval(f'range({s.replace("-", ",")}+1)')); loc = np.sqrt(d['csd'] ** 2)
E = .8; b = d['mm'];
for n, y in (('mean, in', d['mean']), ('spread of the middle swing, in (as played: res rebuilt by quantile)', None), ('reach, in', d['r0'])):
    if y is None: continue
    print('\n' + n + '\n%-13s' % '' + ' '.join('%9s' % x for x in B))
    for f, t in FAM.items(): print('%-13s' % f + ' '.join('%9.2f' % (y[z].mean() if (z := d['over'] & np.isin(d['t'], t) & (d['k'] == k)).sum() > 50 else np.nan) for k in range(8)))
print('\nsd of off, met or not (robust, by the middle half), in')
for f, t in FAM.items(): print('%-13s' % f + ' '.join('%9.2f' % ((np.subtract(*np.quantile(d['off'][z], [.75, .25])) / 1.349) if (z := d['over'] & np.isin(d['t'], t) & (d['k'] == k)).sum() > 50 else np.nan) for k in range(8)))
