# 7b2w part 1: MLB (mlb638.py) and, given .ev files of ours, our pitches: the grid at scale 1 against what happened.
#   python3 -I -W ignore part1.py [hbf1-623.ev ...] > out/part1.txt
import sys, json, re, pandas as pd, numpy as np
GR = np.array([[.11692,.13666,.16726,.22300,.31381],[.02658,.03769,.05384,.07034,.13998],[.00095,.00552,.01987,.05338,.12841],[0,0,.004,.02354,.08484],[.00328,.00211,.00502,.0201,.09042]])
SZ, HW = 1.7208, 0.8333
def cells(x, z):
    i = np.searchsorted([-1.5,-1,-.5,0], z - SZ, side='right'); j = np.searchsorted([0,.5,1,1.5], np.abs(x) - HW, side='right')
    core = (np.abs(x) <= 1) & (z >= 1.5) & (z <= 3.5); nan = np.isnan(x) | np.isnan(z)
    return i, j, core | nan
def grid(x, z):
    i, j, off = cells(x, z); return np.where(off, 0, GR[i, j])
P = pd.read_pickle('/root/w/m638.pkl'); R = pd.read_pickle('/root/w/r638.pkl'); K = pd.read_pickle('/root/w/k638.pkl')
P['g'] = grid(P.plate_x.values.astype(float), P.plate_z.values.astype(float))
i, j, off = cells(P.plate_x.values.astype(float), P.plate_z.values.astype(float)); P['row'] = i; P['col'] = j; P['core'] = off
G = R.groupby('y').gid.nunique(); tg = 2 * G
print('MLB, a team-game\n year   all WP+PB   on ball four / strike three / hit batter   mid at bat   (joined to a rule pitch)   grid at 1   rule pitches')
ev = R[R.wp | R.pb]; tot = {}
for y in (2024, 2025, 2026):
    e = ev[ev.y == y]; p = P[P.y == y]; q = e[~e.term]; t = e[e.term]
    print(' %d   %.4f (%d)      %.4f (%d; K %d, W %d, HP %d)        %.4f (%d)    %.4f (%d)          %.4f     %.2f' % (y, len(e)/tg[y], len(e), len(t)/tg[y], len(t), t.ev.str.startswith('K').sum(), t.ev.str.match('I?W').sum(), t.ev.str.startswith('HP').sum(), len(q)/tg[y], len(q), (p.wp|p.pb).sum()/tg[y], (p.wp|p.pb).sum(), p.g.sum()/tg[y], len(p)/tg[y]))
e = ev; q = e[~e.term]; n = tg.sum(); A = len(q)/n; g1 = P.g.sum()/n
print(' all    %.4f          terminal share %.1f of 100                     %.4f                               %.4f' % (len(e)/n, 100*e.term.mean(), A, g1))
print('\nRULE A: MLB mid-at-bat WP+PB / grid at 1 on MLB rule pitches = %.4f / %.4f = %.4f' % (A, g1, A/g1))
print('passed balls share: all %.3f, mid at bat %.3f' % (e.pb.mean(), q.pb.mean()))
print('MLB actual on rule pitches: in the core (the grid gives 0) %.1f of 100; no location %.1f' % (100*(P.wp|P.pb)[P.core].sum()/(P.wp|P.pb).sum(), 100*((P.wp|P.pb)&P.plate_x.isna()).sum()/(P.wp|P.pb).sum()))
def cellt(D, lab):
    d = D[~D.core]; h = d.wp | d.pb
    a = d.assign(h=h).groupby(['row','col']).agg(n=('h','size'), h=('h','sum'))
    T = (a.h / a.n).unstack(); print('\n%s: actual chance per non-core rule pitch, rows depth (deepest first), columns width (over the plate first)' % lab); print(T.round(4).to_string()); print('grid'); print(pd.DataFrame(GR).round(4).to_string())
    print('pitches a team-game by cell'); print((a.n / n).unstack().round(3).to_string())
cellt(P, 'MLB pooled')
# k3: MLB's batters on by a third strike that got away
k = e[e.ev.str.match(r'K') & (e.bat > 0)]
z = K.plate_z.values.astype(float) - SZ; dirt = z < -1
reach = len(k); elig = dirt.sum()
print('\nk3: batters on by a third strike that got away (K+WP, K+PB), a league-season %s; eligible dirt third strikes a season %.0f; chance %.4f' % ({y: round((k.y==y).sum()*2430/G[y]) for y in G.index}, elig*2430/G.sum(), reach/elig))
alt = e[e.ev.str.match(r'K') & e.ev.str.contains(r'B-')]
print('   (any K with WP or PB, the batter moving: %d; all K with WP/PB, batter on or not: %d)' % ((alt.bat>0).sum(), e.ev.str.startswith('K').sum()))
