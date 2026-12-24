# The noise of a count's miss at twelve seasons a side: two standard errors of (build less today), from the spread of the saved seasons 110 to 121 of today's engine, with the sampling error of MLB's own rate.   python3 noise.py  -> noise.json
from join import *
J = [json.load(open(f'{H}/../r24-04b4/out/seasons/today-{s}.json'))['count'] for s in range(110, 122)]; M = json.load(open(H + '/mlb.json')); o = {}
for k, e, m in (('3', 'cstake', 'calls'), ('4 in', 'zswing', 'in'), ('4 off', 'chase', 'off')): sd = np.array([j[e] for j in J]).std(0, ddof=1); o[k] = np.round(2 * np.sqrt(2 * sd ** 2 / 12 + np.array(M[m + '_se']) ** 2), 2).tolist(); print(k, dict(zip(CNT, o[k])))
json.dump(o, open(H + '/noise.json', 'w'))
