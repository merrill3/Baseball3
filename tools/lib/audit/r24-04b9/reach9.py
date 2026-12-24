# The reach check, before any season: each lever at its ends, and the best each layer can do, by arithmetic on today's engine's own swings.   SCR=SCRATCH python3 reach9.py ends|w     (PIT=folder of today-SEED.rec and .s9)
from arith9 import *; d = eng(os.environ.get('PIT', S + '/pit'), 'today', [int(x) for x in os.environ.get('SEEDS', '104,105,106').split(',')]); o = Swings(d, 3); PN = list(places(d)); GP = PN[:11]
def show(n, m, f): t = table(o, m, f); print('%-26s' % n, 'miss', ' '.join('%+5.0f' % t[k][0] for k in PN), '| foul', ' '.join('%+5.0f' % t[k][1] for k in PN))
if sys.argv[1] == 'ends':
    print('gaps to MLB, points:', ', '.join(PN)); show('today', *o.run()); e = lambda i, x: [x if j == i else 0. for j in range(2)]
    for x in (-.8, -.4, .4):
        for i, n in enumerate(('inside', 'outside')): show(f'{n} {x:+.1f} ft', *o.run(side=e(i, x)))
        for i, n in enumerate(('up', 'low')): show(f'{n} {x:+.1f} ft', *o.run(height=e(i, x)))
    for r in (.4, .8, 1.2): show(f'corner radius {r} ft', *o.run(round=r))
    for x in (.7, 1.4): show(f'fair core x {x}', *o.run(core=x))
    for x in (-.3, .3, .6): show(f'core falls {x:+.1f} a ft up', *o.run(core=np.exp(-x * (d['z'] if len(d['z']) == len(o.w) else o.d['z']) + x * 2.55)))
    for x in (.9, 1.1): show(f'reach x {x}', *o.run(reach=REACH * x))
    for x in (.7, 1.3): show(f'two-strike share x {x}', *o.run(share=SHARE * [1, 1, x]))
