# Step 4b16, arithmetic: what one hidden number (inches the hitter's bat runs low or high) would give, on today's engine and on k4. SKL=.. python3 -I arith.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
import json
m = np.load(f'{T}/h-mlb-batter-miss-A.npz'); hlm = float(np.load(f'{T}/hl-mlb.npy')); hh = np.tile(np.repeat([1., 0, -1], 2), 2); z = np.random.default_rng(1).normal(0, 1, 20001); z = (z - z.mean()) / z.std()
def grab(files):
    J = [json.load(open(os.path.expanduser(f))) for f in files]; n = np.array([[c['n'] for c in j['cells']] for j in J]).sum(0); g = lambda k: np.array([[c[k] for c in j['cells']] for j in J]).sum(0) / n[:, None]
    return np.array(J[0]['DEL']), n / n.sum(), 100 * g('p'), g('fair'), g('lift') / g('fair'), 100 * g('slope')
for l, fs in (("today's engine", ['~/b3-audit/enga/s104/arith.json']), ('k4', [f'~/b3-audit/engk/s{s}/arith.json' for s in OURS])):
    D, q, p, f, lf, sl = grab(fs); print(f'== {l}: misses now {q@p[:,3]:.1f}. Points of misses for the bat half an inch lower (-0.5) or higher (+0.5) than the league\'s'); print(pd.DataFrame({'share': 100 * q, 'now': p[:, 3], 'lower': p[:, 1] - p[:, 3], 'higher': p[:, 5] - p[:, 3], 'launch, lower': lf[:, 1] - lf[:, 3], 'MLB now kind 1': 0}, index=AN).drop(columns='MLB now kind 1').round(1).T.to_string()); print(f'   all: lower {q@(p[:,1]-p[:,3]):+.2f}, higher {q@(p[:,5]-p[:,3]):+.2f} points; mean launch of fair balls, lower {(q*f[:,3])@(lf[:,1]-lf[:,3])/(q@f[:,3]):+.1f} degrees')
    w = np.maximum(q * hh, 0); wl = np.maximum(-q * hh, 0)
    for s in (.2, .3, .4, .5, .6, .7, .8):
        for lab, tab in (('low or high', p),) + ((('steeper or flatter with height', sl),) if s in (.4, .8) else ()):
            X = np.array([np.interp(z * s, D, tab[c]) for c in range(12)]); X = X - tab[:, [3]]; mu = X.mean(1); C = np.cov(X); v, b, P = (lambda C, q: (q @ C @ q, None, None))(C, q)[0], None, None
            bm = np.ones(12); P = np.eye(12) - np.outer(bm, q); H = P @ C @ P.T; print(f'   {lab}, SD {s} in: holes from it {size(H,q):.2f} points; high less low {np.std(w@X/w.sum()-wl@X/wl.sum()):.1f} points a SD; moves all misses by SD {np.sqrt(v):.2f}, the league\'s by {q@mu:+.2f}')
print(f'MLB: holes {size(m["H"],m["q"]):.2f}, of it height {np.sqrt(.56)*size(m["H"],m["q"]):.2f}; high less low {hlm*0+9.2} points a SD')
