# 476's nine checks that went pass to miss, on three seeds, today and the build.   python3 ladders.py DIR   (DIR/hu|bu-SEED-bat|pitch.json)
import json, sys
D = sys.argv[1]; NINE = [('bat', x) for x in ('L1.raw_power.maxev', 'L1.launch.la_sd', 'G-SQ residual')] + [('pitch', x) for x in ('P6.sep.fe.whiff.2025', 'X3 FF_whiff_steep', 'X3 SI_popup_gap', 'R21f.eff_link.SL_v', 'R21f.eff_link.FS_h', 'R21f.hanger.SL')]
def rows(f):
    out = {}
    def go(x):
        if isinstance(x, dict):
            if 'verdict' in x and 'id' in x: out.setdefault(x['id'] if 'stat' not in x or x['id'] not in out else x['id'] + ' ' + str(x['stat']), x)
            for v in x.values(): go(v)
        elif isinstance(x, list): [go(v) for v in x]
    go(json.load(open(f))); return out
S = (58, 64, 65); R = {(a, s, l): rows(f'{D}/{a}-{s}-{l}.json') for a in ('hu', 'bu') for s in S for l in ('bat', 'pitch')}
for l, i in NINE:
    print(l, i, '| MLB', R['hu', 58, l].get(i, {}).get('mlb'))
    for a, n in (('hu', 'today'), ('bu', 'build')): print('   ', n, ' | '.join(f"{s}: {R[a, s, l].get(i, {}).get('engine')} {R[a, s, l].get(i, {}).get('verdict')}" for s in S))
for s in S:
    for l in ('bat', 'pitch'): print(s, l, 'pass / miss', *[(n, sum(v['verdict'] == 'pass' for v in R[a, s, l].values()), sum(v['verdict'] == 'miss' for v in R[a, s, l].values())) for a, n in (('hu', 'today'), ('bu', 'build'))])
