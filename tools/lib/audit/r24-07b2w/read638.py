# 7b2w part 4 to 6: the whole shapes, MLB each year beside each arm of ours.
#   python3 -I -W ignore read638.py FOLDER > out/read.txt   (FOLDER holds play638.sh's ARM-SEED.ev, arms hbf hbfw off offw, seeds 631-634)
import sys, os, numpy as np, pandas as pd, importlib.util as iu, collections
H = os.path.dirname(os.path.abspath(__file__))
def mod(n):
    s = iu.spec_from_file_location(n, H + '/' + n + '.py'); m = iu.module_from_spec(s); sys.modules[n] = m; s.loader.exec_module(m); return m
O = mod('ours638')
P = pd.read_pickle('/root/w/m638.pkl'); R = pd.read_pickle('/root/w/r638.pkl')
ARMS = 'hbf hbfw off offw'.split(); SEEDS = (631, 632, 633, 634)
T = 'FF SI FC SL ST CU CH FS'.split(); FOLD = dict(KC='CU', SV='CU', CS='CU', FO='FS', SC='FS')
cols = collections.OrderedDict()
def mlb_cell(D):
    x, z = D.plate_x.values.astype(float), D.plate_z.values.astype(float)
    i = np.searchsorted([-1.5,-1,-.5,0], z - O.SZ, side='right'); j = np.searchsorted([0,.5,1,1.5], np.abs(x) - O.HW, side='right'); core = (np.abs(x) <= 1) & (z >= 1.5) & (z <= 3.5) | np.isnan(x)
    return np.where(core, -1, i), np.where(core, -1, j)
P['row'], P['col'] = mlb_cell(P)
def rates(q):  # q: columns row col t count h (a wild pitch or passed ball)
    out = {}
    for name, key, keys in (('depth', 'row', [-1,0,1,2,3,4]), ('width', 'col', [-1,0,1,2,3,4]), ('kind', 't', T), ('count', 'c', sorted(set(q.c)))):
        g = q.groupby(key).h.agg(['mean', 'sum', 'size'])
        for k in keys:
            r = g.loc[k] if k in g.index else None
            out[(name, k)] = (0 if r is None else 1000*r['mean'], 0 if r is None else 100*r['sum']/q.h.sum(), 0 if r is None else 100*r['size']/len(q))
    return out
SH = {}; SUM = {}; SPREAD = {}
def pct(v): return tuple(np.percentile(v, [10, 50, 90])) + (max(v),) if len(v) else (0,0,0,0)
def spread(pit, cat):  # per unit-season: pit {(s,id): [outs, wp, pb]}
    a = np.array(list(pit.values()), float); b = np.array(list(cat.values()), float)
    q = a[a[:,0] >= 120]; c = b[b[:,0] >= 1200]
    return {'pitchers, all: wild pitches a season': (len(a), pct(a[:,1])), 'pitchers, 40 innings or more: wild pitches a season': (len(q), pct(q[:,1])), 'pitchers, 40 innings or more: per 9 innings': (len(q), pct(27*q[:,1]/q[:,0])),
            'catchers, 400 innings or more: WP+PB per 9 innings': (len(c), pct(27*(c[:,1]+c[:,2])/c[:,0])), 'catchers, 400 innings or more: passed balls a season': (len(c), pct(c[:,2]))}
# MLB
R['out_next'] = R.groupby(['gid','inn','half']).outs.shift(-1)
ends = R.out_next.isna(); walk = ends & (R.half == 1) & (R.inn >= 9)  # a walk-off's outs on the last play are unknown: taken as none
R.loc[ends, 'out_next'] = np.where(walk[ends], R.outs[ends], 3); R['made'] = (R.out_next - R.outs).clip(0, 3)
for y in (2024, 2025, 2026):
    e = R[R.y == y]; p = P[P.y == y].copy(); tg = 2*e.gid.nunique(); f = 4860/tg; w = e[e.wp | e.pb]
    p['h'] = p.wp | p.pb; p['t'] = p.pitch_type.replace(FOLD); p['c'] = p.balls.astype(int).astype(str) + '-' + p.strikes.astype(int).astype(str)
    lab = 'MLB %d' % y; SH[lab] = rates(p[['row','col','t','c','h']])
    SUM[lab] = dict(wppb=len(w)/tg, wp=e.wp.sum()/tg, pb=e.pb.sum()/tg, mid=(~w.term).sum()/tg, pbshare=w.pb.mean(), eligible=len(p)/tg, perpitch=1000*p.h.mean(), two=((w.two > 1) & w.ev.str.match('WP|PB')).sum()*f, k3=(e.ev.str.startswith('K') & (e.wp | e.pb) & (e.bat > 0)).sum()*f, bk=e.bk.sum()*f, poe=e.poe.sum()*f)
    pit = e.groupby('pit').agg(o=('made','sum'), w=('wp','sum'), pb=('pb','sum')); cat = e.groupby('cat').agg(o=('made','sum'), w=('wp','sum'), pb=('pb','sum'))
    SPREAD[lab] = spread({k: list(v) for k, v in zip(pit.index, pit.values)}, {k: list(v) for k, v in zip(cat.index, cat.values)})
for arm in ARMS:
    res = O.load(['%s/%s-%d.ev' % (sys.argv[1], arm, s) for s in SEEDS])
    per = []; spr = []; allq = []
    for f, Pn, n, pit, cat in res:
        q = pd.DataFrame(Pn, columns='row col g t c wp pb'.split()); q['h'] = (q.wp + q.pb) > 0; q['t'] = q.t.replace(FOLD); allq.append(q); tg = 2*n['games']; k = 4860/tg
        per.append(dict(wppb=(n['wp']+n['pb'])/tg, wp=n['wp']/tg, pb=n['pb']/tg, mid=(n['wp']+n['pb'])/tg, pbshare=n['pb']/(n['wp']+n['pb']), eligible=len(q)/tg, perpitch=1000*q.h.mean(), two=0, k3=n['k3']*k, bk=n['bk']*k, poe=n['poe']*k,
                        grid1=q.g.sum()/tg, runs=n['R']/tg, unearned=(n['R']-n['ER'])/tg, stealtry=n['stealtry']/tg, dpchance=n['dpchance']/tg, gidp=n['gidp']/tg, dirt3=n['dirt3']*k, orphan=n['orphan']))
        spr.append(spread(pit, cat))
    SH[arm] = rates(pd.concat(allq)); SUM[arm] = {k: np.mean([p[k] for p in per]) for k in per[0]}; SUM[arm]['seeds'] = per
    SPREAD[arm] = {k: (np.mean([s[k][0] for s in spr]), tuple(np.mean([s[k][1] for s in spr], axis=0))) for k in spr[0]}
labs = ['MLB 2024','MLB 2025','MLB 2026'] + ARMS
def row(name, key, fmt, who=labs): print('%-44s' % name + ''.join('%10s' % (fmt % SUM[l][key] if l in who else '') for l in labs))
print('%-44s' % '' + ''.join('%10s' % l for l in labs))
row('WP + PB a team-game', 'wppb', '%.4f'); row('  wild pitches', 'wp', '%.4f'); row('  passed balls', 'pb', '%.4f'); row('  of them mid at bat (ours: all)', 'mid', '%.4f'); row('passed balls, share of the two', 'pbshare', '%.3f')
row('rule pitches a team-game', 'eligible', '%.2f'); row('WP + PB per 1,000 rule pitches (joined)', 'perpitch', '%.3f'); row('a runner takes two bases, a league-season', 'two', '%.0f')
row('third strike gets away, batter on', 'k3', '%.1f'); row('balks a league-season', 'bk', '%.1f'); row('pickoff throws away', 'poe', '%.1f')
for k, nm, fmt in (('grid1','grid at 1 on our rule pitches, a team-game','%.4f'), ('runs','runs a team-game','%.3f'), ('unearned','unearned runs a team-game','%.3f'), ('stealtry','steals tried (SB + CS) a team-game','%.3f'), ('dpchance','PAs with first taken, under two out','%.3f'), ('gidp','grounded into double plays a team-game','%.3f'), ('dirt3','dirt third strikes, open first or two out','%.0f'), ('orphan','WP/PB not tied to a rule pitch','%.0f')):
    row(nm, k, fmt, ARMS)
print('\nby seed')
for a in ARMS:
    for k in ('wppb','k3','runs','stealtry','unearned','gidp','dpchance','pbshare'): print('  %-5s %-9s' % (a, k), ' '.join('%.4f' % p[k] for p in SUM[a]['seeds']))
NAMES = dict(depth=['core','< -1.5','-1.5..-1','-1..-.5','-.5..0','0 and up'], width=['core','over plate','0-.5 off','.5-1','1-1.5','1.5 and up'])
for t, (lab, i) in enumerate((('WP + PB per 1,000 rule pitches', 0), ('share of all WP + PB, of 100', 1), ('share of rule pitches, of 100', 2))):
    print('\n' + lab); print('%-24s' % '' + ''.join('%10s' % l for l in labs))
    for key in SH['MLB 2024']:
        name = NAMES[key[0]][key[1]+1] if key[0] in NAMES else str(key[1])
        print('%-24s' % (key[0] + ' ' + name) + ''.join('%10.2f' % SH[l].get(key, (0,0,0))[i] for l in labs))
print('\nspread across players, a season: units; 10th, 50th, 90th, top (ours: mean of four seasons)')
for k in SPREAD['MLB 2024']:
    print(k)
    for l in labs: n, v = SPREAD[l][k]; print('   %-9s %5.0f   ' % (l, n) + ' '.join('%7.2f' % x for x in v))
