# Movement's pooled lines (R2.4a try 2; r24a2/chance.py's own reads) for the shared judge: slopes, spreads and shifts are worked out over
# all the pitchers of a set of seasons, so they are not means of season values. The per-season sums they need are kept in each season's file.
# As a reader (lib.js, READERS):  { dir, head, build, seeds, sets } on stdin -> { line: { build, head } }
# To make those files from r24a2/season.js's raw ones:  python3 movement.py reduce RAW_DIR FORMULA.json OUT_DIR SEEDS   (raw arms head and build;
# the lines "3b" and "3b rest" need two more arms, own draws zeroed, which are not kept: those 28 lines are not read here)
import collections, json, os, sys
import numpy as np
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path[:0] = [os.path.join(A, 'r24a2'), os.path.join(A, 'r24a')]
import chance as C
R, NEED = C.R, ('1 ', '2 ', '3 SD', '3a', '3c', '4 ', '8', '9 ', '10 ride')

def reduce(raw, fj, out, seeds):
    F = json.load(open(fj)); os.makedirs(out, exist_ok=True)
    for s in seeds:
        J = {n: [json.load(open(f'{raw}/{n}-{s}.json'))] for n in ('head', 'build')}
        assert all(j[0]['align'] == 0 and str(j[0]['seed']) == str(s) for j in J.values())
        M = C.moves(J['head'], J['build'], None, None, F)
        for n in ('head', 'build'):
            j, q = J[n][0], C.sums(J[n])
            o = dict(seed=j['seed'], align=0, line={k: v for k, v in j['line'].items() if k != 'mix'}, mix=j['line']['mix'], hanger=j['hanger'],
                     sums={t: [q[t][0][0], q[t][1][0].tolist(), q[t][2][0]] for t in R.TYPES}, lg={t: q['lg'][t][0].tolist() for t in R.TYPES})
            if n == 'build': o['moves'] = {t: [x[0].tolist() for x in M[t][:2]] for t in R.TYPES}
            json.dump(o, open(f'{out}/{n}-{s}.json', 'w'), separators=(',', ':'))

def answer(q):
    J = [[json.load(open(f"{q['dir']}/{q[n]}-{s}.json")) for s in q['seeds']] for n in ('head', 'build')]
    def sums(js):
        o = {t: tuple(np.array([j['sums'][t][i] for j in js], float) for i in range(3)) for t in R.TYPES}
        o['line'] = {k: np.array([j['line'][k] for j in js]) for k in ('league.runs', 'league.hr', 'league.k_pct', 'league.bb_pct', 'whiff', 'babip')}
        o['mix'] = {t: np.array([j['mix'][t] for j in js]) for t in R.TYPES}
        o['hang'] = {t: np.array([j['hanger'][t] for j in js]) for t in list(C.G.HANG) + ['CH']}
        o['lg'] = {t: np.array([j['lg'][t] for j in js], float) for t in R.TYPES}
        return o
    H, B = sums(J[0]), sums(J[1])
    same = q['head'] == q['build']  # an arm against itself has not moved
    V = {t: [np.array([j['moves'][t][i] if 'moves' in j and not same else np.zeros(6 if i else 3) + (np.arange(6 if i else 3) % 3 == 0) for j in J[1]], float) for i in range(2)] + [np.zeros(0)] for t in R.TYPES}
    W, zero = np.array(q['sets'], float), collections.defaultdict(float)  # its bands (from standard errors) are not used, only its values
    Q = C.judge(H, B, V, {'H': zero, 'B': zero, '3c': collections.defaultdict(lambda: (0, 0))}, json.load(open(os.path.join(A, 'r24a', 'out', 'mlb.json'))), W, W)
    full = lambda x: np.broadcast_to(np.asarray(x, float), (len(W),)).tolist()
    return {k: dict(build=full(v[0]), head=full(v[3])) for k, v in Q.items() if k.startswith(NEED)}

if __name__ == '__main__':
    if sys.argv[1:2] == ['reduce']:
        a, z = map(int, sys.argv[5].split('-')); reduce(sys.argv[2], sys.argv[3], sys.argv[4], range(a, z + 1))
    else: json.dump(answer(json.load(sys.stdin)), sys.stdout)
