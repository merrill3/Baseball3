# playC.CH of an arm so that the changeup's whiffs a swing equal the build's (fork.md section 2): the replay with the engine's own scatter.
# python3 refit.py SHIPX DIR SEED,SEED,... REPS 'LEVERS' [BLIND]   (build at LEVERS {}; the build's own pitchers and counts)
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); root, d, seeds, reps, lev = sys.argv[1], sys.argv[2], sys.argv[3].split(','), sys.argv[4], json.loads(sys.argv[5])
def whiff(l):
    def one(s):
        return json.loads(subprocess.run(['node', here + '/replay.js', root, s, d, 'B', reps, 'full'], capture_output=True, text=True, check=True, env=dict(os.environ, SALT=s + '-', LEVERS=json.dumps(l))).stdout)
    a = b = 0
    with ThreadPoolExecutor(4) as p:
        for o in p.map(one, seeds):
            for v in o.values():
                if 'sum' in v and 'X' in v['w']:
                    x = v['sum'][0]; w = v['w']['X'] / x[0]; a += w * x[4]; b += w * (x[4] + x[5] + x[6])
    return 100 * a / b
at = lambda c: whiff({**lev, 'playC': {'CH': c}})
base = whiff({}); lo, hi = at(0), at(.04); c = .04 * (lo - base) / (lo - hi)
print(f'{sys.argv[5]}: build {base:.3f} %, playC 0 {lo:.3f}, .04 {hi:.3f} -> playC.CH {c:.4f}, reads {at(round(c, 4)):.3f}')
