# Two points on the same paired games (path14.sh's files): everyone's swing a SD steeper, and one point less the other.   python3 pair22.py DIR A B
import json, glob, sys, numpy as np
D, A, B = sys.argv[1:4]; R = {a: {f.split('-')[-1]: json.load(open(f)) for f in glob.glob(f'{D}/{a}-*.json')} for a in (A, B)}; K = sorted(set(R[A]) & set(R[B])); e = lambda x: '%+.3f (%.3f)' % (np.mean(x), np.std(x, ddof=1) / len(x)**.5); print(len(K), 'runs of', R[A][K[0]]['0']['g'] // 2, 'games, the same for both')
F = dict(runs=lambda o: o['runs'] / o['g'], homers=lambda o: o['res'].get('HR', 0) / o['g'], doubles=lambda o: o['res'].get('2B', 0) / o['g'], misses=lambda o: 100 * sum(o['mi']) / sum(o['sw']), strikeouts=lambda o: 100 * o['res'].get('K', 0) / sum(o['res'].values()))
for n, g in F.items():
    s = {a: np.array([.5 * (g(R[a][k]['12.2']) - g(R[a][k]['-12.2'])) for k in K]) for a in (A, B)}; w = {a: np.array([[g(R[a][k][d]) - g(R[a][k]['0']) for d in ('12.2', '-12.2')] for k in K]) for a in (A, B)}; l = np.array([np.mean([g(R[B][k][d]) - g(R[A][k][d]) for d in ('0', '12.2', '-12.2')]) for k in K])
    print('%-11s a SD: %s %s, %s %s, difference %s | Lift, Ground-ball less level in %s: %s, %s | level, %s less %s: %s' % (n, A, e(s[A]), B, e(s[B]), e(s[B] - s[A]), B, e(w[B][:, 0]), e(w[B][:, 1]), B, A, e(l)))
