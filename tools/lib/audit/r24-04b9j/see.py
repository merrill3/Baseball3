# An arm beside today on the same seeds: every line of 4b9's second rule that misses or is near, then 493's and 494's lines.   SCR=.. python3 see.py DIR ARM SEEDS [HEAD]
import sys, os, json, subprocess, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); dr, a, s = sys.argv[1:4]; h = (sys.argv + ['today'])[4] if len(sys.argv) > 4 else 'today'; lo, hi = map(int, s.split('-')); S = list(range(lo, hi + 1)); n = len(S)
q = dict(dir=dr, head=h, build=a, seeds=S, sets=[[1] * n]); r = json.loads(subprocess.run([sys.executable, H + '/readerj.py'], input=json.dumps(q), text=True, capture_output=True, check=True).stdout); M = json.load(open(H + '/mlbj.json'))
J = {x: [json.load(open(f'{dr}/{x}-{i}.json')) for i in S] for x in (h, a)}
def at(j, p):
    for k in p.split('/'): j = j[int(k) if isinstance(j, list) else k]
    return j
def val(l, x):
    if l['read'] == 'reader': return r[l['id']]['build' if x == a else 'head'][0]
    t = l['read'].split(' '); v = np.mean([at(j, t[0]) for j in J[x]]); 
    for i in range(1, len(t), 2): v += (1 if t[i] == '+' else -1) * np.mean([at(j, t[i + 1]) for j in J[x]])
    return v
for l in json.load(open(H + '/../r24-04b9/second/rule2.json'))['lines']:
    if l['kind'] == 'read' or not l.get('band') or 'read' not in l: continue
    b, y, x = l['band'], val(l, a), val(l, h); 
    if isinstance(b, list): room, sz = min(y - b[0] if b[0] is not None else 9e9, b[1] - y if b[1] is not None else 9e9), None
    elif 'head' in b: room = (b['head'] if isinstance(b['head'], (int, float)) else b['head'].get('fixed', 0)) - abs(y - x)
    else: d = lambda v: max(b['mlb'][0] - v, v - b['mlb'][1], 0) if isinstance(b['mlb'], list) else abs(v - b['mlb']); w = b['no_farther'] if isinstance(b['no_farther'], (int, float)) else b['no_farther'].get('fixed', 0); room = max(d(x) + w, b.get('or_within', 0)) - d(y)
    if room < 0 or l['kind'] == 'gate' and room < .12 * (abs(y) + abs(room)) and l['id'][0] in '123' or 'mean' in l['id'] or l['id'][:2] == 'k ': print('%-5s %-28s %9.3f today %9.3f room %+7.3f  %s' % ('MISS' if room < 0 else '', l['id'], y, x, room, json.dumps(b)))
o = lambda k: '%-26s %8.2f (%8.2f)' % (k, r[k]['build'][0], r[k]['head'][0]); K = [k for k in r if k[:2] == 'j ']; print(); [print('   '.join(o(k) for k in K[i:i + 4])) for i in range(0, len(K), 4)]
L = lambda x, k: np.mean([at(j, k) for j in J[x]]); print('\n' + '; '.join('%s %.3f (%.3f)' % (k, L(a, f), L(h, f)) for k, f in dict(runs='line/league.runs', homers='line/league.hr', BABIP='line/babip', strikeouts='line/league.k_pct', walks='line/league.bb_pct', average='line/league.avg', whiffs='line/whiff').items())); print('signed: ' + '; '.join('%s %+.2f' % (k[2:-8], r[k]['build'][0]) for k in r if k.startswith('r 1 miss') and 'signed' in k))
