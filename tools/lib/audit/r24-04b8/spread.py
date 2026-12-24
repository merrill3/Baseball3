# How far apart hitters truly are (points, chance taken out): hitter-seasons of 200 batters faced or more, the covariance of odd and even games. Chase: swings at pitches off the zone. The same code for MLB and for ours.
import numpy as np
def spread(d, lo=200):
    u, i = np.unique(d['bid'], return_inverse=True); n = np.bincount(i, d['pa'], len(u)); ok = n >= lo; h = d['gm'] % 2; o = {}
    for k, base, y in (('chase sd', d['off'], d['sw']), ('K sd', d['pa'], d['evt'] == 3)):
        r = [np.bincount(i, base & y & (h == q), len(u))[ok] / np.maximum(1, np.bincount(i, base & (h == q), len(u))[ok]) for q in (0, 1)]; o[k] = round(100 * max(0, np.cov(*r)[0, 1]) ** .5, 3)
    return o
