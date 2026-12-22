# R2.4a, after the reach stop: every reach point against the head on the same seeds: the lines it missed, and the noise of the lines that miss.
# python3 -I points.py MLB.json DIR POINT...   (DIR holds head-<seed>.json and <POINT>-<seed>.json, seeds 104-106)
import glob, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reads as R, gates as G
G.D = 200
M, d, S = json.load(open(sys.argv[1])), sys.argv[2], ('104', '105', '106')
head, H = G.side(f'{d}/head-10[456].json'), [json.load(open(f'{d}/head-{s}.json')) for s in S]
ids = lambda j: {(u['id'], u['t']): u for u in j['units']}
same, hang = {}, []
for p in sys.argv[3:]:
    B, J = G.side(f'{d}/{p}-10[456].json'), [json.load(open(f'{d}/{p}-{s}.json')) for s in S]
    j = G.judge(M, head, B); m = [x for x in j if x[2] == 'MISS']
    w = [json.load(open(f))['runs'] for f in sorted(glob.glob(f'{d}/w-{p}-10[456].json'))]
    print(f"{p}: ride {B['ride']['b']:.2f}, seam FF {B['seam']['FF']['b']:+.2f} SL {B['seam']['SL']['b']:+.2f}, Mastery's worth {np.mean(w):.3f} ({len(w)} seeds), CH hanger {B['hanger']['CH']:.2f}, runs {B['line']['league.runs']:.3f}, K % {B['line']['league.k_pct']:.2f} | missed: " + ('; '.join(x[0] + ' ' + x[1] for x in m) or 'none'))
    hang.append(B['hanger']['CH'])
    for t in R.TYPES:
        for k in ('ivb', 'hb'):
            x = [ids(b)[i][k] - u[k] for h, b in zip(H, J) for i, u in ids(h).items() if i[1] == t and i in ids(b)]
            same.setdefault((t, k), []).append((np.mean(x), B['types'][t][k]['mean'] - head['types'][t][k]['mean'], len(x)))
print(f'CH hanger over the points: mean {np.mean(hang):.2f}, SD {np.std(hang, ddof=1):.2f} (three seeds each); the head {head["hanger"]["CH"]:.2f}; the limit 2.359')
print('mean break less the head, the average point: the same pitchers on both sides | all units, as gate 3 reads it (SD between points)')
for (t, k), v in same.items():
    v = np.array(v); print(f'  {t} {k}: {v[:,0].mean():+.2f} ({v[:,0].std(ddof=1):.2f}) | {v[:,1].mean():+.2f} ({v[:,1].std(ddof=1):.2f}), about {v[:,2].mean():.0f} pitchers')
