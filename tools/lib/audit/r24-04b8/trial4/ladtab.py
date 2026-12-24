# The ladder guard's moved values beside today's engine and MLB, and the verdicts that differ from today's.   python3 ladtab.py DRIFT.txt BAT.json PITCH.json     today: r24-04b5/architect/
import sys, re, json, os
H = os.path.dirname(os.path.abspath(__file__)) + '/../../r24-04b5/architect/'; R = lambda f: {r['id']: r for r in json.load(open(f))['rows'] if 'id' in r}; N = {'bat': R(sys.argv[2]), 'pitch': R(sys.argv[3])}; O = {k: R(H + k + '.json') for k in N}; Q = ['p5', 'p25', 'p50', 'p75', 'p95']; num = lambda s: [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', str(s).split('(')[0])]
for m in re.finditer(r'^ {2}(?:UNNAMED|named)\s+([\d.]+)x\s+(\w+) (.+) (\S+): (\S+) -> (\S+) ', open(sys.argv[1]).read(), re.M):
    x, l, i, q, was, now = m.groups(); a, b = N[l].get(i), O[l].get(i); t = o = None
    if a and q in Q: k = Q.index(q); mm, oo = num(a['mlb']), num(b['engine']); t = mm[k] if len(mm) == 5 else None; o = oo[k] if len(oo) == 5 else None
    w = '' if t is None else ('nearer MLB than today' if o is not None and abs(float(now) - t) < abs(o - t) - 1e-9 else 'farther than today' if o is not None else ''); g = '' if t is None else ('nearer than the base' if abs(float(now) - t) < abs(float(was) - t) else 'farther than the base')
    print(f'{x}x {l} {i} {q}: base {was}, today {o}, point {now}, MLB {t} | {w} | {g}')
print('\nverdicts, today -> the point')
for l in N:
    for i, r in N[l].items():
        b = O[l].get(i)
        if b and b.get('verdict') != r.get('verdict'): print(f" {l} {i} [{r.get('stat')}]: {b.get('verdict')} -> {r.get('verdict')}\n    today {b.get('engine')}\n    point {r.get('engine')}\n    MLB   {r.get('mlb')}")
