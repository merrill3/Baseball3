# R2.4a's measuring pass: the reach (fork.md section 5). The chance to pass a judge of 24: 10,000 trials, each first resampling all the seasons, then drawing 24 of them;
# every season-read line at once against bands.json's fixed numbers, as r24a2/judge.py reads them (gate 2: no farther from MLB than the head counts as inside).
# python3 reach.py bands.json MLB.json DIR HEAD ARM HEADZ ARMZ|- FORMULA.json SEED,SEED,... [TRIALS] [N]   (ARMZ -: 3b left out, so the chance is an upper bound)
# Diagnosis, after the rule: SHIFT=x moves the changeup's hanger by x; OTHERS=BUILD takes every line that is not the changeup's from that arm's seasons (its BUILDz too).
import collections, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r24a2'))
import chance as C
K, M, d, names, fj, seeds = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3], sys.argv[4:8], sys.argv[8], sys.argv[9].split(',')
N, n = (int(sys.argv[i]) if len(sys.argv) > i else v for i, v in ((10, 10000), (11, 24)))
three = names[3] != '-'
HJ, BJ, HZ, BZ = [[json.load(open(f'{d}/{x}-{s}.json')) for s in seeds] if three or i < 2 else None for i, x in enumerate(names)]
for js in (HJ, BJ) + ((HZ, BZ) if three else ()):
    assert [str(j['seed']) for j in js] == seeds and all(j['align'] == 0 for j in js), 'a season is missing or misaligned'
H, B, V, S = C.sums(HJ), C.sums(BJ), C.moves(HJ, BJ, HZ, BZ, json.load(open(fj))), len(seeds)
SHIFT, OTH = float(os.environ.get('SHIFT', 0)), os.environ.get('OTHERS')
if OTH:
    ld = lambda x: [json.load(open(f'{d}/{x}-{s}.json')) for s in seeds]
    OB = ld(OTH); OS, OV = C.sums(OB), C.moves(HJ, OB, ld(names[2]), ld(OTH + 'z'), json.load(open(fj)))
z = collections.defaultdict(float); SE = {'H': z, 'B': z, '3c': collections.defaultdict(lambda: (0, 0))}
def lines(W):
    Q = C.judge(H, B, V, SE, M, W, W); Q['6 hanger CH'] = Q.pop('6 hanger CH, twelve'); o = {}
    if OTH: X = C.judge(H, OS, OV, SE, M, W, W); Q = {k: Q[k] if ' CH' in k and k in Q else X[k] for k in list(X) + ['6 hanger CH'] if k != '6 hanger CH, twelve'}
    a = Q['6 hanger CH']; Q['6 hanger CH'] = (a[0] + SHIFT,) + a[1:]
    for k, (lo, hi) in K['lines'].items():
        if k not in Q: assert not three and k.startswith('3b'); continue
        v, h = Q[k][0], Q[k][3]; ok = (v >= (-1e9 if lo is None else lo)) & (v <= hi)
        if k.startswith('2 '):
            x = K['gate2_head'][k[-2:]]; dh = abs(h - x['mlb']); ok = ok | ((dh > x['head_half']) & (abs(v - x['mlb']) <= dh))
        o[k] = (v, h, ok, lo, hi)
    return o
rng = np.random.default_rng(20261223)
cnt = lambda ix: np.array([np.bincount(x, minlength=S) for x in ix], float)
P = lines(np.ones((1, S))); first = rng.integers(0, S, (N, S)); Q = lines(cnt(np.take_along_axis(first, rng.integers(0, S, (N, n)), 1)))
Z = lines(cnt(rng.integers(0, S, (N, n))))
every = lambda R, skip=(): 100 * np.all([v[2] for k, v in R.items() if k not in skip], axis=0).mean()
print(f"{names[1]}: {S} seasons, {N} trials of {n}{'' if three or OTH else ' (3b left out: an upper bound)'}{f' [diagnosis: SHIFT {SHIFT:+.3f}, other lines from {OTH}]' if SHIFT or OTH else ''}. THE CHANCE TO PASS, all {len(P)} lines: {every(Q):.1f} % (sets drawn once, no resampling first: {every(Z):.1f} %)")
print(f"  without the changeup's hanger: {every(Q, ('6 hanger CH',)):.1f} %; outside on all {S}: {'; '.join(k for k, v in P.items() if not v[2][0]) or 'none'}")
for k in sorted(P, key=lambda k: Q[k][2].mean())[:8] + ['6 hanger CH', '2 spread CH', '3 mix CH', '6 whiff']:
    v = P[k]; print(f"  {k}: {v[0][0]:+.3f} (head {v[1][0]:+.3f}) in [{v[3]}, {v[4]}]; passes alone {100*Q[k][2].mean():.1f} %; trials 5/50/95 %: " + ' '.join(f'{x:+.3f}' for x in np.percentile(Q[k][0], [5, 50, 95])))
