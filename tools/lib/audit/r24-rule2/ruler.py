# 2026 on the ruler of the seasons before it (state.md 501). Two things changed in Savant's 2026 files, both measured here:
#   1. plate_x and plate_z are taken at the MIDDLE of the plate (y = 8.5 in), not its front (17 in). The flight's own numbers (vx0..az, release point) give plate_z back to .003 ft at 17 in in 2023-25 and at 8.5 in in 2026: a four-seamer reads .06 ft lower, a curve .12.
#   2. sz_top is .20 ft lower for the same hitters. Each 2026 batter gets his own median edges of 2024 and 2025; a new one 2026's with the same hitters' mean shift.
#   python3 ruler.py CACHES OUT     OUT gets 2026's files with plate_x, plate_z at the front and the older edges; the other seasons as links
import sys, os, glob, numpy as np, pandas as pd
from multiprocessing import Pool
C, O = sys.argv[1:3]; F = lambda y: sorted(glob.glob('%s/pitches-%d-*.tsv.gz' % (C, y))); K = 'vx0 vy0 vz0 ax ay az plate_x plate_z sz_top sz_bot'.split()
def edges(f): return pd.read_csv(f, sep='\t', usecols=['batter', 'sz_top', 'sz_bot'])
def mend(a):
    f, R = a; s = pd.read_csv(f, sep='\t', dtype=str, keep_default_na=False); d = s[K].apply(pd.to_numeric, errors='coerce'); t0 = (-d.vy0 - np.sqrt(d.vy0**2 - 2 * d.ay * (50 - 17 / 12))) / d.ay; t1 = (-d.vy0 - np.sqrt(d.vy0**2 - 2 * d.ay * (50 - 8.5 / 12))) / d.ay
    for c, v, q in (('plate_x', 'vx0', 'ax'), ('plate_z', 'vz0', 'az')): n = d[c] - (d[v] * (t1 - t0) + .5 * d[q] * (t1**2 - t0**2)); s[c] = np.where(n.notna(), n.round(4).astype(str), s[c])
    e = s.batter.astype(int).map(R); ok = d.sz_top.notna()
    for i, c in enumerate(('sz_top', 'sz_bot')): s[c] = np.where(ok, e.str[i].round(3).astype(str), s[c])
    s.to_csv(O + '/' + os.path.basename(f), sep='\t', index=False, compression={'method': 'gzip', 'compresslevel': 1}); return len(s), int((d.plate_z.notna() & n.isna()).sum())
if __name__ == '__main__':
    os.makedirs(O, exist_ok=True)
    for y in range(2021, 2026):
        for f in F(y): g = O + '/' + os.path.basename(f); os.path.lexists(g) or os.symlink(os.path.realpath(f), g)
    with Pool(4) as P:
        E = {y: pd.concat(P.map(edges, F(y))).dropna().groupby('batter').median() for y in (2024, 2025, 2026)}; old = pd.concat([E[2024], E[2025]]).groupby(level=0).mean(); b = E[2026].index.intersection(old.index); sh = (old.loc[b] - E[2026].loc[b]).mean()
        R = E[2026] + sh; R.loc[b] = old.loc[b]; print('%d hitters, %d seen before; edges moved by top %+.3f bottom %+.3f ft' % (len(R), len(b), *sh)); r = P.map(mend, [(f, {k: tuple(v) for k, v in zip(R.index, R.values)}) for f in F(2026)]); print('pitches %d, place left as given %d' % tuple(np.sum(r, 0)))
