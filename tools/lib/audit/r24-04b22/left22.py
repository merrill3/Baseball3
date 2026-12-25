# What is left of steep hitters' harder contact in the air once launch is turned: held for place and type, contact depth, side of the field, how far each is a real cause; and does it hold a year apart.   python3 left22.py
from mlb22 import *; import glob
def hc(f): return pd.read_csv(f, sep='\t', usecols='game_pk batter pitcher plate_x plate_z release_speed launch_speed launch_angle hc_x hc_y inplay bunt'.split(), low_memory=False).query('inplay==1 and bunt!=1')
with Pool(4) as P: h = pd.concat(P.map(hc, sorted(sum([glob.glob(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz') for y in (2024, 2025, 2026)], []))), ignore_index=True)
for c in ('hc_x', 'hc_y', 'launch_speed', 'launch_angle', 'plate_x', 'plate_z'): h[c] = pd.to_numeric(h[c], errors='coerce')
K = 'game_pk batter pitcher plate_x plate_z launch_speed launch_angle'.split(); d = p[p.q.notna()].copy()
for c in ('plate_x', 'plate_z', 'launch_speed', 'launch_angle'): h[c], d[c] = (h[c] * 100).round(), (d[c] * 100).round()
h = h.drop_duplicates(K); d = d.merge(h[K + ['hc_x', 'hc_y']], on=K, how='left'); d['sp'] = np.degrees(np.arctan2(d.hc_x - 125.42, 198.27 - d.hc_y)) * np.where(d.stand == 'R', -1, 1)
d['pl'] = d.fast.astype(int) * 100 + pd.cut(d.h, [-9, 0, .2, .4, .6, .8, 1, 9], labels=False).fillna(3) * 10 + pd.cut(d.ins, [-9, -.6, -.2, .2, .6, 9], labels=False).fillna(2)
d['side'] = pd.cut(d.sp, [-99, -30, -15, 0, 15, 30, 99], labels=False); d['dep'] = pd.cut(d.iy, [-99, 15, 20, 25, 30, 35, 40, 45, 99], labels=False)
def held(v, by): k = v.notna(); x = d[k]; m_ = v[k].groupby([x[c] for c in by], dropna=False).transform('mean'); return (v[k] - m_ + v[k].mean()).reindex(d.index)
E = {'exit speed at 20 to 40': d.ev.where(d.la.between(20, 40)), '95+ at 8 to 40': (100. * (d.ev >= 95)).where(d.la.between(8, 40)), '95+, all balls': 100. * (d.ev >= 95), 'share of the most, all': 100 * d.q, 'share of the most, 8 to 40': (100 * d.q).where(d.la.between(8, 40)), 'pulled 15+ degrees at 20 to 40': (100. * (d.sp > 15)).where(d.la.between(20, 40) & d.sp.notna())}
print('side of the field known for %.0f %%\n%-32s %14s %14s %14s %14s %14s %14s' % (100 * d.sp.notna().mean(), 'a SD of angle, bat speed held', 'as it is', 'place, type', 'depth', 'side', 'all three', 'a year apart'))
for n, v in E.items(): print('%-32s' % n, ' '.join('%14s' % fm(x) for x in (per(d, v), per(d, held(v, ['pl'])), per(d, held(v, ['dep'])), per(d, held(v, ['side'])), per(d, held(v, ['pl', 'dep', 'side'])), per(d, v, diff=True))))
# steep swingers beside other traits: is it the angle, or who swings so?
T = m[(m.bat_speed >= 50)].groupby(['id', 'y']).agg(miss=('whiff', 'mean'), tilt=('swing_path_tilt', 'mean'), length=('swing_length', 'mean'), dirn=('attack_direction', 'mean')); A2 = A.join(T); print('\nWith another trait of the hitter held too:')
import mlb22; mlb22.A = A2
for n in ('exit speed at 20 to 40', '95+ at 8 to 40', 'share of the most, all'): print('   %-28s' % n, '  '.join('%s %s' % (c, fm(per(d, E[n], X=('aa', 'bat', c)))) for c in ('miss', 'tilt', 'length', 'dirn')))
print('\nBy launch, share of the most a SD:'); L = [-90, -30, -15, 0, 8, 15, 20, 25, 30, 35, 40, 50, 90]
for a, b_ in zip(L, L[1:]): k = d.la.between(a, b_, 'left'); print('   %d to %d: %s   95+ %s' % (a, b_, fm(per(d, (100 * d.q).where(k))), fm(per(d, (100. * (d.ev >= 95)).where(k)))))
