# 7b2w: our seasons from rec638.js's .ev files, as the same tables as MLB's.
#   python3 -I -W ignore ours638.py ARM-631.ev ARM-632.ev ...   (one arm's four seasons)
import sys, json, collections, numpy as np, pandas as pd, importlib.util as iu, os
from concurrent.futures import ProcessPoolExecutor as Pool
H = os.path.dirname(os.path.abspath(__file__))
GR = np.array([[.11692,.13666,.16726,.22300,.31381],[.02658,.03769,.05384,.07034,.13998],[.00095,.00552,.01987,.05338,.12841],[0,0,.004,.02354,.08484],[.00328,.00211,.00502,.0201,.09042]])
SZ, HW = 1.7208, 0.8333
def cell(x, z):
    if abs(x) <= 1 and 1.5 <= z <= 3.5: return None
    return int(np.searchsorted([-1.5,-1,-.5,0], z - SZ, side='right')), int(np.searchsorted([0,.5,1,1.5], abs(x) - HW, side='right'))
def season(f):
    P = []; n = collections.Counter(); pit = collections.defaultdict(lambda: [0, 0, 0]); cat = collections.defaultdict(lambda: [0, 0, 0])  # [outs, wp, pb]
    for line in open(f):
        G = json.loads(line); n['games'] += 1; log = G['log']; b = [None]*3; hf = None; last = None; o = 0
        for side in G['P']:
            for pid, outs, r, er, wpn in side: pit[pid][0] += outs; n['R'] += r; n['ER'] += er
        fielding_c = G['c']
        for s, c in enumerate(G['c']): cat[c][0] += sum(p[1] for p in G['P'][s])
        for e in log:
            if (e['i'], e['h']) != hf: hf = (e['i'], e['h']); b = [None]*3; o = 0
            k = e['e']
            if k == 'sub': continue
            if k == 'half': continue
            if k == 'placed': b[e['base']-1] = e['r']; continue
            if k == 'pitch':
                on = any(b); balls, strikes = map(int, e['c'].split('-')); r = e['r']
                elig = on and ((r == 'B' and balls < 3) or (r in 'CS' and strikes < 2))
                n['pitches'] += 1
                if on and r == 'S' and strikes == 2: pass
                last = None
                if elig:
                    c = cell(e['x'], e['z']); last = len(P)
                    P.append([c[0] if c else -1, c[1] if c else -1, GR[c] if c else 0.0, e['t'], e['c'], 0, 0])
                if strikes == 2 and r in 'CS' and (not b[0] or o == 2) and e['z'] - SZ < -1: n['dirt3'] += 1
                continue
            if k in ('wp', 'pb'):
                if last is None: n['orphan'] += 1
                else: P[last][5 if k == 'wp' else 6] = 1
                last = None
                pit[e['p']][1 if k == 'wp' else 2] += 1; cat[e.get('c') or fielding_c[1 - e['h']]][1 if k == 'wp' else 2] += 1
                n[k] += 1; n['two'] += any(to is None for to in [])  # every runner moves one base
                b = list(e['to']); continue
            if k in ('sb', 'cs', 'adv'):
                if k in ('sb', 'cs'): n['stealtry'] += 1
                if k == 'cs': b[e['from']-1] = None; o = e['o']; continue
                t = e['from'] if k == 'sb' else e['to'] - 1; b[e['from']-1] = None
                if t < 3: b[t] = e['r']
                continue
            if k in ('bk', 'poe', 'sbe'):
                n[k] += 1; b = list(e['to']); continue
            if k == 'pa':
                if e.get('k3'): n['k3'] += 1
                if any(b) and o < 2: n['dpchance'] += bool(b[0])
                if e.get('tag') == 'dp' or e['res'] == 'GIDP': n['gidp'] += 1
                b = list(e['bs']); o = e['o']; continue
            n['other:' + k] += 1
    return f, P, n, dict(pit), dict(cat)
def load(files):
    with Pool(4) as p: return list(p.map(season, files))
if __name__ == '__main__':
    for f, P, n, pit, cat in load(sys.argv[1:]):
        g = sum(x[2] for x in P); print(os.path.basename(f), 'games', n['games'], 'rule pitches a team-game %.2f' % (len(P)/2/n['games']), 'grid at 1 %.4f' % (g/2/n['games']), 'played WP+PB %.4f' % ((n['wp']+n['pb'])/2/n['games']), dict(n))
