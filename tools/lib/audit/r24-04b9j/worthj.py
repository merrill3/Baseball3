import json, sys, statistics as st   # the verdict of worthj.sh; runs a game, and points of strikeouts beside it
o, S = sys.argv[1], sys.argv[2].split(','); bad = 0; R = {a: [json.load(open(f'{o}/w-{a}-{s}.json')) for s in S] for a in ('head', 'build')}; se = lambda d: st.stdev(d) / len(d) ** .5 if len(d) > 1 else 9.
def d(a, n, k): return [next(x['v'][k] for x in r['rows'] if x['name'] == n) - r['base'][k] for r in R[a]]
for n, lo, hi in (('velocity', .75, None), ('rawPower', 2 / 3, 4 / 3), ('barrel', 2 / 3, 4 / 3), ('contact', 2 / 3, 4 / 3)):
    h, b = d('head', n, 'runs'), d('build', n, 'runs'); s = -1 if st.mean(h) < 0 else 1; x, y = s * st.mean(h), s * st.mean(b); e = lambda f: (se(b) ** 2 + (f * se(h)) ** 2) ** .5; miss = y + 2 * e(lo) < lo * x or hi and y - 2 * e(hi) > hi * x; bad |= bool(miss)
    print('%-9s runs: today %+.3f (%.3f), build %+.3f (%.3f); strikeouts %+.2f, %+.2f; homers %+.3f, %+.3f%s' % (n, st.mean(h), se(h), st.mean(b), se(b), st.mean(d('head', n, 'K')), st.mean(d('build', n, 'K')), st.mean(d('head', n, 'HR')), st.mean(d('build', n, 'HR')), '   OUTSIDE' if miss else ''))
sys.exit(bad)
