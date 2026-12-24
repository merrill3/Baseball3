# Shared by step 4b5's scripts: 4b4's places and regions, 4b3's tables by count and distance, and the sums of one season.
#   Gates 1 to 3 (calls): by place alone (4b4's Calls), MLB 2025-26 off the edges, 2025 in a corner. Gates 4 to 6 (swings): 4b4's stored surface, 2024-25, unchanged.
#   Calls by count: 4b3's 'U' table (a level by count, type group and distance; a value by place), MLB 2025. Swings by count: its 'S' table, MLB 2024-25.
import sys, os, json, math, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../r24-04b3', H + '/../r24-04b4']
import lib as b4; import lib3; from lib3 import CNT, sg, keys, regions, rnd, DT, BOT, TOP
HW = lib3.HW; PLACE = [('1', 'off2', 'cs', 'c2526'), ('2', 'off1', 'cs', 'c2526'), ('3', 'inc', 'cs', 'c25'), ('4', 'off2', 'sw', 's4'), ('5', 'off1', 'sw', 's4'), ('6', 'inc', 'sw', 's4'), ('7a', 'chase', 'sw', 's4'), ('7b', 'zone', 'sw', 's4')]
def surfaces():
    J = json.load(open(H + '/surface.json')); K = json.load(open(H + '/../r24-04b4/surface.json')); o = {}
    for k in ('c2526', 'c25'): C = b4.Calls.__new__(b4.Calls); C.p = np.array([np.nan if x is None else x for x in J[k]]); o[k] = C
    S = b4.Swings.__new__(b4.Swings); S.A, S.B = np.array(K['level']), np.array(K['place']); S.sg = lambda x: 1 / (1 + np.exp(-x)); o['s4'] = S
    o['U'], o['S'] = (tuple(np.array(v) for v in J[k]) for k in ('U', 'S')); return o
def want(d, X):                                                        # MLB's rate at each pitch: the four place surfaces, the two by count
    K, _ = keys(d); w = {k: X[k].at(d) for k in ('c2526', 'c25', 's4')}; w['U'], w['S'] = (lib3.at(X, K, p) for p in 'US'); return w
def sums(d, w, sw=None, cs=None):                                      # [pitches, ours, MLB's] for every line; sw, cs: ours as chances instead of what happened (then a take counts by its chance)
    R = regions(d); prob = sw is not None; ps = sw if prob else d['sw'] * 1.; hb = 0 if prob else d['hb']; tk = (1 - ps) * (1 - hb); pc = cs if prob else d['cs'] * 1.; c = d['c']; o = {}
    for g, r, k, s in PLACE:
        m = R[r] & ~np.isnan(w[s])
        if k == 'cs': o[g] = [float(tk[m].sum()), float((tk * pc)[m].sum()), float((tk * w[s])[m].sum())]
        else: o[g] = [float(m.sum()), float(ps[m].sum()), float(w[s][m].sum())]
    b = lambda v, m=None: np.bincount(c if m is None else c[m], v if m is None else v[m], 12); one = np.ones(len(c))
    o['calls'] = np.array([b(tk), b(tk * pc), b(tk * w['U'])]).T.tolist(); z = R['zone']; o['in'], o['off'] = (np.array([b(one, m), b(ps, m), b(w['S'], m)]).T.tolist() for m in (z, ~z)); return o
def miss(v): v = np.asarray(v, float); return 100 * (v[..., 1] - v[..., 2]) / v[..., 0]
