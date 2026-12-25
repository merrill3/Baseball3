# Is a steep swing's tilt lost on badly met balls, in MLB 2024-26? By place, type and a year apart; the worst fifth's whole shape; a second reading of "how well met"; and how much of the harder contact in the air is only WHICH balls go there.   python3 mlb22.py     needs prep19.py's mlbsw.pkl
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../r24arch'); import numpy as np, pandas as pd
from multiprocessing import Pool
from uppershape import fit
m = pd.read_pickle('/root/b3-audit/mlbsw.pkl'); b = m.bat_speed.where(m.bat_speed >= 50); m['id'] = m.batter
A = m.assign(aa=m.attack_angle.where(b.notna()), bs=b).groupby(['id', 'y']).agg(aa=('aa', 'mean'), bat=('bs', 'mean'))
p = m[(m.inplay == 1) & m.launch_angle.notna() & m.launch_speed.notna()].copy(); p['la'], p['ev'] = p.launch_angle, p.launch_speed; p['bs'] = b; p['q'] = p.ev / (1.23 * p.bs + .2116 * p.release_speed)
p['fast'] = p.pitch_type.isin(['FF', 'SI', 'FC']); p['z3'] = pd.cut(p.h, [-9, 1 / 3, 2 / 3, 9], labels=['low', 'middle', 'high']).astype(str); g = p.groupby(['id', 'y']); p = p[g.la.transform('size') >= 150]; A = A.loc[p.groupby(['id', 'y']).size().index]; S = A.aa.std(); print(len(A), 'hitter seasons, one SD %.2f degrees' % S)
def rk(d, by=()): r = d.q.groupby([d.id, d.y, *[d[c] for c in by]]).rank(pct=True); return np.ceil(r * 5)
p['f5'] = rk(p)
def per(d, v, X=('aa', 'bat'), least=1, diff=False):   # one SD of angle, bat speed held, hitters weighted by their balls
    t = d.assign(v=v).dropna(subset=['v']).groupby(['id', 'y']).v.agg(['mean', 'size']); t = t[t['size'] >= least].join(A).dropna().reset_index().rename(columns={'mean': 'v', 'size': 'n'})
    if diff: w = t.assign(y=t.y + 1); w = t.merge(w, on=['id', 'y'], suffixes=('', '0')); t = pd.DataFrame(dict(id=w.id, y=w.y, n=2 / (1 / w.n + 1 / w.n0), **{c: w[c] - w[c + '0'] for c in ('v', 'aa', 'bat')}))
    r = fit(t, 'v', list(X)); return S * r[0], S * r[1]
fm = lambda r: '%+6.2f (%.2f)' % r
def fifths(d, **k): return '  '.join(fm(per(d[d.f5 == i], d.la[d.f5 == i], **k)) for i in range(1, 6))
if __name__ == '__main__':
    print('\n1. Launch a SD, worst to best met fifth (fifths of the hitter\'s own balls)'); print('%-24s' % 'all', fifths(p)); print('%-24s' % 'a year apart', fifths(p, diff=True))
    for y in (2024, 2025, 2026): print('%-24s' % y, fifths(p[p.y == y]))
    for t in (True, False):
        for z in ('high', 'middle', 'low'): d = p[(p.fast == t) & (p.z3 == z)].copy(); d['f5'] = rk(d); print('%-24s' % (('fast ' if t else 'slow ') + z + ' %d' % len(d)), fifths(d))
    print('\n   the fifths cut in thirds by place alone, ranked over all balls (0 worst): share of balls by place'); print(p.groupby('f5').z3.value_counts(normalize=True).unstack().round(3).to_string())
    print('\n2. The whole shape inside each fifth, a SD: launch at the 10th, 25th, 50th, 75th, 90th; points under 0, 50 on; the level')
    for i in range(1, 6):
        d = p[p.f5 == i]; o = []
        for k in (10, 25, 50, 75, 90): t = d.groupby(['id', 'y']).la.quantile(k / 100).rename('v').to_frame(); t['n'] = d.groupby(['id', 'y']).size(); t = t.join(A).dropna().reset_index(); r = fit(t, 'v', ['aa', 'bat']); o.append('%+.1f' % (S * r[0]))
        print('   met %d: %s | under 0 %s, 50 on %s | mean %.1f, sd %.1f, under 0 %.1f %%, 50 on %.1f %%' % (i, ' '.join(o), fm(per(d, 100. * (d.la < 0))), fm(per(d, 100. * (d.la >= 50))), d.la.mean(), d.la.std(), 100 * (d.la < 0).mean(), 100 * (d.la >= 50).mean()))
    print('\n3. Finer: launch a SD by share of the most exit speed (error)'); E = [0, .5, .6, .65, .7, .75, .8, .85, .9, .95, 1, 2]
    for a_, b_ in zip(E, E[1:]): d = p[(p.q >= a_) & (p.q < b_)]; print('   %.2f to %.2f: %5.1f %% of balls, launch %+6.1f, a SD %s' % (a_, b_, 100 * len(d) / p.q.notna().sum(), d.la.mean(), fm(per(d, d.la))))
    print('\n4. A second reading. Miss distance on balls in play filled: %.1f %%' % (100 * p.miss_distance.notna().mean()), p.miss_distance.describe().round(2).to_dict())
    d = p[p.ev.notna()]; far = (d.la - 14).abs()
    print('   by exit speed under the hitter\'s own best, held: launch a SD on balls 10+ mph over and under the hitter\'s median exit speed:'); e = d.ev - d.groupby(['id', 'y']).ev.transform('median'); [print('     %s: %s' % (n, fm(per(d[k], d.la[k])))) for n, k in (('20+ under', e < -20), ('10 to 20 under', (e < -10) & (e >= -20)), ('0 to 10 under', (e < 0) & (e >= -10)), ('0 to 10 over', (e >= 0) & (e < 10)), ('10+ over', e >= 10))]
