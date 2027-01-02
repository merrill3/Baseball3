# independent loader: MLB touched balls from raw CSVs; ours from raw f32 (+ session's paid ev from o749.pkl). Counts only.
import glob, numpy as np, pandas as pd, os
from multiprocessing import Pool
S = '/tmp/claude-0/s/436410762147/scratchpad/v750/pay/'
C = 'game_pk game_year at_bat_number pitch_number batter des description stand home_team launch_speed launch_angle hc_x hc_y attack_angle attack_direction swing_path_tilt swing_length intercept_ball_minus_batter_pos_y_inches intercept_ball_minus_batter_pos_x_inches plate_x plate_z release_speed bat_speed balls strikes pitch_type'.split()
def rd(f):
    d = pd.read_csv(f, low_memory=False, encoding='utf-8-sig', usecols=C)
    d['bunt'] = d.des.fillna('').str.lower().str.contains('bunt')
    return d.drop(columns='des')
def mlb():
    p = S + 'mlb.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L = []
    with Pool(4) as P:
        for k in ('bip', 'foul'):
            d = pd.concat(P.map(rd, sorted(glob.glob('/root/w/%s/%s-*.csv' % (k, k)))), ignore_index=True)
            n0 = len(d); d = d.drop_duplicates(['game_pk', 'at_bat_number', 'pitch_number']); d['fair'] = k == 'bip'
            print(k, 'rows', n0, 'after dedupe', len(d), 'labels', d.description.value_counts().to_dict(), 'bunts', int(d.bunt.sum()))
            L.append(d[~d.bunt] if k == 'bip' else d[(d.description == 'foul') & ~d.bunt])
    d = pd.concat(L, ignore_index=True); d = d[d.home_team != 'COL'].reset_index(drop=True)
    R = (d.stand == 'R').values; s = np.where(R, -1., 1.); pt = d.pitch_type.fillna('')
    m = pd.DataFrame(dict(y=d.game_year.values, game=d.game_pk.values, fair=d.fair.values, R=R, mph=d.release_speed.values, ins=d.plate_x.values * s, z=d.plate_z.values,
                          bs=d.bat_speed.values, sl=d.swing_length.values, aa=d.attack_angle.values, ad=-d.attack_direction.values, tilt=d.swing_path_tilt.values,
                          dep=d.intercept_ball_minus_batter_pos_y_inches.values, depx=d.intercept_ball_minus_batter_pos_x_inches.values, la=d.launch_angle.values, ev=d.launch_speed.values,
                          balls=d.balls.values, st=d.strikes.values))
    m['kind'] = np.where(pt.isin(['FF', 'SI', 'FC']), 0, np.where(pt.isin(['CH', 'FS', 'FO', 'SC']), 2, 1))
    m['who'] = pd.factorize(d.batter)[0]; m['unit'] = m.who * 2 + R
    m.to_pickle(p); return m
NM = 'route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm'.split()
def ours():
    p = S + 'ours.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L = []
    for s in (631, 632, 633, 634):
        a = np.fromfile('/root/w/s749/joined3-%d.f32' % s, 'f4').reshape(-1, 41).astype(float); d = pd.DataFrame(a, columns=NM); d['y'] = s; L.append(d)
    o = pd.concat(L, ignore_index=True)
    q = pd.read_pickle('/root/w/o749.pkl')  # session's table: same rows in the same order; take only its paid exit speed for glanced balls
    assert len(q) == len(o)
    ok = (o.route >= 3).values
    print('ours rows', len(o), 'routes', o.route.round().astype(int).value_counts().sort_index().to_dict())
    print('session table vs raw: max |bs gap| %.4f, max |as-written ev gap| %.4f, on-field paid==raw max gap %.4f' % (np.abs(q.bs.values - o.bs.values).max(), np.nanmax(np.abs(q.evw.values - o.ev.values)), np.abs(q.ev.values - o.ev.values)[ok].max()))
    o['evw'] = o.ev; o['ev'] = np.where(ok, o.ev, q.ev.values)
    o = o[o.high != 1].reset_index(drop=True)
    o['R'] = o.R == 1; o['fair'] = o.route >= 6; o['gl'] = o.route <= 2; t = o.type.round().astype(int)
    o['kind'] = np.where(t.isin([0, 1, 2]), 0, np.where(t.isin([6, 7]), 2, 1)); o['who'] = o.who.astype(int)
    o['unit'] = pd.factorize(o.y * 1e5 + o.who * 2 + o.R)[0]
    o = o[['y', 'game', 'route', 'fair', 'gl', 'R', 'mph', 'ins', 'z', 'bs', 'dv', 'dvT', 'aa', 'ad', 'dep', 'la', 'ev', 'evw', 'kind', 'who', 'unit', 'hz', 'tm']]
    o.to_pickle(p); return o
if __name__ == '__main__':
    m = mlb(); o = ours()
    print('MLB fair', int(m.fair.sum()), 'foul', int((~m.fair).sum()), 'batters', m.who.nunique())
    for nm, f in (('fair', m.fair), ('foul', ~m.fair)):
        x = m[f]; print(nm, 'missing of 100: bat speed %.1f, exit speed %.1f, launch %.1f, depth %.1f, swing length %.1f | exit speed missing among bat speed present %.1f' % (100 * x.bs.isna().mean(), 100 * x.ev.isna().mean(), 100 * x.la.isna().mean(), 100 * x.dep.isna().mean(), 100 * x.sl.isna().mean(), 100 * x.ev[x.bs.notna()].isna().mean()))
    print('ours n', len(o), 'fair', int(o.fair.sum()), 'glanced', int(o.gl.sum()), 'seasons', o.y.value_counts().sort_index().to_dict())
