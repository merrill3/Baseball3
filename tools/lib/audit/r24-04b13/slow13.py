# The architect's clue (state.md 496f): do MLB's soft balls come off a hitter's own slow swings? By arithmetic: MLB's soft share in each launch band; the part off slow swings; and what is left when MLB's swings are weighted to OUR spread of bat speed about the hitter's own usual.
#   SCR=.. python3 slow13.py [k4:116,117,118,119]      makes SCR/swing13.pkl once (every MLB swing of 2024 to 2026 with a bat speed)
import sys, os, glob, gzip; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + '/../r24-04b12']; import numpy as np, pandas as pd; from multiprocessing import Pool; S = os.environ['SCR']
def rd(f):
    d = pd.read_csv(gzip.open(f), sep='\t', low_memory=False, usecols='batter game_date home_team inplay foul whiff bunt swing bat_speed launch_speed launch_angle pitch_type balls strikes'.split())
    for c in 'inplay foul whiff bunt swing bat_speed launch_speed launch_angle balls strikes'.split(): d[c] = pd.to_numeric(d[c], errors='coerce').astype(float)
    return d[(d.swing == 1) & (d.bunt != 1)]
if __name__ == '__main__':
    P = S + '/swing13.pkl'
    if not os.path.exists(P):
        with Pool(4) as p: d = pd.concat(p.map(rd, sorted(glob.glob(S + '/cache/pitches-*.gz'))), ignore_index=True)
        d['y'] = d.game_date.astype(str).str[:4].astype(int); d.to_pickle(P)
    M = pd.read_pickle(P); print('MLB swings %d, with a bat speed %.1f %%; balls in play with one %.1f %%' % (len(M), 100 * M.bat_speed.notna().mean(), 100 * M.bat_speed[M.inplay == 1].notna().mean()))
    import lib12; a, s = (sys.argv[1] if len(sys.argv) > 1 else 'k4:116,117,118,119').split(':'); O = lib12.ours(a, [int(x) for x in s.split(',')]); O = pd.DataFrame(dict(bs=O['bs'], g=O['hs'], inplay=O['ip'] * 1., ev=O['ev'], la=O['la'], wh=O['wh']*1., st=O['s']))
    M = M[M.bat_speed >= 30]; M = pd.DataFrame(dict(bs=M.bat_speed.values, g=(M.batter * 10 + M.y - 2020).values, inplay=M.inplay.values, ev=M.launch_speed.values, la=M.launch_angle.values, wh=M.whiff.values, st=M.strikes.values)); O = O[np.isfinite(O.bs)].copy()
    for d in (M, O): n = d.groupby('g').bs.transform('size'); d['x'] = np.where(n >= 100, d.bs - d.g.map(d[d.inplay == 1].groupby('g').bs.median()), np.nan)   # the median of the hitter's balls in play: a mean is pulled down by MLB's checked swings
    M, O = M[M.x.notna()], O[O.x.notna()]; Q = (.1, 1, 5, 10, 25, 50, 75, 90, 99)
    print('\nbat speed less the hitter\'s own median ball in play, percentiles ' + ' '.join('%6s' % q for q in Q) + '     sd')
    for n, d in (('MLB, all swings', M), ('ours', O), ('MLB, balls in play', M[M.inplay == 1]), ('ours', O[O.inplay == 1])): print('%-48s' % n + ' '.join('%6.1f' % v for v in np.percentile(d.x, Q)) + ' %6.2f' % d.x.std())
    m, o = M[(M.inplay == 1) & M.ev.notna() & M.la.notna()], O[O.inplay == 1]; B = [-99, -20, -16, -12, -10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 99]; c, co = np.digitize(m.x, B) - 1, np.digitize(o.x, B) - 1; w = (np.bincount(co, minlength=14) / len(o)) / np.maximum(np.bincount(c, minlength=14) / len(m), 1e-9); W = w[c]
    print('\nin 100 balls in play            MLB | off swings 8+ mph under own usual (share of them) | MLB at our spread of bat speed | ours | gap closed by the slow swings')
    for a, b in ((-91, -20), (-20, 0), (0, 10), (10, 20), (20, 35), (35, 50), (50, 91)):
        for lo, hi, n in ((0, 75, 'under 75 mph'), (75, 88, '75 to 88'), (88, 200, '88 or more')):
            k = ((m.la >= a) & (m.la < b) & (m.ev >= lo) & (m.ev < hi)).values; ko = ((o.la >= a) & (o.la < b) & (o.ev >= lo) & (o.ev < hi)).values; A, D, U = 100 * k.mean(), 100 * (k * W).sum() / W.sum(), 100 * ko.mean(); sl = 100 * (k & (m.x < -8).values).mean(); print('%4d to %3d, %-13s %8.2f | %6.2f (%3.0f %%) | %6.2f | %6.2f | %s' % (a, b, n, A, sl, 100 * sl / A, D, U, '%4.0f %%' % (100 * (A - D) / (A - U)) if abs(A - U) > .1 else '  -'))
    print('\nexit speed at 20 to 35 degrees, percentiles 5 10 25 50 75 90'); k = ((m.la >= 20) & (m.la < 35)).values; ko = ((o.la >= 20) & (o.la < 35)).values; q = (5, 10, 25, 50, 75, 90); ev, ww = m.ev.values[k], W[k]; i = np.argsort(ev); cw = np.cumsum(ww[i]) / ww.sum()
    print('MLB                     ' + ' '.join('%6.1f' % v for v in np.percentile(ev, q))); print('MLB at our bat spread   ' + ' '.join('%6.1f' % np.interp(v / 100, cw, ev[i]) for v in q)); print('ours                    ' + ' '.join('%6.1f' % v for v in np.percentile(o.ev[ko], q)))
