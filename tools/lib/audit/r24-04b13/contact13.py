# python3 contact13.py DIR RATING NAME NAME ..     mean and error over the seeds all have, and each less the first, paired
import json, sys, glob, statistics as st; o, r, N = sys.argv[1], sys.argv[2], sys.argv[3:]; S = sorted(set.intersection(*[{f.rsplit('-', 1)[1][:-5] for f in glob.glob(f'{o}/{n}-*.json')} for n in N])); K = ('runs', 'LW', 'K', 'BB', 'HR', 'BABIP', 'ISO')
def d(n, k): return [(lambda j: next(x['v'][k] for x in j['rows'] if x['name'] == r) - j['base'][k] if k in j['base'] else float('nan'))(json.load(open(f'{o}/{n}-{s}.json'))) for s in S]
e = lambda v: st.stdev(v) / len(v) ** .5 if len(v) > 1 else 9; print(len(S), 'seeds')
for n in N: print('%-8s' % n + '  '.join('%s %+.4f (%.4f)' % (k, st.mean(d(n, k)), e(d(n, k))) for k in K)); z = [a - b for a, b in zip(d(n, 'runs'), d(N[0], 'runs'))]; print('         less %s, runs %+.3f (%.3f)' % (N[0], st.mean(z), e(z)))
