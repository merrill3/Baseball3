# One season's swings (.rec) beside MLB's at the same places, types and counts (surf9.npz): what the rule's gates read, by 15 places, by type in the zone and off it, by strikes.   python3 sum9.py DIR/NAME.rec OUT_DIR -> NAME.s9.json
#   each cell: swings, misses, MLB's misses; contacts, fouls, MLB's fouls (at our contacts); balls in play, MLB's
from lib9 import *
def cells9(d): off = d['e'] > 0; return {'place': list(places(d).values()), 'type': [z & (d['t'] == t) for z in (~off, off) for t in range(8)], 'strikes': [d['s'] == s for s in range(3)]}
def sums(d, m, f):
    c = ~d['wh']; V = [np.ones(len(m)), d['wh'], m, c, d['foul'], c * f, d['ip'], (1 - m) * (1 - f)]; return {k: [[round(float(np.sum(v[z])), 2) for v in V] for z in L] for k, L in cells9(d).items()}
if __name__ == '__main__':
    p, out = sys.argv[1:3]; n = os.path.basename(p)[:-4]; arm, seed = n.rsplit('-', 1); x = np.fromfile(p, RT); d = {k: x[k] for k in RT.names}; f = d['f']; d['c'] = 3 * d['b'].astype(int) + d['s']; d['t'] = d['t'].astype(int); d['sl'] = d['sl'] == 1; d['tl'] = d['tl'] == 1
    for k, i in (('sw', 1), ('wh', 2), ('ip', 4)): d[k] = (f & i) > 0
    d['foul'] = d['sw'] & ~d['wh'] & ~d['ip']; place(d, 1.6, 3.5); d = sub(d, d['sw']); json.dump(sums(d, *want9(d)), open(f'{out}/{n}.s9.json', 'w'))
