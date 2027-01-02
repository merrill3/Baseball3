# The replay checker's own numbers for report 756's part 3 and the attack questions. Counts and shares only.   python3 -I -B -W ignore own2.py
import sys, glob, json, subprocess
import numpy as np, pandas as pd
SEEDS = (631, 632, 633, 634); D = '/root/w/n738'
q = pd.read_pickle('/root/w/r738.pkl'); m = q[q.occ == 7].copy()
sp = pd.concat([pd.read_csv(f, encoding='utf-8-sig', usecols=['player_id', 'sprint_speed']).assign(y=int(f[-8:-4])) for f in sorted(glob.glob('/root/w/sprint-*.csv'))]).drop_duplicates(['player_id', 'y'])
m = m.merge(sp.rename(columns={'player_id': 'on_3b', 'sprint_speed': 'v3'}), on=['on_3b', 'y'], how='left').merge(sp.rename(columns={'player_id': 'batter', 'sprint_speed': 'vb'}), on=['batter', 'y'], how='left')
M = pd.DataFrame(dict(y=m.y.values, outs=m.outs_when_up.values, ev=m.launch_speed.values, pos=m.hit_location.values, hout=(m.x3 == 4).values, nout=m.got.values, first=m['first'].values, err=m.err.values, v3=m.v3.values, vb=m.vb.values))
P = json.loads(subprocess.run(['node', '-e', "const {loadCore}=require('/root/w/c738/tools/lib/load.js');const B=loadCore();console.log(JSON.stringify(B.teams.list.map((t,i)=>[i,t.park.name||t.park])))"], capture_output=True, text=True).stdout)
BAD = [i for i, n in P if n in ('Parc du Vieux-Port', 'Arroyo Field')]
def ours(a):
    o = []
    for s in SEEDS:
        x = np.fromfile('%s/%s-%d.h3' % (D, a, s), dtype='<f4').reshape(-1, 30).astype('f8')
        o.append(pd.DataFrame(dict(y=s, outs=x[:, 0], occ=x[:, 1], pos=x[:, 4], lost=x[:, 9], ch=x[:, 20], ev=np.round(x[:, 22], 1), la=x[:, 23], e3=x[:, 25], code=x[:, 27], park=x[:, 28])))
    z = pd.concat(o, ignore_index=True); n0 = len(z); z = z[(z.la < 9.5) & ~z.park.isin(BAD)]; n1 = len(z); z = z[z.occ == 7].reset_index(drop=True)
    z['hout'] = (z.ch == 4) & (z.e3 == 0); z['safeH'] = (z.ch == 4) & (z.code == 1) & (z.e3 != 0); z['d2'] = (z.code == 2) & ~z.hout; return z, n0, n1
H, n0, n1 = ours('home'); J, _, _ = ours('joined4')
i = M.v3.notna() & M.vb.notna(); print('MLB: runner speed known on %d of %d, both speeds %d; thirds cut at %.1f and %.1f ft/s (738 printed 26.8, 28.0)' % (M.v3.notna().sum(), len(M), i.sum(), *M.v3[i].quantile([1 / 3, 2 / 3]).values))
x = M[M.hout & (M['first'] != 4)]; print('MLB outs at home whose first throw is not home (9): first throw read as %s' % x['first'].fillna(-9).astype(int).value_counts().to_dict(), '(-9: not read)')
print('MLB first throw home by what came of it: out at home %d, named error at home %d, other %d; first throw not read %d, of them an out was made on %d' % ((M.hout & (M['first'] == 4)).sum(), ((M['first'] == 4) & ~M.hout & (M.err == 'h')).sum(), ((M['first'] == 4) & ~M.hout & (M.err != 'h')).sum(), M['first'].isna().sum(), (M['first'].isna() & (M.nout > 0)).sum()))
print('ours (candidate): rows in the file %d, after launch and parks %d, loaded %d; a season holds 28 clubs\' home games' % (n0, n1, len(H)))
for o, nm in ((0, 'none out'), (1, 'one out')):
    a = H[H.outs == o]; b = M[M.outs == o]; j = J[J.outs == o]
    print('%s: home first with our all-safe throws in %.1f (joined4 %.1f); MLB named %.1f, with .44 of its choices %.1f, with all %.1f' % (nm, 100 * (a.ch == 4).mean(), 100 * (j.ch == 4).mean(), 100 * (b['first'] == 4).mean(), 100 * ((b['first'] == 4).sum() + .44 * (b['first'] == -1).sum()) / len(b), 100 * b['first'].isin((4, -1)).mean()))
    t = a[a.ch == 2]; u = b[b['first'] == 2]; d2m = (~b.hout) & (b.nout > 1)
    print('   first throw to second: ours %.1f, MLB %.1f of 100; of those two outs: ours %.0f (of %d), MLB %.0f (of %d)' % (100 * len(t) / len(a), 100 * len(u) / len(b), 100 * t.d2.mean(), len(t), 100 * d2m[u.index].mean(), len(u)))
    print('   first throw to first (a single left out): ours %.1f, MLB %.1f' % (100 * ((a.ch == 1) & (a.code != 3)).mean(), 100 * (b['first'] == 1).mean()))
    pa = a.d2.mean(); pb = d2m.mean(); ea = (pa * (1 - pa) / len(a)) ** .5; eb = (pb * (1 - pb) / len(b)) ** .5
    ya = np.array([a[a.y == s].d2.mean() for s in SEEDS]); yb = np.array([d2m[b.y == s].mean() for s in sorted(b.y.unique())]); sa = ya.std(ddof=1) / 2; sb = yb.std(ddof=1) / 3 ** .5
    print('   two elsewhere: ours %.2f, MLB %.2f; chance errors %.2f, %.2f; seasons\' own %.2f, %.2f; gap by chance errors %+.2f, by the larger of the two %+.2f, by the seasons\' own %+.2f' % (100 * pa, 100 * pb, 100 * ea, 100 * eb, 100 * sa, 100 * sb, (pa - pb) / np.hypot(ea, eb), (pa - pb) / np.hypot(max(ea, sa), max(eb, sb)), (pa - pb) / np.hypot(sa, sb)))
    for p, nm2 in ((3, 'first base'), (4, 'second'), (6, 'short'), (5, 'third'), (1, 'pitcher')):
        print('   two elsewhere of 100 of %s\'s balls: ours %.0f (of %d), joined4 %.0f, MLB %.0f (of %d)' % (nm2, 100 * a[a.pos == p].d2.mean(), (a.pos == p).sum(), 100 * j[j.pos == p].d2.mean(), 100 * d2m[b.pos == p].mean(), (b.pos == p).sum()))
a = H[(H.outs == 1) & (H.ev >= 95)]; b = M[(M.outs == 1) & (M.ev >= 95)]; pa = ((a.ch == 4) & ~a.safeH).mean(); pb = (b['first'] == 4).mean()
print('one out, 95 mph up: home first named %.1f (of %d) against %.1f (of %d), %+.1f errors; two elsewhere %.0f against %.0f' % (100 * pa, len(a), 100 * pb, len(b), (pa - pb) / (pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b)) ** .5, 100 * a.d2.mean(), 100 * ((~b.hout) & (b.nout > 1)).mean()))
h = H[H.ch == 4]; print('outs at home: loaded plays a league-season ours %.0f, MLB %.0f; thrown home %.1f of 100 (MLB with .44: %.1f); out on %.1f of 100 thrown (MLB %.1f with .44, %.1f named only); errors on our throws home %d of %d' % (len(H) * 30 / 112, len(M) * 30 / 87, 100 * len(h) / len(H), 100 * ((M['first'] == 4).sum() + .44 * (M['first'] == -1).sum()) / len(M), 100 * h.hout.mean(), 100 * (M.hout & (M['first'] == 4)).sum() / ((M['first'] == 4).sum() + .44 * (M['first'] == -1).sum()), 100 * (M.hout & (M['first'] == 4)).sum() / (M['first'] == 4).sum(), (h.code == 4).sum(), len(h)))
print('a ball not held clean (lost > 0), of 100 loaded plays: candidate %.1f, joined4 %.1f; of 100 first choices home: candidate %.1f, joined4 %.1f' % (100 * (H.lost > 0).mean(), 100 * (J.lost > 0).mean(), 100 * (H[H.ch == 4].lost > 0).mean(), 100 * (J[J.ch == 4].lost > 0).mean()))
# MLB outs at home counted only where the first throw went home (as ours can only be): the three speed rows and the season count
c = M.v3[i].quantile([1 / 3, 2 / 3]).values; hh = M.hout & (M['first'] == 4)
print('MLB out at home by thirds, every out at home: %s; only where the first throw was home: %s; a league-season %.1f against %.1f' % (' '.join('%.1f' % (100 * M.hout[k].mean()) for k in (i & (M.v3 <= c[0]), i & (M.v3 > c[0]) & (M.v3 <= c[1]), i & (M.v3 > c[1]))), ' '.join('%.1f' % (100 * hh[k].mean()) for k in (i & (M.v3 <= c[0]), i & (M.v3 > c[0]) & (M.v3 <= c[1]), i & (M.v3 > c[1]))), M.hout.sum() * 30 / 87, hh.sum() * 30 / 87))
