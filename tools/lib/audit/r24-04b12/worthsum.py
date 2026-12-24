# What ten points are worth in each arm (the runs of worth12.js), 3 seeds of 900 paired games.   SCR=... python3 worthsum.py
import json, os, statistics as st
S = os.environ['SCR']
for a in ('today', 'arm2', 'P3'):
    R = [json.load(open(f'{S}/w-{a}-{s}.json')) for s in (11, 12, 13)]
    print(a)
    for i, n in enumerate(x['name'] for x in R[0]['rows']):
        o = []
        for k in ('LW', 'runs', 'K', 'HR', 'EV', 'hard', 'whiff'):
            d = [r['rows'][i]['v'][k] - r['base'][k] for r in R]; o.append(f'{k} {st.mean(d):+.3f} (se {st.stdev(d) / 3 ** .5:.3f})')
        print('  %-9s' % n, '  '.join(o))
