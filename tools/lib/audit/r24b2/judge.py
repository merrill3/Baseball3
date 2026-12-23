# R2.4b, fork.md section 8: every season-read line against the numbers of bands.json. No band is worked out here.
# python3 judge.py bands.json DIR HEAD BUILD FIRST-LAST
import json, sys
import lines as L
K = json.load(open(sys.argv[1])); d, hn, bn = sys.argv[2:5]; a, z = map(int, sys.argv[5].split('-')); seeds = range(a, z + 1)
H, B = [{k: v.mean() for k, v in L.load(d, n, seeds).items()} for n in (hn, bn)]; miss = []
for k, (ok, b, h, lo, hi) in L.judge(K, H, B).items():
    f = '.4f' if 'BABIP' in k else '.3f' if 'rv' in k or 'HR' in k else '.2f'
    print(f"{k} | {b:{f}} | head {h:{f}} | [{lo:{f}}, {hi:{f}}] | {'pass' if ok else 'MISS'}")
    if not ok: miss.append(k)
print(f'\n{len(seeds)} seasons {a}-{z}. MISSED: ' + ('; '.join(miss) or 'none'))
