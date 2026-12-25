# path13.js's runs read: a team-game's runs, homers, hits on balls in play and balls by launch for Lift (+12.2 points) and Ground-ball (-12.2) less Level, by setting.   python3 path13.py DIR NAME ..
import json, sys, glob, statistics as st; D = sys.argv[1]; e = lambda v: st.stdev(v) / len(v) ** .5
for n in sys.argv[2:]:
    F = [json.load(open(f)) for f in sorted(glob.glob(f'{D}/{n}-*.json'))]; g = lambda o: o['set'] / 18 * 2; H = lambda o: sum(o['res'].get(k, 0) for k in ('1B', '2B', '3B'))
    print(n, len(F), 'runs of', int(F[0]['0']['set'] / 18), 'games')
    for d in ('12.2', '-12.2'):
        z = lambda f: [f(x[d]) - f(x['0']) for x in F]; row = {'runs': z(lambda o: o['runs'] / g(o)), 'linear runs': z(lambda o: o['lw'] / g(o)), 'homers': z(lambda o: o['res'].get('HR', 0) / g(o)), 'strikeouts': z(lambda o: o['res'].get('K', 0) / g(o)), 'BABIP': z(lambda o: H(o) / (sum(o['band']) - o['res'].get('HR', 0)))}
        print('  %-6s' % ('Lift' if d[0] != '-' else 'Ground') + '  '.join('%s %+.3f (%.3f)' % (k, st.mean(v), e(v)) for k, v in row.items())); print('         balls by launch, points: ' + '  '.join('%s %+.2f' % (b, st.mean(z(lambda o: 100 * o['band'][i] / sum(o['band'])))) for i, b in enumerate(('<-20', '-20-10', '10-25', '25-35', '35-50', '50+'))))
