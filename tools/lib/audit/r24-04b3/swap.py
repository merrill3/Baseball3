# Part 2: MLB's version of each part put into the chain, one at a time, in pairs, all together.   python3 swap.py PACK.npz PIT_DIR ARM [--ump=2025|2024,2025] [--years=2024,2025]
# Errors: each season with its own sixth of MLB's games, the spread of the six over root 6. "less MLB" is the gap that's left.
from lib3 import *; import itertools, math; from concurrent.futures import ProcessPoolExecutor
opt = dict(x[2:].split('=') for x in sys.argv if x.startswith('--')); pk, pit, arm = [x for x in sys.argv[1:] if not x.startswith('--')]; Y = [int(x) for x in opt.get('years', '2024,2025').split(',')]; YU = [int(x) for x in opt.get('ump', '2025').split(',')]; C = ['walks', 'strikeouts', '1st-pitch strikes', 'wOBA x1000']
SETS = [''.join(s) for r in range(8) for s in itertools.combinations(PARTS, r)]
def job(k):                                                            # k 0-5: one season, one sixth of MLB; 6: everything
    M, Mu = mlb(pk, Y), mlb(pk, YU); lot = lambda d: d if k == 6 else {a: v[np.unique(d['gm'], return_inverse=True)[1] % 6 == k] for a, v in d.items()}; M, Mu = lot(M), lot(Mu)
    E = engine([f'{pit}/{arm}-{s}.pit' for s in (range(104, 110) if k == 6 else [104 + k])]); w = Swap({'m': (cells(M), {**tables(M, 'SWFCH'), **tables(Mu, 'U')}), 'e': (cells(E), tables(E))}); return {s: np.stack(w.go({p: 'm' if p in s else 'e' for p in PARTS}, each=True)[0:1]) [0] for s in SETS}, real(E), real(M), {s: w.go({p: 'm' if p in s else 'e' for p in PARTS}, each=True)[1] for s in ['', PARTS] + list(PARTS)}
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as p: J = [f.result() for f in [p.submit(job, k) for k in (6, 0, 1, 2, 3, 4, 5)]]
    F, S6 = J[0][0], [j[0] for j in J[1:]]; se = lambda f: np.std([f(s) for s in S6], 0, ddof=1) / 6 ** .5; row = lambda n, f: print(f'  {n:44s}' + ''.join(f'{x:+9.2f} ±{e:5.2f}' for x, e in zip(f(F), se(f))))
    print(f'{arm}: MLB {Y}, umpires {YU}\n' + ' ' * 46 + ''.join(f'{c:>16s}' for c in C)); pr = lambda n, v: print(f'  {n:44s}' + ''.join(f'{x:16.2f}' for x in v)); pr('seasons, really', J[0][1]); pr('by its tables', F['']); pr("all of MLB's parts", F[PARTS]); pr(f'MLB {Y}, really', J[0][2])
    print("MLB's version of one part, the change:"); [row(NAMES[p], lambda f, p=p: f[p] - f['']) for p in PARTS]; row('added up', lambda f: sum(f[p] - f[''] for p in PARTS)); row('all together', lambda f: f[PARTS] - f[''])
    def shap(f, a): R = [p for p in PARTS if p != a]; return sum(math.factorial(r) * math.factorial(6 - r) / 5040 * (f[''.join(sorted(s + (a,), key=PARTS.index))] - f[''.join(s)]) for r in range(7) for s in itertools.combinations(R, r))
    print('each part\'s fair share of the whole change (its effect averaged over every order):'); [row(NAMES[p], lambda f, p=p: shap(f, p)) for p in PARTS]
    print('all but one (what is left wrong if only this one stays ours: ours less MLB):'); [row(NAMES[p] + ' still ours', lambda f, p=p: f[PARTS.replace(p, '')] - f[PARTS]) for p in PARTS]
    print('pairs, the change:'); [row(NAMES[a] + ' + ' + NAMES[b], lambda f, a=a, b=b: f[a + b] - f['']) for a, b in itertools.combinations('PUSWFC', 2)]
    print('triples and fours that matter:'); [row(' + '.join(NAMES[a].replace('where pitches go', 'places').replace('the umpire', 'umpire').replace(' a swing', '').replace('contact quality', 'contact') for a in q), lambda f, q=q: f[q] - f['']) for q in ('PUS', 'PUW', 'PSW', 'USW', 'PUSW', 'SWF', 'PUSWF')]
    print('wOBA after each count x1000: ' + ' '.join(f'{c:>6s}' for c in CNT)); [print(f'  {n:26s} ' + ' '.join(f'{x:6.0f}' for x in v)) for n, v in [('ours', J[0][3]['']), ('all MLB', J[0][3][PARTS])]]; [print(f"  change, {NAMES[p]:17s}  " + ' '.join(f'{x:+6.1f}' for x in J[0][3][p] - J[0][3][''])) for p in PARTS]
