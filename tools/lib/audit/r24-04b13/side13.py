# Settings side by side, one column each: gaps to MLB on MLB's own balls in 1,000 (hits without homers and doubles by kind and band; hits by direction toward the pull side).   SCR=.. python3 side13.py DIR NAME ..
from fitf import *; O = sys.argv[1]; M = pd.read_pickle(S + '/mlb.pkl'); K = M.events.map(EV).fillna(0).astype(int).values; R = [feats(f'{O}/{n}.bip', M, K) for n in sys.argv[2:]]; print('%-20s' % '' + ' '.join('%7s' % n[-7:] for n in sys.argv[2:]))
for i, n in enumerate(R[0][2]): print('%-20s' % n + ' '.join('%+7.0f' % r[0][i] for r in R)) if 'way' not in n else 0
for k in range(3): z = [i for i, n in enumerate(R[0][2]) if n.startswith(CN[k] + ' way')]; print('%-20s' % ('uneven by way, ' + CN[k]) + ' '.join('%7.0f' % (np.average((r[0][z] - np.average(r[0][z], weights=r[1][z])) ** 2, weights=r[1][z]) ** .5) for r in R))
print('%-20s' % 'cost' + ' '.join('%7.0f' % (r[1] @ r[0] ** 2) for r in R))
