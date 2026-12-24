# The one number `lift` follows by (the architect's ruling 5): degrees off TYPE.x.lift for the six types that aren't four-seamers or sinkers, so that their ground balls together come back to today's share, not past it.
#   SCR=.. python3 lift9.py IN.json ARM[,ARM ..] OUT.json     ARMs: played ones, to anchor the arithmetic of ground9.py; writes IN with the six lifts
from ground9 import *
SIX = {'FC': 1, 'SL': 0, 'ST': 0, 'CU': -1, 'CH': -4, 'FS': -8}; A = sys.argv[2].split(','); SD = range(104, 116); d = eng(S + '/pit', 'today', list(SD)); o = Swings(d, 25); G = Ground(o, d)
def sums(a): J = [json.load(open(f'{H}/out/seasons/{a}-{s}.json'))['types'] for s in SD]; return np.array([[q[t]['ground'] for t in T] for q in J]).mean(0), np.array([[q[t]['bip'] for t in T] for q in J], float).mean(0)
def deg(a): x = eng(S + '/pit', a, list(SD), swings=False); b = x['ip'] & (x['t'] > 1); l = x['la'][b]; return 100 * ((l >= 9) & (l < 11)).mean() / 2      # points of ground balls a degree moves
g = lambda f: (lambda q: G.run(**q[0], core=core(o.d, q[1])))(args(json.load(open(f)))); new = g(sys.argv[1]); g0, b0 = sums('today'); each = []
for a in A:
    q = json.load(open(f'{H}/points/{a}.json')); ga, ba = sums(a); la = q.get('TYPE.SL.lift', 0); each.append(ga + new - g(f'{H}/points/{a}.json') + la * deg(a) * (np.arange(8) > 1))   # la: that arm's own lift taken out
e = np.mean(each, 0); w = b0 * (np.arange(8) > 1); gap = ((e - g0) @ w) / w.sum(); sl = deg(A[0]); n = round(min(0, gap) / sl, 2); L = json.load(open(sys.argv[1])); L.update({f'TYPE.{t}.lift': round(v + n, 2) for t, v in SIX.items()}); assert n > -1, 'more than 1 degree: stop'
json.dump(L, open(sys.argv[3], 'w'), indent=1); print('ground balls less today without the lift:', (e - g0).round(2), 'the six together %+.2f; %.2f points a degree; lift %+.2f degrees' % (gap, sl, n))
