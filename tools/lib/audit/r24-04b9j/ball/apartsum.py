# What ten points are worth in each arm, by parts (the runs of worthq.sh).   python3 apartsum.py DIR SEEDS ARM ..     today and j4 come from ../out/worth-j4 (packet 1's runs)
import json, sys, os, statistics as st; H = os.path.dirname(os.path.abspath(__file__)); D, S, A = sys.argv[1], sys.argv[2].split(','), sys.argv[3:]
F = {'today': H + '/../out/worth-j4/w-head-%s.json', 'j4': H + '/../out/worth-j4/w-build-%s.json'}; K = ('runs', 'LW', 'K', 'BB', 'HR', 'BABIP', 'EV', 'hard', 'GB', 'PU', 'whiff')
for r, per in (('velocity', 1.5), ('rawPower', 1.724)):
    print(r + ' +10 (%.2f mph); runs and LW a mph in the last two' % per); print('%-8s' % '' + ' '.join('%15s' % k for k in K) + '   runs/mph  LW/mph')
    for a in A:
        R = [json.load(open(p)) for p in ((F.get(a) or D + f'/w-{a}-%s.json') % s for s in S) if os.path.exists(p) and os.path.getsize(p)]
        if not R: continue
        d = {k: [next(x['v'][k] for x in q['rows'] if x['name'] == r) - q['base'][k] for q in R] for k in K}; se = lambda v: st.stdev(v) / len(v) ** .5 if len(v) > 1 else float('nan'); f = lambda k: '%+8.3f (%.3f)' % (st.mean(d[k]), se(d[k])) if k != 'BABIP' else '%+8.4f(%.4f)' % (st.mean(d[k]), se(d[k]))
        print('%-8s' % a + ' '.join(f(k) for k in K) + '   %+.3f  %+.3f  (%d seeds; base runs %.2f K %.1f HR %.2f BABIP %.3f EV %.1f)' % (st.mean(d['runs']) / per, st.mean(d['LW']) / per, len(R), *[st.mean([q['base'][k] for q in R]) for k in ('runs', 'K', 'HR', 'BABIP', 'EV')]))
