# What ten points of Contact, Raw Power and Velocity are worth, runs a team-game, with their parts, paired runs of two arms.   python3 worths.py DIR A B
import sys, glob, json, numpy as np; D, A, B = sys.argv[1:4]; q = lambda a: {f.split('-')[-1]: json.load(open(f)) for f in glob.glob(f'{D}/r-{a}-*.json')}; a, b = q(A), q(B); K = sorted(set(a) & set(b)); print(len(K), 'paired runs of 600 games')
for i, n in enumerate(x['name'] for x in a[K[0]]['rows']):
    g = lambda r, k: np.array([r[s]['rows'][i]['v'][k] - r[s]['base'][k] for s in K]); e = lambda x: '%+.3f (%.3f)' % (x.mean(), x.std(ddof=1) / len(x) ** .5)
    for k in ('runs', 'HR', 'K', 'BABIP', 'EV', 'whiff'): print('%-9s %-6s %s %s   %s %s   less: %s' % (n if k == 'runs' else '', k, A, e(g(a, k)), B, e(g(b, k)), e(g(b, k) - g(a, k))))
