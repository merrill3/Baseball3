# Slow swings on one side, read the same way: how many, where, and what they give with place (90 cells), type and strikes held.   PIT=.. python3 read19.py mlb | SEASONDIR/ .. (cache.sh) | ARM SEED,SEED .. [LEVERS.json: u1's swings with this slowdown, by arithmetic]
#   Swings of 50 mph on (state.md 502, part 1: what is slower is mostly half swings), hitters of 200 swings; own speed: less the hitter's own median.
import sys, json; from lib19 import *
def slow(d, L):   # the engine's own sum (lever19.py), on recorded swings
    p, sl = L['SWING.slow'], ~d.fast.values; tm = d.tm.values; sp = lambda x: p['soft'] * np.logaddexp(0, x / p['soft'])
    I = np.where(sl, p['late'][1], p['late'][0]) * sp(tm - np.where(sl, p['from'][1], p['from'][0])) + p['early'] * sp(p['back'] - tm + np.where(sl, p['from'][1], p['from'][0])) + p['reach'] * np.maximum(0, np.maximum(d.px.abs().values - .83, np.maximum(1.6 - d.z.values, d.z.values - 3.5)) + p['near']) ** p['pow'] + p['two'] * d.two.values
    w = L['SWING.batSd'] * d.u.values - I; i = pd.factorize(d.id)[0]; own1 = np.exp(p.get('own', 0) * np.clip(np.random.default_rng(1).normal(size=i.max() + 1), -3, 3))[i]
    return own1 * (p['up'] + w - p['tail'] * np.maximum(0, -w - p['tip']) ** p['bend'])
def mlb():
    m = pd.read_pickle('/root/b3-audit/mlb50.pkl'); m = m[m.off.notna()].copy(); m['ev'] = m.launch_speed; m['la'] = m.launch_angle; m['id'] = m.batter * 10 + m.y - 2020; m['dep'] = m.iy; m['ob'] = pd.cut(m.off, OB, labels=False); m['ty'] = m.pitch_type.astype(str); m['k'] = m.strikes; m['foul'] = m.foul == 1; m['whiff'] = m.whiff == 1; m['inplay'] = m.inplay == 1; m['hit'] = m.events.isin(['single', 'double', 'triple', 'home_run']); return m
def mine(arm, seeds, L=None):
    d = ours(arm, seeds); sp = d.bat - d.x if L is None else 0; x = d.x.values if L is None else slow(d, L); hb = getattr(d, 'bat'); d['b0'] = x; d['ty'] = d.t.astype(str); d['hit'] = d.evt.isin([4, 5, 6, 7]); d['la'] = d.la + (L['SWING.slow'].get('climb', 0) * np.clip(x, -16, 8) if L else 0); d['bsp'] = d.id.map((d.bat - d.x).groupby(d.id).mean()) + x; d = d[d.bsp >= 50].copy(); d['b'] = own(d.b0.values, d.id); return d
def cached(dirs):   # seasons in the cache's columns (cache.sh): every swing's bat speed as the game writes it
    import glob; L = []
    for p in dirs:
        for f in sorted(glob.glob(p + '/pitches-*.tsv.gz')): t = pd.read_csv(f, sep='\t', low_memory=False, usecols='batter plate_x plate_z sz_top sz_bot stand strikes pitch_type swing whiff foul inplay bunt bat_speed launch_speed launch_angle events'.split()); L.append(t[(t.swing == 1) & (t.bunt != 1)].assign(se=p))
    d = pd.concat(L, ignore_index=True); d['bat_speed'] = pd.to_numeric(d.bat_speed, errors='coerce'); d = d[d.bat_speed >= 50].copy(); d['id'] = d.groupby(['se', 'batter']).ngroup(); d['b'] = own(d.bat_speed.values, d.id); d['h'] = (d.plate_z - d.sz_bot) / (d.sz_top - d.sz_bot); d['ins'] = np.where(d.stand == 'R', -1, 1) * d.plate_x; d['off'] = np.maximum(d.plate_x.abs() - .83, np.maximum(-d.h * 2, (d.h - 1) * 2)).clip(lower=0); d['ob'] = pd.cut(d.off, OB, labels=False); d['fast'] = d.pitch_type.isin(['FF', 'SI', 'FC']); d['ty'] = d.pitch_type; d['k'] = d.strikes; d['two'] = d.k == 2; d['ev'] = pd.to_numeric(d.launch_speed, errors='coerce'); d['la'] = pd.to_numeric(d.launch_angle, errors='coerce'); d['hit'] = d.events.isin(['single', 'double', 'triple', 'home_run'])
    for c in ('whiff', 'foul', 'inplay'): d[c] = d[c] == 1
    return d
def show(d, n):
    d = d[d.groupby('id').b.transform('size') >= 200]; print('\n%s: %d swings; own speed 1 5 10 25 75 90 99:' % (n, len(d)), np.percentile(d.b, [1, 5, 10, 25, 75, 90, 99]).round(1), ' 8+ under %.2f, 12+ %.2f, 16+ %.2f %%, sd %.2f' % (*[100 * (d.b < -c).mean() for c in (8, 12, 16)], d.b.std()))
    d = d.assign(sl=d.b < -8); P = lambda g: ' '.join('%5.1f' % v for v in 100 * d.groupby(g).sl.mean()); print('  8+ under by feet off (0, .25, .5, 1, on): %s | fast %s | slow %s' % (P('ob'), *[' '.join('%.1f' % v for v in 100 * d[d.fast == f].groupby('ob').sl.mean()) for f in (True, False)])); print('  .5 ft off on: %.1f; by strikes %s; before two, with two: %.1f %.1f' % (100 * d.sl[d.ob >= 3].mean(), P('k'), 100 * d.sl[~d.two].mean(), 100 * d.sl[d.two].mean()))
    r = d.groupby('id').sl.agg(['mean', 'size']); r = r[r['size'] >= 400]['mean']; sr = d.groupby('id').b.std().loc[r.index]; print('  hitters 10th 50th 90th, share 8+ under: %.1f %.1f %.1f; sd of own swings %.1f %.1f %.1f' % (*np.percentile(100 * r, [10, 50, 90]), *np.percentile(sr, [10, 50, 90])))
    cell = [d.ty, pd.cut(d.h, [-9, -.25, 0, .2, .4, .6, .8, 1, 1.25, 9], labels=False), pd.cut(d.ins, [-9, -1.33, -1.08, -.83, -.45, 0, .45, .83, 1.08, 1.33, 9], labels=False), d.k]; q = pd.cut(d.b, [-99, -16, -12, -8, -4, 0, 4, 99], labels=['16+ under', '12-16', '8-12', '4-8', '0-4 under', '0-4 over', '4+ over']); o = {'share %': 100 * q.value_counts(normalize=True, sort=False)}
    for nm, m, c, f in (('misses', None, 'whiff', 100), ('fouls of contact', ~d.whiff, 'foul', 100), ('exit speed', d.inplay, 'ev', 1), ('launch', d.inplay, 'la', 1), ('hits', d.inplay, 'hit', 100)):
        t = d if m is None else d[m]; y = t[c].astype(float) * f; k = y.notna(); t, y = t[k], y[k]; o[nm + ', raw'] = y.groupby(q[t.index], observed=False).mean(); o[nm + ', held'] = (y - y.groupby([z[t.index] for z in cell]).transform('mean') + y.mean()).groupby(q[t.index], observed=False).mean()
    print(pd.DataFrame(o).round(1).T.to_string())
if __name__ == '__main__':
    pd.set_option('display.width', 200)
    if sys.argv[1] == 'mlb': show(mlb(), 'MLB 2024-26')
    elif '/' in sys.argv[1]: show(cached(sys.argv[1:]), ' '.join(os.path.basename(x) for x in sys.argv[1:]))
    else: show(mine(sys.argv[1], [int(x) for x in sys.argv[2].split(',')], json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None), ' '.join(sys.argv[1:]))
