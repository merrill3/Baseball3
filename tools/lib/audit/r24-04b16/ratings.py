# Step 4b16: which of our ratings make a hitter's misses, cell by cell? (points of misses for one SD of a rating, others held.) SKL=.. python3 -I ratings.py batter|pitcher [NAME ..]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
import json
who = sys.argv[1]; d = load('our', [who, 'A', 'whiff', 'pm']); d = d[d.swing == 1]; n = d.groupby([who, 'y']).size(); ids, ys, S, N = sums(d, who, 'A', 100. * (d.whiff == 1) - 100 * d.pm, n); q = N.sum((0, 1)); q /= q.sum(); num, den = within(S, N, 60); C = sym(num.sum(0) / den.sum(0)); v, b, P = split(C, q); H = sym(P @ C @ P.T)
pl = {y: json.load(open(os.path.expanduser(f'~/b3-audit/engb/s{y}/players-2027.json')))['players'] for y in OURS}; R = []
for i, y in zip(ids, ys): p = pl[y]['p' + str(int(i - y * 1e5))]; R.append({**{k: x for k, x in p['ratings'].items() if k in ('contact', 'rawPower', 'vision', 'discipline', 'launch', 'barrel', 'velocity', 'command', 'spin', 'extension')}, **{k: x for k, x in p['tendencies'].items()}, **({'mastery': np.mean([a['mastery'] for a in p['arsenal'].values()])} if who == 'pitcher' else {})})
R = pd.DataFrame(R); R = R.loc[:, R.notna().mean() > .9]; R = R.fillna(R.mean()); Z = ((R - R.mean()) / R.std()).values; g = N / (N + 60); m = S / np.maximum(N, 1); m = m - (g * m).sum(0) / g.sum(0); B = []; told = [0, 0]; own = m @ P.T
for c in range(12):
    f = lambda y, w: np.linalg.solve(Z.T @ (Z * w[:, None]), Z.T @ (w * y)); w = np.sqrt(g[:, 0, c] * g[:, 1, c]); B.append(f((m[:, 0, c] + m[:, 1, c]) / 2, w))
    for a, M, V in ((0, m, C), (1, own, H)): told[a] += sum(q[c] * (w * (Z @ f(M[:, h, c], w)) * M[:, 1 - h, c]).sum() / w.sum() / 2 for h in (0, 1)) / (q * np.diag(V)).sum()
print(f'== ours, {who}: the ratings tell {100*told[0]:.0f} % of the true spread of a cell\'s misses, {100*told[1]:.0f} % of the holes'); print(pd.DataFrame(np.array(B).T, list(R), AN).round(1).to_string())
