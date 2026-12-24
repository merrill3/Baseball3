# The league line and the types of played arms, seeds averaged, each arm on the seeds it has.   line.py SEEDS ARM ..
import json, sys, numpy as np, os
P = os.environ.get('PIT', '/home/user/w/pit'); a, b = map(int, sys.argv[1].split('-')); T = 'FF SI FC SL ST CU CH FS'.split(); R = {}
for m in sys.argv[2:]: R[m] = [json.load(open(f'{P}/{m}-{s}.json')) for s in range(a, b + 1) if os.path.exists(f'{P}/{m}-{s}.json')]
k = [x for x in R[sys.argv[2]][0]['line']]
if '--keys' in sys.argv: print(k)
for key in ['league.runs', 'league.hr', 'babip', 'whiff'] + [x for x in k if x in ('league.k_pct', 'league.bb_pct', 'league.avg', 'league.obp', 'league.slg', 'league.gb', 'league.popup', 'league.ld', 'league.ev', 'league.hardhit', 'league.barrel', 'league.la')]:
    if key in k: print('%-16s' % key, ' '.join('%s %.4f (%d)' % (m, np.mean([q['line'][key] for q in r]), len(r)) for m, r in R.items()))
for f in ('whiff', 'chase', 'ground', 'popup', 'liner', 'la', 'ev', 'hard', 'rv100', 'woba'): 
    for m, r in R.items(): print('%-7s%-7s' % (f, m), ' '.join('%7.2f' % np.mean([q['types'][t][f] for q in r]) if f != 'woba' else '%7.3f' % np.mean([q['types'][t][f] for q in r]) for t in T + ['all']))
