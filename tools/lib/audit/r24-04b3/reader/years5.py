# Question 4: what changed in MLB in 2025 and 2026, from the raw pitches.   python3 years5.py MLB_DIR
import sys; from lib5 import *; from concurrent.futures import ProcessPoolExecutor
Y = range(2021, 2027); f = sys.argv[1]
def half(x, y):                                                       # where a take is called a strike half the time
    b = np.floor(x / .05).astype(int); lo = b.min(); n = np.bincount(b - lo); k = np.bincount(b - lo, y); p = (k + .5) / (n + 1); w = n * p * (1 - p); X = (np.arange(len(n)) + lo + .5) * .05; a = np.polyfit(X, np.log(p / (1 - p)), 1, w=np.sqrt(w)); return -a[1] / a[0]
def one(y):
    d = mlb(f, (y,)); w = mlb(f, (y,), whole=True); l = w['last']; t = d['tk']; cs = d['o'] == 1; mid = t & (abs(d['x']) < .55); o = {}
    o['walks'] = rate(w['end'] == 1, l); o['walks in plate appearances with an automatic ball'] = rate((w['end'] == 1) & np.isin(w['pa'], w['pa'][w['auto']]), l); o['strikeouts'] = rate(w['end'] == 2, l); o['first-pitch strikes'] = totals(w)['fps']
    o['side edge, in past the zone'] = 12 * (half(abs(d['x'][q := t & (d['v'] > .2) & (d['v'] < .8) & (abs(d['dx']) < .4)]), cs[q]) - HW); hi = mid & (d['z'] > 2.9) & (d['z'] < 3.9); lo = mid & (d['z'] > 1.1) & (d['z'] < 2.1); o['top edge as called, ft'] = half(d['z'][hi], cs[hi]); o['bottom edge as called, ft'] = half(d['z'][lo], cs[lo])
    o['over the plate by the sides alone'] = rate(d['dx'] <= 0, d['o'] < 9); h = np.unique(d['gm']); g = np.unique(d['gm'], return_inverse=True)[1]; o['   its first half'] = rate(d['dx'] <= 0, g < len(h) / 2); o['   its second half'] = rate(d['dx'] <= 0, g >= len(h) / 2); o['swings'] = rate(d['sw'], d['o'] < 9); o['takes just off a side called strikes'] = rate(cs, q & (d['dx'] > 0) & (d['dx'] <= .3)); 
    o['width of the call, ft (off to on, sides)'] = (half2 := None) or 0; p = [rate(cs, t & (d['v'] > .2) & (d['v'] < .8) & (d['dx'] > a) & (d['dx'] <= b)) for a, b in ((-.3, -.2), (-.2, -.1), (-.1, 0), (0, .1), (.1, .2), (.2, .3))]; o.pop('width of the call, ft (off to on, sides)')
    for n, v in zip(('0.3-0.2 in', '0.2-0.1 in', '0.1-0 in', '0-0.1 off', '0.1-0.2 off', '0.2-0.3 off'), p): o['called strikes, side, ft ' + n] = v
    return o
if __name__ == '__main__':
    with ProcessPoolExecutor(2) as p: R = list(p.map(one, Y))
    print(' ' * 52 + ''.join(f'{y:9d}' for y in Y)); [print(f'{k:52s}' + ''.join(f'{r[k]:9.2f}' for r in R)) for k in R[0]]
    dh = lambda i: 12 * (R[i]['top edge as called, ft'] - R[i]['bottom edge as called, ft']); print(f'{"called height, top to bottom, in (free of where the ball is recorded)":68s}' + ' '.join(f'{dh(i):7.2f}' for i in range(6)))
