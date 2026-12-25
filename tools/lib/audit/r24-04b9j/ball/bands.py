# Exit speed by launch band and side of the ball, 110+ mph, and hits on pop-ups and high flies, ours beside MLB's.   SCR=.. python3 bands.py ARM:SEEDS ..
# Side: MLB's from its own swing (the ball left above the bat's attack angle: the bat was under it), ours from the recorded offset. MLB: balls in play 2024 to 2026 with a recorded swing.
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path.insert(0, H); from ballfit import load, np; import glob, gzip, pandas as pd; S = os.environ['SCR']; F = S + '/bip.pkl'
if not os.path.exists(F):
    D = []
    for f in sorted(glob.glob(S + '/cache/pitches-*.gz')): d = pd.read_csv(gzip.open(f), sep='\t', low_memory=False, usecols=['launch_speed', 'launch_angle', 'attack_angle', 'description', 'events', 'bunt', 'bat_speed']); D.append(d[(d.description == 'hit_into_play') & (d.bunt != 1)])
    pd.concat(D).to_pickle(F)
m = pd.read_pickle(F)
for c in ('launch_speed', 'launch_angle', 'attack_angle'): m[c] = pd.to_numeric(m[c], errors='coerce').astype(float)
m = m.dropna(subset=['launch_speed', 'launch_angle']); B = [-80, -20, -5, 5, 15, 25, 30, 35, 45, 55, 90]; hit = m.events.isin(['single', 'double', 'triple', 'home_run']); hr = (m.events == 'home_run').values
R = {'MLB': (m.launch_speed.values, m.launch_angle.values, np.where(m.attack_angle.isna(), 0, np.sign(m.launch_angle - m.attack_angle)), hit.values, hr)}
for q in A: d, _ = load(q); R[q] = (d['ev'], d['la'], np.where(d['offq'] < 0, 1, -1), d['hit'] > 0, d['hr'] > 0)
print('launch, degrees          ' + ''.join('%8s' % f'{a}:{b}' for a, b in zip(B, B[1:])))
def show(l, f, k='%8.1f'):
    M0 = None
    for n, r in R.items():
        i = np.digitize(r[1], B) - 1; v = [f(r, i == b) for b in range(10)]; print('%-14s %-10s' % (l if M0 is None else '', n[:10]) + ''.join(k % x for x in v)); M0 = M0 or v
mean = lambda x: x.mean() if len(x) >= 100 else np.nan
show('share, %', lambda r, z: 100 * z.mean()); show('exit speed', lambda r, z: mean(r[0][z])); show(' bat under', lambda r, z: mean(r[0][z & (r[2] > 0)])); show(' bat over', lambda r, z: mean(r[0][z & (r[2] < 0)])); show('hits, %', lambda r, z: 100 * mean(r[3][z])); show('homers, %', lambda r, z: 100 * mean(r[4][z])); show('110+ mph, %', lambda r, z: 100 * mean(r[0][z] >= 110), '%8.2f')
for n, r in R.items(): p = r[1] > 50; h = (r[1] > 35) & ~p; print('%-10s balls %7d, mean %.1f mph %.1f deg; 110+ %.2f %%; hits on pop-ups (past 50) %.1f %%, on high flies (35 to 50) %.1f %% (homers apart %.1f %%); middle half of exit speeds %.1f to %.1f' % (n[:10], len(p), r[0].mean(), r[1].mean(), 100 * (r[0] >= 110).mean(), 100 * r[3][p].mean(), 100 * r[3][h].mean(), 100 * (r[3] & ~r[4])[h].mean(), *np.percentile(r[0], (25, 75))))
