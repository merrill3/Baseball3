# The second half of the refit: launch and loss by type (and the usual swing's speed), aimed at the brief's gates and the pitch lines together. Each lever is tried on the same swings of w2's loose games; a line's place = w2's own loose leagues (SUMS/w2.val.json) + the change on the same swings.
#   SCR=.. COPY=.. python3 aimn.py FIT.json OUT.json [ROUNDS] [ARM.json: other levers on top]        FIT: fitn.py's numbers, or an earlier OUT
#   ON=NAME ONARM=ARM.json: placed by that point's own played leagues, and tried in its own games, not w2's
import subprocess; from libn import *; from score21 import *
A = sys.argv[1:]; N0 = json.load(open(A[0])); OUT = A[1]; RN = int(A[2]) if len(A) > 2 else 2; EX = json.load(open(A[3])) if len(A) > 3 else {}; G = int(os.environ.get('GAMES', 220)); TAG = os.environ.get('TAG', 'aim'); LV = os.environ.get('LEAGUES', 'e f g h'); W2 = json.load(open(HN + '/../r24-04b22/arms/w2.json')); ROOT = HN + '/../../../..'; D0 = S + '/ls/' + os.environ.get('ON', 'w2') + '.val.json'
VAL = {k: np.nanmean([np.nan if x is None else x for x in v]) for k, v in json.load(open(D0)).items()}; R21 = {l['id']: l for l in json.load(open(HN + '/../r24-rule2/rule2-1.json'))['lines']}; SW = np.array([np.mean([json.load(open(f))['types'][t]['swing'] for f in glob.glob(S + '/ls/w2-90?.json')]) for t in T]) / 100
def near(p): return {**{k: N0[k] for k in ('tau', 'sd')}, 'at': {t: N0['at'][i] if isinstance(N0['at'], list) else N0['at'][t] for i, t in enumerate(T)}, 'by': {k: {t: round(float(v[i]), 4) for i, t in enumerate(T)} for k, v in p.items()}}
STK = [round(a * float(np.exp(b)), 4) for a, b in zip((W2['SWING.noStrike'], W2['SWING.oneStrike'], W2['SWING.twoStrike'][0]), N0.get('strk', [0, 0, 0]))]
def arm(p, up): return {**EX, 'SWING.noStrike': STK[0], 'SWING.oneStrike': STK[1], 'SWING.twoStrike': [STK[2], 0], 'SWING.near': near(p), 'SWING.squareOff': float(os.environ.get('SQ', .22)), 'SWING.slow': {**W2['SWING.slow'], 'up': round(W2['SWING.slow']['up'] + up, 4)}}
def quick(d, q, price):                                                # the lines launch and loss can move, from one setting's own balls
    t = d['t']; b = (q['res'] == 2) & np.isfinite(q['la']); tb, ev, la = t[b], q['ev'][b], q['la'][b]; n = BC(tb, minlength=8); by = lambda v: BC(tb, v, minlength=8) / n; c = (d['rank'][b] >= .1) | (ev >= 90); m = BC(tb[c], ev[c], minlength=8) / BC(tb[c], minlength=8); P = price[cell(ev, la, q['sp'][b])]; v = np.zeros(len(t)); cc = d['c']; w, f = q['res'] == 0, q['res'] == 1; v[w] = rv['S'][cc[w]]; v[f] = rv['F'][cc[f]]; x = cc[b]; v[b] = P[:, 0] * rv['1B'][x] + P[:, 1] * rv['2B'][x] + P[:, 2] * rv['3B'][x] + P[:, 3] * rv['HR'][x] + (1 - P.sum(1)) * rv['O'][x]
    o = np.lexsort((ev, d['hs'][b])); h = d['hs'][b][o]; _, st, k = np.unique(h, return_index=True, return_counts=True); r = np.empty(len(o)); r[o] = (np.arange(len(o)) - np.repeat(st, k) + .5) / np.repeat(k, k); z = r > .9; gb = la < 10; hit = P.sum(1)
    return {'exit': m - ev[c].mean(), 'launch': by(la), 'ground': 100 * by(gb * 1.), 'pop': 100 * by((la > 50) * 1.), 'homers': 100 * by(P[:, 3]), 'best': BC(tb[z], la[z], minlength=8) / BC(tb[z], minlength=8), 'value': 100 * BC(t, v, minlength=8) / BC(t, minlength=8) * SW, 'spread': np.sqrt(by(la**2) - by(la)**2), 'HR': np.array([100 * P[:, 3].sum() / len(d['t']) * 2]), 'babip': np.array([(hit - P[:, 3]).sum() / (1 - P[:, 3]).sum()]), 'level': np.array([ev[c].mean()]), 'h95': np.array([100 * (ev >= 95).mean()]), 'h110': np.array([100 * (ev >= 110).mean()]), 'grhit': np.array([hit[gb].mean()]), 'flhit': np.array([hit[(la > 25) & (la <= 50)].mean()]), 'miss': 100 * BC(t[w], minlength=8) / BC(t, minlength=8)}
HRL = VAL['g HR']; LINE = {'exit': 'j exit ', 'launch': 'j launch ', 'ground': '6 ground ', 'pop': 'j pop-ups ', 'homers': 'j homers ', 'best': 'j best launch ', 'value': 'j value ', 'spread': 'j spread '}
MIN = {'exit': 1., 'launch': .5, 'ground': 1.1, 'pop': .3, 'homers': 1.7, 'best': .25, 'value': float(os.environ.get('VW', 1))}
def place(o, o0): return {**{k: np.array([VAL[n + t] for t in T]) + o[k] - o0[k] for k, n in LINE.items()}, 'HR': HRL * o['HR'] / o0['HR'], 'babip': VAL['n babip'] + o['babip'] - o0['babip'], **{k: o[k] - o0[k] for k in ('level', 'h95', 'h110', 'grhit', 'flhit', 'miss')}}
def resid(x):
    r = [];
    for k, w in MIN.items():
        if k == 'value': r += list(w * x[k] / .2); continue
        r += [w * (x[k][i] - R21[LINE[k] + t]['number']) / R21[LINE[k] + t]['allowed'] for i, t in enumerate(T)]
    return np.array(r + [1.5 * (x['HR'][0] - 1.150) / .03, .8 * x['level'][0] / .3, 1.5 * max(0, x['grhit'][0] - .001) / .002, 1. * x['h95'][0] / .5, 1. * x['h110'][0] / .25, max(0, x['babip'][0] - .295) / .002])
def play(sets):
    f = f'{S}/{TAG}.sets.json'; assert os.path.abspath(f) != os.path.abspath(OUT); json.dump(sets, open(f, 'w')); [os.remove(q) for q in glob.glob(f'{S}/g/{TAG}-*')]; subprocess.run(f'BASE={os.environ.get("ONARM", "tools/lib/audit/r24-04b22/arms/w2.json")} sh {HN}/run21b.sh {TAG} {f} {G} {LV}', shell=True, cwd=ROOT, check=True, stdout=subprocess.DEVNULL); d, pr, _ = load(TAG); return d, pr
def show(x):
    for k, n in LINE.items(): print('  %-8s ' % k + ' '.join('%s %6.2f%s' % (t, x[k][i], '*' if abs(x[k][i] - (R21[n + t]['number'] if k != 'value' else 0)) > (R21[n + t]['allowed'] if k != 'value' else .25) else ' ') for i, t in enumerate(T)) + ('   mean %.3f' % abs(x[k]).mean() if k == 'value' else ''))
    print('  homers %.3f  BABIP %.4f  exit level %+.2f  95+ %+.2f  110+ %+.2f  grounders\' hits %+.4f  flies\' %+.4f' % tuple(float(x[k][0]) for k in ('HR', 'babip', 'level', 'h95', 'h110', 'grhit', 'flhit')), flush=True)
if __name__ == '__main__':
    p = {k: np.array([v[t] for t in T] if isinstance(v, dict) else v, float) for k, v in N0['by'].items()}; p.setdefault('lift', np.zeros(8)); p.setdefault('loss', np.zeros(8)); up = N0.get('up', 0.)
    st = [('lift', i, 2.) for i in range(8)] + [('loss', i, .2) for i in range(8)] + [('up', 0, .3)]
    for r in range(RN + 1):
        sets = {'now': arm(p, up)}
        if r < RN:
            for j, (k, i, h) in enumerate(st): q = {a: b.copy() for a, b in p.items()}; u = up; (q[k].__setitem__(i, q[k][i] + h) if k != 'up' else None); u += h if k == 'up' else 0; sets[f's{j}'] = arm(q, u)
        d, pr = play(sets); o0 = quick(d, d, pr); now = place(quick(d, d['sets']['now'], pr), o0); print('round', r); show(now)
        if r == RN: break
        y = resid(now); J = np.column_stack([(resid(place(quick(d, d['sets'][f's{j}'], pr), o0)) - y) / h for j, (_, _, h) in enumerate(st)]); rg = np.diag([.12] * 8 + [1.2] * 8 + [1.5]); s = np.linalg.solve(J.T @ J + rg.T @ rg, -J.T @ y)
        p['lift'] += np.clip(s[:8], -5, 5); p['loss'] += np.clip(s[8:16], -.5, .5); up += float(np.clip(s[16], -.6, .6)); print('  -> lift', p['lift'].round(2), 'loss', p['loss'].round(3), 'up %.3f' % up, flush=True)
        json.dump({**N0, 'by': {k: list(map(float, v)) for k, v in p.items()}, 'up': up}, open(OUT, 'w'), indent=1)
