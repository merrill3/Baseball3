# The field's joint point by arithmetic, on MLB's own balls: every lever stepped once from one point, then the least gaps with each lever held near its start.
#   SCR=.. python3 fitf.py make TAG < point.json      writes TAG's settings for levers.sh (stdout)     SCR=.. python3 fitf.py solve DIR TAG [MIN_WEIGHT]     prints the gaps, the slopes and the next point
# The point is a short list of numbers (P); lev() turns it into engine levers. Gaps: hits without homers and doubles by 15 launch bands, triples and hits by kind, hits by direction (nine cuts) for each kind.
from lib13 import *; import json
P0 = dict(sample=.025, hop=6., up=.36, grass=.75, roll=11., leap=9.8, spotOf=15., spotIn=4., readOf=0., readIn=0., deep=15., run=.036, xfer=0., jumpOf=0., jumpIn=0.); STEP = dict(hop=-1.5, up=-.08, grass=-.15, roll=3., leap=.7, spotOf=8., spotIn=3., readOf=-.1, readIn=-.05, deep=-8., run=-.012, xfer=.08, jumpOf=.25, jumpIn=.1); SIG = dict(hop=1.5, up=.08, grass=.2, roll=3., leap=.6, spotOf=12., spotIn=4., readOf=.12, readIn=.08, deep=10., run=.012, xfer=.08, jumpOf=.25, jumpIn=.12)
POS = dict(P=[0.55, 80, 0.75], C=[0.45, 80, 0.72], LF=[0.52, 86.6, 0.95], CF=[0.46, 87, 0.9], RF=[0.52, 89, 0.95], SS=[0.26, 83.5, 0.67]) | {'1B': [0.32, 74.7, 0.65], '2B': [0.28, 78, 0.6], '3B': [0.28, 84, 0.75]}
def lev(p):
    L = {'BALL.sample': p['sample'], 'BALL.fieldHeight': p['hop'], 'BALL.bounceUp': p['up'], 'BALL.grassOn': p['grass'], 'BALL.rollDecel': p['roll'], 'BALL.jumpReach': dict(reach=p['leap'], **{'from': 60}), 'BALL.spot': dict(of=p['spotOf'], inf=p['spotIn']), 'BALL.ofDeep': p['deep'], 'BALL.onRun': p['run']}
    if p.get('jumpOf') or p.get('jumpIn'): L['BALL.jump'] = dict(of=p['jumpOf'], inf=p['jumpIn'])
    if 'cap' in p: L['BALL.onRunCap'] = p['cap']
    for k, v in POS.items():
        if k in ('LF', 'CF', 'RF'): L['POS.%s.0' % k] = round(v[0] + p['readOf'], 4)
        else: L['POS.%s.0' % k] = round(v[0] + p['readIn'], 4); L['POS.%s.2' % k] = round(v[2] + p['xfer'], 4)
    return L
B15 = [-91, -40, -20, -12, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 50, 91]; DB = list(range(-45, 46, 10))
def feats(f, M, K):
    d = toss(f); k, m = d.k.values, K[d.i]; n = len(d); c, g, s = cuts(d.la, B15), cuts(d.la, CL), cuts(d.sp, DB); o = lambda q: (q >= 1) & (q <= 3); F, W, N = [], [], []
    def add(name, z, x, y, w): z = np.asarray(z); F.append(1000 * (x[z].mean() * 1. - y[z].mean())); W.append(w * z.mean()); N.append(name)
    for i in range(15): add('hits %d' % B15[i], c == i, o(k), o(m), 1.); add('2B %d' % B15[i], c == i, k == 2, m == 2, .7)
    for i in range(4): add('hits ' + CN[i], g == i, o(k), o(m), 3.); add('2B ' + CN[i], g == i, k == 2, m == 2, 1.5); add('3B ' + CN[i], g == i, k == 3, m == 3, 1.); add('HR ' + CN[i], g == i, k == 4, m == 4, 0)
    add('2B all', g >= 0, k == 2, m == 2, 6.); add('3B all', g >= 0, k == 3, m == 3, 6.); add('hits all', g >= 0, o(k), o(m), 6.); add('choppers', d.la < -20, o(k), o(m), 1.)
    for i in range(3):
        for j in range(9): add('%s way %d' % (CN[i], DB[j]), (g == i) & (s == j), o(k), o(m), .35)
    return np.array(F), np.array(W), N
if __name__ == '__main__':
    if sys.argv[1] == 'make':
        p = P0 | json.load(sys.stdin); T = sys.argv[2]; json.dump(p, open(f'{S}/{T}.point.json', 'w')); print(T + '-0', json.dumps(lev(p)).replace(' ', ''))
        for k, v in STEP.items(): print(f'{T}-{k}', json.dumps(lev(p | {k: p[k] + v})).replace(' ', ''))
    else:
        O, T = sys.argv[2:4]; p = json.load(open(f'{S}/{T}.point.json')); M = pd.read_pickle(S + '/mlb.pkl'); K = M.events.map(EV).fillna(0).astype(int).values; f0, W, N = feats(f'{O}/{T}-0.bip', M, K); ks = [k for k in STEP if os.path.exists(f'{O}/{T}-{k}.bip')]; J = np.array([(feats(f'{O}/{T}-{k}.bip', M, K)[0] - f0) / STEP[k] * SIG[k] for k in ks]).T
        lam = float(sys.argv[4]) if len(sys.argv) > 4 else 3.; hold = sys.argv[5].split(',') if len(sys.argv) > 5 else []
        J[:, [i for i, k in enumerate(ks) if k in hold]] = 0; x = np.linalg.solve((J.T * W) @ J + lam * np.eye(len(ks)), -(J.T * W) @ f0); x = np.clip(x, -1.5, 1.5); f1 = f0 + J @ x; q = p | {k: round(p[k] + x[i] * SIG[k], 4) for i, k in enumerate(ks)}
        print('%-20s %6s %6s |' % ('', 'now', 'then') + ' '.join('%6s' % k[:6] for k in ks))
        for i, n in enumerate(N): print('%-20s %+6.0f %+6.0f |' % (n, f0[i], f1[i]) + ' '.join('%+6.0f' % v for v in J[i])) if W[i] > 0 else 0
        print('cost %.0f -> %.0f' % (W @ f0 ** 2, W @ f1 ** 2)); print(json.dumps(q))
