# All the ratings played, ten points each, in paired games: runs by the score and by linear weights, strikeouts.   python3 worth4.py DIR SEEDS ARM ..   (today, j4: packet 1's runs)
import json, sys, os, statistics as st; H = os.path.dirname(os.path.abspath(__file__)); D, S, A = sys.argv[1], sys.argv[2].split(','), sys.argv[3:]; F = {'today': H + '/../out/worth-j4/w-head-%s.json', 'j4': H + '/../out/worth-j4/w-build-%s.json'}
for a in A:
    R = [json.load(open(p)) for p in ((F.get(a) or D + f'/w-{a}-%s.json') % s for s in S) if os.path.exists(p) and os.path.getsize(p)]; print(a, len(R), 'seeds')
    for r in (R and [x['name'] for x in R[0]['rows']]):
        v = [(x['v']['runs'] - q['base']['runs'], x['v']['LW'] - q['base']['LW'], x['v']['K'] - q['base']['K'], x['v']['HR'] - q['base']['HR']) for q in R for x in q['rows'] if x['name'] == r]; print('   %-9s runs %+.3f (%.3f)  linear weights %+.3f (%.3f)  K %+.2f (%.2f)  HR %+.3f (%.3f)' % (r, *[f(z) for z in zip(*v) for f in (st.mean, lambda z: st.stdev(z) / len(z) ** .5 if len(z) > 1 else 0)]))
