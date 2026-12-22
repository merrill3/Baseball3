# R2.4a: gates 1 to 4 and the season parts of 6 on engine seasons (fork.md section 5). Files are season.js's.
# python3 -I gates.py MLB.json 'HEAD-*.json' 'BUILD-*.json' [OUT.json]   (DRAWS=n in the environment: fewer bootstrap draws while fitting)
import glob, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reads as R
D = int(os.environ.get('DRAWS', '1000'))
HMLB = dict(all=(.953, 1.503), FF=(1.182, 2.076), SI=(.656, 1.81), FC=(-.766, 1.221), SL=(-.345, 1.012), CU=(.099, 1.95), CH=(.526, 2.359), FS=(-2.198, 1.605))


def side(pat):
    J = [json.load(open(f)) for f in sorted(glob.glob(pat))]
    U = [u for j in J for u in j['units']]
    o = dict(files=len(J), ride=R.slope(U, 'FF', *R.RIDE, draws=D), rideSI=R.slope(U, 'SI', *R.RIDE, draws=D), vaa=R.slope(U, 'FF', 'vaa', ('v',), draws=D), types={})
    for t in R.TYPES:
        o['types'][t] = dict(sp=R.spread(U, t, D), ivb=R.shape(U, t, 'ivb', D), hb=R.shape(U, t, 'hb', D),
                             lg=100 * sum(u['wh'] for u in U if u['t'] == t) / sum(u['sw'] for u in U if u['t'] == t),
                             la=sum(u['la'] * u['bip'] for u in U if u['t'] == t and u['bip']) / sum(u['bip'] for u in U if u['t'] == t))
    if any(u['seam'] for u in U) and any('playC' in (j['levers'] or '') for j in J) or os.environ.get('SEAM'):
        o['seam'] = {t: R.slope(U, t, *R.SEAM, draws=D) for t in R.TYPES}
        o['seamSD'] = {t: float(np.std([u['seam'] for u in U if u['t'] == t])) for t in R.TYPES}
    o['line'] = {k: float(np.mean([j['line'][k] for j in J])) for k in J[0]['line'] if k != 'mix' and isinstance(J[0]['line'][k], (int, float))}
    o['mix'] = {t: float(np.mean([j['line']['mix'][t] for j in J])) for t in R.TYPES}
    o['hanger'] = {t: float(np.mean([j['hanger'][t] for j in J])) for t in HMLB}
    o['seeds'] = [{**{k: j['line'][k] for k in ('league.runs', 'league.hr', 'league.k_pct', 'league.bb_pct', 'whiff', 'babip')}, 'seed': j['seed']} for j in J]
    return o


def judge(M, H, B):
    out, ok = [], lambda x: 'pass' if x else 'MISS'
    a, m = B['ride'], M['FF']['ride']
    out.append(('1 ride', f"{a['b']:.2f} +- {a['se']:.2f} (head {H['ride']['b']:.2f}) [{m['lo']:.2f}, {m['hi']:.2f}]", ok(m['lo'] <= a['b'] <= m['hi'])))
    for t in R.TYPES:
        b, h, m = B['types'][t]['sp'], H['types'][t]['sp'], M[t]['spread']
        band = max(.15 * m['sd'], 2 * math.hypot(b['se'], m['se']))
        bandH = max(.15 * m['sd'], 2 * math.hypot(h['se'], m['se']))
        d, dh = abs(b['sd'] - m['sd']), abs(h['sd'] - m['sd'])
        p = d <= band or (dh > bandH and d <= dh)
        out.append((f'2 spread {t}', f"{b['sd']:.2f} (head {h['sd']:.2f}, MLB {m['sd']:.2f}) band {m['sd']-band:.2f}-{m['sd']+band:.2f}" + (' [no farther than the head]' if p and d > band else ''), ok(p)))
    for t in R.TYPES:
        for k in ('ivb', 'hb'):
            b, h = B['types'][t][k], H['types'][t][k]
            r, se, dm = b['sd'] / h['sd'] - 1, math.hypot(b['se'], h['se']), b['mean'] - h['mean']
            s5, s2 = abs(r) <= .05, abs(b['sd'] - h['sd']) <= 2 * se
            out.append((f'3 {t} {k}', f"SD {b['sd']:.2f} / {h['sd']:.2f} ({100*r:+.1f} %), mean {dm:+.2f}" + ('' if s5 or not s2 else ' [inside 2 SE]'), ok((s5 or s2) and abs(dm) <= .2)))
    if 'seam' in B:
        for t in ('FF', 'SL'):
            b, m = B['seam'][t], M[t]['seam']
            out.append((f'4 seam {t}', f"{b['b']:+.2f} +- {b['se']:.2f} [{m['lo']:+.2f}, {m['hi']:+.2f}]", ok(m['lo'] <= b['b'] <= m['hi'])))
    for t, (lo, hi) in HMLB.items():
        b, h = B['hanger'][t], H['hanger'][t]
        out.append((f'6 hanger {t}', f"{b:.2f} (head {h:.2f}) [{lo}, {hi}]", ok(lo <= b <= hi) if lo <= h <= hi else 'head outside'))
    for k, lo, hi in (('league.runs', 4.3, 4.6), ('league.hr', 1.049, 1.231), ('league.k_pct', 21.85, 23.15)):
        out.append((f'6 {k}', f"{B['line'][k]:.3f} (head {H['line'][k]:.3f}) [{lo}, {hi}]", ok(lo <= B['line'][k] <= hi)))
    for k in ('league.bb_pct', 'whiff', 'babip'):
        out.append((f'6 {k}', f"{B['line'][k]:.4f} (head {H['line'][k]:.4f}, {B['line'][k]-H['line'][k]:+.4f})", 'drift'))
    return out


if __name__ == '__main__':
    M, H, B = json.load(open(sys.argv[1])), side(sys.argv[2]), side(sys.argv[3])
    J = judge(M, H, B)
    for x in J:
        print(' | '.join(x))
    lv = lambda t: f"{t} {B['types'][t]['lg']:.2f} ({B['types'][t]['lg']-H['types'][t]['lg']:+.2f})"
    print('whiff % by type (less the head): ' + ', '.join(lv(t) for t in R.TYPES))
    print('mean LA less the head: ' + ', '.join(f"{t} {B['types'][t]['la']-H['types'][t]['la']:+.2f}" for t in R.TYPES) + ' | mix less the head: ' + ', '.join(f"{t} {B['mix'][t]-H['mix'][t]:+.2f}" for t in R.TYPES))
    print(f"read: VAA {B['vaa']['b']:.2f} (head {H['vaa']['b']:.2f}), SI ride {B['rideSI']['b']:.2f} (head {H['rideSI']['b']:.2f}), K % SD {B['line']['k_sd']:.2f} (head {H['line']['k_sd']:.2f}), SP pitches {B['line']['sp_pitches']:.1f} ({H['line']['sp_pitches']:.1f})")
    print('beyond 2.5 SD, % (build / MLB): ' + ', '.join(f"{t} {k} {B['types'][t][k]['out25']:.1f}/{M[t][k]['out25']:.1f}" for t in R.TYPES for k in ('ivb', 'hb')))
    if 'seamSD' in B:
        print('seam SD: ' + ', '.join(f"{t} {v:.2f}" for t, v in B['seamSD'].items()) + ' | seam slopes read: ' + ', '.join(f"{t} {v['b']:+.2f}" for t, v in B['seam'].items()))
    if len(sys.argv) > 4:
        json.dump(dict(judge=J, head=H, build=B), open(sys.argv[4], 'w'), indent=1)
