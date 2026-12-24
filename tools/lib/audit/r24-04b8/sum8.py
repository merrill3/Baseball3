# One season's pitches (.rec) to the sums this step reads: 4b5's own (NAME.sum.json, by its sum.py) and this step's (NAME.s8.json).   python3 sum8.py DIR/NAME.rec OUT_DIR
from lib8 import *; import json, subprocess; from spread import spread
f, out = sys.argv[1:3]; n = os.path.basename(f)[:-4]; dr = os.path.dirname(f); arm, seed = n.rsplit('-', 1); x = np.fromfile(f, RT); DT = np.dtype([('px','<f4'),('z','<f4'),('pid','<u4'),('bid','<u4'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('f','u1'),('cs','u1'),('o','u1')]); y = np.zeros(len(x), DT)
for k in ('px', 'z', 'pid', 'bid', 't', 'b', 's', 'sl', 'tl', 'cs'): y[k] = x[k]
e = np.maximum(abs(x['px']) - HW, np.maximum(BOT - x['z'], x['z'] - TOP)); y['f'] = (x['f'] & 127) | (128 * (e <= 0)).astype('u1'); y.tofile(f'{dr}/{n}.pit'); subprocess.run([sys.executable, H + '/../r24-04b5/sum.py', f'{dr}/{n}.pit', out], check=True); os.remove(f'{dr}/{n}.pit')
d = rec(dr, arm, [int(seed)]); w = want8(d); two = d['s'] == 2; o = {}; b = lambda v, m: np.bincount(d['t'][m], v[m], 8).tolist(); one = np.ones(len(w))
for k, m in (('off', d['off']), ('in', d['zone']), ('off2', d['off'] & two), ('in2', d['zone'] & two)): o[k] = np.array([b(one, m), b(d['sw'] * 1., m), b(w, m)]).T.tolist()
pa = d['pa']; K = pa & (d['evt'] == 3); o['k'] = [int(pa.sum()), int((K & d['cs']).sum()), int((K & ~d['cs']).sum())]; o['spread'] = spread(d); WV = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, .9, 0]); y_ = 1000 * WV[np.minimum(d['evt'][pa], 10)]; o['worth'] = {}
for nm, who, r in (('Command', 'pid', np.log(d['sd'])), ('Discipline', 'bid', d['jl'].astype(float))):  # r24-04b5/reader/worth.py: wOBA x 1,000 a standard deviation, players of 200 batters or more
    q = d[who][pa]; c = np.bincount(q); m = c >= 200; v = np.bincount(q, np.nan_to_num(r[pa])) / np.maximum(c, 1); z = (v - np.average(v[m], weights=c[m])) / np.sqrt(np.cov(v[m], aweights=c[m])); o['worth'][nm] = float((c[m] * z[m] * (np.bincount(q, y_) / np.maximum(c, 1))[m]).sum() / (c[m] * z[m] ** 2).sum())
json.dump(o, open(f'{out}/{n}.s8.json', 'w'))
