# The point part of the way from one fit to another, with small moves by hand.   python3 half.py A.json B.json SHARE_OF_B OUT.json [reach:SI:+.012 ..  strk:2:+.003]
import sys, json; a, b = (json.load(open(f)) for f in sys.argv[1:3]); w = float(sys.argv[3]); T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']; v = lambda x: [x[t] for t in T] if isinstance(x, dict) else x; m = lambda x, y: [round((1 - w) * p + w * q, 5) for p, q in zip(v(x), v(y))]
a['by'] = {k: m(a['by'][k], b['by'][k]) for k in a['by']}; a['strk'] = m(a['strk'], b['strk']); a['up'] = (1 - w) * a['up'] + w * b['up']
for q in sys.argv[5:]: k, t, x = q.split(':'); (a['strk'] if k == 'strk' else a['by'][k])[int(t) if k == 'strk' else T.index(t)] += float(x)
json.dump(a, open(sys.argv[4], 'w'), indent=1)
