# Reads an arm by rule2.json.   python3 judge2.py VAL.json [MORE.json ..] [--rule rule2-1.json]     VAL: read2.py's file, any number of seasons; MORE: numbers the season files don't hold, as hits by kind of ball or dug2.py's lines ({"n grounders": number, ..}). Prints the verdict; judge(R, val) is what trial2.py uses.
import sys, os, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
def judge(R, val):                                                     # val: line -> number. Returns [(gap in allowances, kind, id, ours, MLB, allowed)]
    o = []
    for x in R['lines']:
        if x['kind'] == 'recorded' or x.get('allowed') is None: continue
        v = np.array([val.get(k, np.nan) for k in x['keys']], float)
        if x['op'] == 'level': d = v[0] - x['number']; ours = v[0]
        elif x['op'] == 'one': d = ours = v[0]
        else: a = np.abs(v - np.array([x['center'][k] for k in x['keys']])); d = ours = (float(a @ np.array(x['weights'])) if x.get('weights') else a.mean()) if x['op'] == 'mean' else a.max()
        o.append((d / x['allowed'], x['kind'], x['id'], ours, x['number'], x['allowed']))
    return o
def verdict(R, val):
    o = judge(R, val); g = [q for q in o if q[1] == 'gate' and abs(q[0]) > 1]; u = [q for q in o if q[1] == 'guard' and abs(q[0]) > 1]; w = max([abs(q[0]) for q in u], default=0); return o, g, u, w, not g and len(u) <= R['guards_out'] and w <= R['guard_size']
if __name__ == '__main__':
    A = sys.argv[1:]; rf = 'rule2.json'
    if '--rule' in A: i = A.index('--rule'); rf = A[i + 1]; del A[i:i + 2]
    R = json.load(open(H + '/' + rf)); D = json.load(open(A[0])); m = {k: float(np.mean([z for z in v if z is not None])) for k, v in D.items() if any(z is not None for z in v)}; se = {k: float(np.std([z for z in v if z is not None], ddof=1) / len(v)**.5) for k, v in D.items() if sum(z is not None for z in v) > 1}
    for f in A[1:]: h = json.load(open(f)); m.update(h['mean']); se.update(h.get('se', {}))
    o, g, u, w, ok = verdict(R, m); by = {x['id']: x for x in R['lines']}; n = [q[2] for q in o if not np.isfinite(q[0])]
    print('PASSES' if ok else 'FAILS', '| gates out %d of %d, guards out %d of %d (allowed %d), the widest %.1f allowances (allowed %.1f)' % (len(g), sum(q[1] == 'gate' for q in o), len(u), sum(q[1] == 'guard' for q in o), R['guards_out'], w, R['guard_size'])); print('not read:', n)
    sh = lambda q: '%-38s ours %8.4g (+-%.2g)  MLB %8.4g  allowed %7.3g  x %5.1f' % (q[2], q[3], se.get(by[q[2]]['keys'][0], np.nan) if by[q[2]]['op'] in ('level', 'one') else np.nan, q[4], q[5], q[0])
    print('\nGATES'); [print('OUT ' if abs(q[0]) > 1 else '    ', sh(q)) for q in o if q[1] == 'gate']; print('\nGUARDS OUT'); [print('    ', sh(q)) for q in sorted(u, key=lambda q: -abs(q[0]))]
    print('\nRECORDED'); [print('     %-38s ours %8.4g  MLB %s  %s' % (x['id'], m.get(x['keys'][0], np.nan) if x.get('op') != 'worst' else max(abs(m.get(k, np.nan) - x['center'][k]) for k in x['keys']), x.get('number'), x['later'])) for x in R['lines'] if x['kind'] == 'recorded']
