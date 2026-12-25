# Whole shapes by type: exit speed and launch at the 10th, 50th and 90th, MLB beside ours; the best-hit tenth's launch, homers, pop-ups.   SCR=.. python3 shapes21.py TAG
from lib21 import *; M, O = mlb(), ours(sys.argv[1]); A = [(n, {k: v[d['ip'] & np.isfinite(d['ev'] + d['la'])] for k, v in d.items() if k != 'sets'}) for n, d in (('MLB', M), ('ours', O))]
for nm, k in (('exit speed, mph', 'ev'), ('launch, degrees', 'la')):
    head(nm); R = {}
    for p in (1, 10, 25, 50, 75, 90, 99):
        for n, b in A: R[n] = np.array([np.percentile(b[k][b['t'] == t], p) for t in range(8)]); R[n + 'all'] = np.percentile(b[k], p); row(f'{p}th: {n}', R[n])
        if k == 'ev': row('      ours less MLB, each less its own all', R['ours'] - R['oursall'] - R['MLB'] + R['MLBall'], '%+7.1f')
        else: row('      ours less MLB', R['ours'] - R['MLB'], '%+7.1f')
head('launch by how hard (share of the most the swing could give), mean'); 
for lo, hi in ((0, .6), (.6, .75), (.75, .85), (.85, .92), (.92, 1.2)):
    for n, b in A: q = (b['ef'] >= lo) & (b['ef'] < hi); row(f'{lo:.2f} to {hi:.2f}: {n}', [b['la'][q & (b['t'] == t)].mean() for t in range(8)]); row('      spread', [b['la'][q & (b['t'] == t)].std() for t in range(8)]); row('      share of its balls, %', [100 * (q & (b['t'] == t)).sum() / (b['t'] == t).sum() for t in range(8)])
head('homers a 100 balls'); [row(n, [100 * b['hr'][b['t'] == t].mean() for t in range(8)], '%7.2f') for n, b in A]
head('100 to 112 mph at 22 to 38 degrees, % of balls (homer balls)'); [row(n, [100 * ((b['ev'] >= 100) & (b['la'] > 22) & (b['la'] < 38))[b['t'] == t].mean() for t in range(8)], '%7.2f') for n, b in A]
