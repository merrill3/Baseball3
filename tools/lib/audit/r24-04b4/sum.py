# One season's pitches (.pit) to its sums for the gates: pitches, ours, MLB's at the same places.   python3 sum.py FILE.pit ...     -> out/seasons/NAME.corner.json
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from lib import *
J = json.load(open(H + '/surface.json')); C, S = Calls.__new__(Calls), Swings.__new__(Swings); C.p = np.array([np.nan if x is None else x for x in J['calls']]); S.A, S.B = np.array(J['level']), np.array(J['place']); S.sg = lambda x: 1 / (1 + np.exp(-x))
def sums(d, w=None):
    G, o, at = regions(d), {}, {'cs': C.at(d), 'sw': S.at(d)}
    for g, rg, k in GATES: f = G[rg] & (d['take'] if k == 'cs' else True) & ~np.isnan(at[k]); o[g] = [int(f.sum()), int(d[k][f].sum()), round(float(at[k][f].sum()), 2)]
    return o
if __name__ == '__main__':
    for p in sys.argv[1:]:
        d = pit([p]); o = sums(d); G = regions(d); wh = (np.fromfile(p, DT)['f'] & 2) > 0; o['whiffs'] = {r: [int((G[r] & d['sw']).sum()), int((G[r] & wh).sum())] for r in ('off2', 'off1', 'inc')}; o['pitches'] = len(d['a']); json.dump(o, open(H + '/out/seasons/' + os.path.basename(p)[:-4] + '.corner.json', 'w'))
