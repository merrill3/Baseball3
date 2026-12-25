# How much the misses hang on the spread of the swing: points of misses (and of fouls of contact) for 1 % more spread, on one arm's own swings, with groups of the swing's numbers put back to today's one at a time. 10 of Velocity widen the spread by 4.3 % at SWING.veloSd 2.7, 10 of Raw Power by 6.2 %.   SCR=.. ARM=j4 SEEDS=116,117 python3 sens.py
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); os.environ.setdefault('ARM', 'j4'); import fitj as F; from fitj import *
T0 = read({'SWING.fairShare': {**{t: 1. for t in T}, 'two': 1.}, 'SWING.noStrike': 1.062, 'SWING.oneStrike': .971, 'SWING.twoStrike': [.7825, 1]}); G = dict(path=['at', 'height', 'rise'], edges=['inside', 'outside', 'up', 'low', 'lowFast', 'round', 'xSI', 'xFC'], reach=['r' + t for t in T], strikes=['s0', 's1', 's2'], fouls=['FF', 'SC', 'X', 'two', 'one', 'off'], call=['call'])
def look(n, p):
    m, f, *_ = model(p); q = {**p, **{k: p[k] + .02 for k in ('s0', 's1', 's2')}}; m1, f1, *_ = model(q); dm = (m1 - m) / 2 * 100; two = d['s'] == 2; print('%-34s misses %.1f %%, with two strikes %.1f; 1 %% more spread: %+.3f points, with two strikes %+.3f; as a share of the misses %.2f; in play %+.3f; fastballs %+.3f, the rest %+.3f' % (n, 100 * m.mean(), 100 * m[two].mean(), dm.mean(), dm[two].mean(), dm.mean() / (100 * m.mean()) * 100, ((-m1 - f1 + m + f) / 2 * 100).mean(), dm[d['t'] < 3].mean(), dm[d['t'] >= 3].mean()))
look('j4', q0)
for k, v in G.items(): look('j4, ' + k + " today's", {**q0, **{x: T0[x] for x in v}})
look("j4, all today's", T0)
for k, v in G.items(): look('today, ' + k + " j4's", {**T0, **{x: q0[x] for x in v}})
look("today, path and edges j4's", {**T0, **{x: q0[x] for x in G['path'] + G['edges']}}); look("today, reach and strikes j4's", {**T0, **{x: q0[x] for x in G['reach'] + G['strikes']}}); look("today, edges, reach and strikes j4's", {**T0, **{x: q0[x] for x in G['edges'] + G['reach'] + G['strikes']}})
