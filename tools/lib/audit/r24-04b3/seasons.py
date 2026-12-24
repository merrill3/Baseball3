# The swaps played: seasons beside the chain, and whether the swap did what it was asked.   python3 seasons.py PACK.npz PIT_DIR BASE PART ... [--years=2025]     (arms BASE+PART)
from lib3 import *; import json; from concurrent.futures import ProcessPoolExecutor
opt = dict(x[2:].split('=') for x in sys.argv if x.startswith('--')); pk, pit, base, *PP = [x for x in sys.argv[1:] if not x.startswith('--')]; Y = [int(x) for x in opt.get('years', '2025').split(',')]; SE = range(104, 110)
def line(a): return np.array([[(lambda l: [l['league.bb_pct'], l['league.k_pct'], j['count']['fps'], l['league.runs'], l['babip'], l['whiff']])(j['line']) for j in [json.load(open(f'{pit}/{a}-{s}.json'))]][0] for s in SE])
def pits(a): return [engine([f'{pit}/{a}-{s}.pit']) for s in SE]
def job(p):
    M = mlb(pk, Y); tm = tables(M, 'USWFCH'); B = pits(base); X = pits(f'{base}+{p}'); r = np.array([real(x) - real(b) for x, b in zip(X, B)]); E = {k: np.concatenate([b[k] for b in B]) for k in B[0]}; w = Swap({'m': (cells(M), tm), 'e': (cells(E), tables(E))}); ch = w.go({q: 'm' if q in p else 'e' for q in PARTS}) - w.go(one('e')); A = {k: np.concatenate([b[k] for b in X]) for k in X[0]}; K = keys(A)[0]; o = []
    for q, m, y in (('S', np.ones(len(A['c']), bool), A['sw']), ('U', A['take'], A['cs']), ('W', A['sw'], A['o'] == 2), ('F', np.isin(A['o'], (3, 4)), A['o'] == 3)):
        d = 100 * (y[m] - at(tm, {q: (K[q][0][m], K[q][1][m])}, q)); c = np.bincount(A['c'][m], d, 12) / np.bincount(A['c'][m], minlength=12); o.append(f'{q} {d.mean():+.2f} (worst count {c[np.argmax(abs(c * (np.arange(12) != 9)))]:+.1f})')
    return p, ch, r, np.concatenate([[b[k] for k in ()] for b in B]) if 0 else tally(A), ' '.join(o), chain(*tally(A)) , np.mean([real(x) for x in X], 0)
if __name__ == '__main__':
    print(f"{base}, MLB {Y}; seasons 104 to 109, paired; ± one standard error\n" + ' ' * 10 + ''.join(f'{c:>22s}' for c in ('walks', 'strikeouts', '1st-pitch strikes', 'wOBA x1000')) + '     runs          BABIP x1000   whiffs %'); L0 = line(base)
    with ProcessPoolExecutor(2) as P:
        for p, ch, r, _, o, _, lv in P.map(job, PP):
            m, e = r.mean(0), r.std(0, ddof=1) / 6 ** .5; d = line(f'{base}+{p}') - L0; dm, de = d.mean(0), d.std(0, ddof=1) / 6 ** .5
            print(f'{p:6s}chain' + ''.join(f'{x:+22.2f}' for x in ch) + '\n   seasons' + ''.join(f'{x:+15.2f} ±{y:5.2f}' for x, y in zip(m, e)) + f'   {dm[3]:+.3f} ±{de[3]:.3f}  {1000 * dm[4]:+.1f} ±{1000 * de[4]:.1f}   {dm[5]:+.2f} ±{de[5]:.2f}\n   level now ' + ' '.join(f'{x:.2f}' for x in lv) + '; at like places, less MLB: ' + o)
