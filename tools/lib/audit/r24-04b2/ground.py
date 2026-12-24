# Ground balls by type: MLB's by season, and what the aim point should do to ours, by arithmetic (target 7).   python3 -I ground.py CACHE OUT_DIR TODAY.json... -- AIMED.json...
# A ground ball leaves under 10 degrees, bunts left out: the shared card's definition, on both sides. Balls in play are weighted by MLB's own chance of a ball in play in each band. Launch angle moves SWING.heightLA (10) degrees a foot; the share of balls near the
# ground-ball line (10 degrees) is read from the stored cards: the liners' share over their 15 degrees. An estimate, not a season.
import sys, glob, json, re, os, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
T = ['FF','SI','FC','SL','ST','CU','CH','FS']; NAME = {t: t for t in T} | {'KC': 'CU', 'SV': 'CU', 'FO': 'FS'}; B = ['heart', 'shIn', 'shOut', 'chase', 'waste']; here = os.path.dirname(os.path.abspath(__file__))
def load(f): d = pd.read_csv(f, sep='\t', usecols=['pitch_type', 'zone', 'description', 'pitcher', 'launch_speed', 'launch_angle', 'bunt'], dtype={'pitch_type': str, 'zone': str, 'description': str}); d['y'] = int(re.search(r'pitches-(\d{4})', f).group(1)); return d
if __name__ == '__main__':
    cut = sys.argv.index('--'); today, aimed = ([json.load(open(f)) for f in q] for q in (sys.argv[3:cut], sys.argv[cut + 1:]))
    with ProcessPoolExecutor(4) as p: d = pd.concat([x for x in p.map(load, sorted(glob.glob(sys.argv[1] + '/pitches-20*.tsv.gz'))) if len(x)], ignore_index=True)
    d['t'] = d.pitch_type.map(NAME); d = d[d.t.notna()]; d['ip'] = d.description == 'hit_into_play'; g = d[d.ip & (d.bunt != 1) & d.launch_speed.notna() & d.launch_angle.notna()]; by = 100 * g.assign(gb=g.launch_angle < 10).groupby(['t', 'y']).gb.mean().unstack(); card = json.load(open(here + '/../rule/mlb-card.json'))['seasons']
    print('largest gap to the shared card, points', round(max(abs(by.loc[t, y] - card[str(y)][t]['ground']) for t in T for y in range(2021, 2027)), 2))
    r = d[d.y.isin([2024, 2025])].groupby(['t', 'zone']).ip.mean().unstack()[['heart', 'shadowIn', 'shadowOut', 'chase', 'waste']]
    se = g.groupby('t').apply(lambda q: q.assign(gb=q.launch_angle < 10).groupby(['pitcher', 'y']).gb.agg(['sum', 'count']), include_groups=False)
    E = [json.load(open(f)) for f in sorted(glob.glob(here + '/../r24-04b/out/seasons/build-1[12]*.json'))]; out = {}
    for i, t in enumerate(T):
        q = se.loc[t].reset_index(); P = q.pitcher.unique(); rng = np.random.default_rng(3); W = rng.multinomial(len(P), np.ones(len(P)) / len(P), 400); ix = pd.Series(range(len(P)), P)
        s = np.zeros((len(P), 6, 2)); np.add.at(s, (ix[q.pitcher].values, q.y.values - 2021), q[['sum', 'count']].values); bs = np.einsum('dp,pyk->dyk', W, s); f = lambda z, a: 100 * z[..., a, 0].sum(-1) / z[..., a, 1].sum(-1); al = s.sum(0)
        a, b = f(al, [0, 1, 2]), f(al, [3, 4, 5]); steady = bool(abs(a - b) <= max(.5, 2 * (f(bs, [0, 1, 2]) - f(bs, [3, 4, 5])).std())); ys = list(range(6)) if steady else [3, 4, 5]
        e = np.array([x['types'][t]['ground'] for x in E]); dens = np.mean([x['types'][t]['liner'] for x in E]) / 15
        h = lambda R: float(np.mean([sum(r.loc[t].iloc[k] * x['bandZ'][i][k][1] for k in range(5)) / sum(r.loc[t].iloc[k] * x['bandZ'][i][k][0] for k in range(5)) for x in R])); dz = h(aimed) - h(today)
        m = float(f(al, ys)); out[t] = dict(mlb=m, ci=np.percentile(f(bs, ys), [2.5, 97.5]).round(2).tolist(), seasons='2021-26' if steady else '2024-26', by_season=by.loc[t].round(2).tolist(), today=float(e.mean()), today_se=float(e.std(ddof=1) / len(e) ** .5), sd_season=float(e.std(ddof=1)), height_ft=dz, guess=float(e.mean() - 10 * dz * dens), use=float(np.mean([x['types'][t]['usage'] for x in E])))
        o = out[t]; print(t, f"MLB {m:.1f} {o['ci']} ({o['seasons']}) | today {o['today']:.1f} ({o['today']-m:+.1f}, SE {o['today_se']:.2f}) | in-play height {12*dz:+.1f} in -> about {o['guess']:.1f} ({o['guess']-m:+.1f})")
    u = np.array([out[t]['use'] for t in T]); print('mean plain miss, weighted by use: today', round(float(np.average([abs(out[t]['today'] - out[t]['mlb']) for t in T], weights=u)), 2), ' guess', round(float(np.average([abs(out[t]['guess'] - out[t]['mlb']) for t in T], weights=u)), 2)); json.dump(out, open(sys.argv[2] + '/ground.json', 'w'), indent=1)
