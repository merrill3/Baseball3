# R2.4a's last reach check: pitch share on seam inches by type, r24arch/seammix/mlb_mix.py's engine part word for word (its MLB part needs files that aren't here; those numbers are state.md 437's).
# python3 slopes.py DIR SEED,SEED,... NAME ...
import collections, json, os, re, sys
import numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r24arch/seammix/mlb_mix.py')).read()
exec('rng=np.random.default_rng(5)\n' + src[src.index('def dm('):src.index("for t in ('CH','SI','FC','SL','CU','FS','FF'):\n    Q=[r for r in R")])
eng = src[src.index('    U=[u for f in'):]; eng = re.sub(r'^    ', '', eng, flags=re.M).replace('sys.argv[4:]', 'FILES').replace("print({k:U[0][k] for k in U[0]})", '')
for n in sys.argv[3:]:
    FILES = [f'{sys.argv[1]}/{n}-{s}.json' for s in sys.argv[2].split(',')]; print(f'== {n}, {len(FILES)} seasons'); exec(eng.replace('rep(\'ENGINE ', f"rep('{n} "))
