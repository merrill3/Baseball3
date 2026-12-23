# Refit CPU.pitch.use on the trial until each type's league use is the head's (within 0.3 points); with --risp, also the fastballs'
# scoring-position weight until part4.py's contrast is -4.4. python3 -I fit.py TRIAL_COPY WORK HEAD_WORK NAME [--risp]
import sys, os, json, glob, subprocess, shutil, numpy as np, pandas as pd
copy, W, hw, name = sys.argv[1:5]; risp = '--risp' in sys.argv
here = os.path.dirname(os.path.abspath(__file__))
T = ['FF','SI','FC','SL','ST','CU','CH','FS']
def shares(work):
    d = pd.concat([pd.read_pickle(f'{work}/p{y}.pkl')[['t']] for y in range(2021, 2027)])
    return np.array([(d.t == i).mean() for i in range(8)]) * 100
target = shares(hw)
use = json.load(open(f'{here}/out/levers_mix.json'))['use'] if os.path.exists(f'{here}/out/levers_mix.json') else json.load(open(f'{W}/hs/s104/line.json'))['use']
f = 0.84
log = []
for it in range(12):
    lev = {'use': use, 'rispFb': f if risp else 1}
    out, ew = f'{W}/{name}_s', f'{W}/{name}_w'
    shutil.rmtree(out, ignore_errors=True)
    env = dict(os.environ, LEVERS=json.dumps(lev), TWEAK=f'{here}/tweak_trial.js')
    r = subprocess.run([f'{here}/seasons.sh', copy, out], env=env, capture_output=True, text=True, check=True)
    assert 'FAIL' not in r.stdout, r.stdout
    subprocess.run([sys.executable, '-I', f'{here}/engine_prep.py', out, ew], check=True, stdout=subprocess.DEVNULL)
    sh = shares(ew); miss = np.abs(sh - target).max()
    msg = f'it {it} rispFb {f:.3f} miss {miss:.2f} ' + ' '.join(f'{t} {a:.2f}/{b:.2f}' for t, a, b in zip(T, sh, target))
    drop = None
    if risp:
        subprocess.run([sys.executable, '-I', f'{here}/parts.py', ew, f'{W}/{name}_o', 'part4'], check=True, stdout=subprocess.DEVNULL)
        drop = json.load(open(f'{W}/{name}_o/part4.json'))['conditions']['risp|fastballs (FF SI FC)']['2021-26']['est']
        msg += f' | risp drop {drop:+.2f}'
    print(msg, flush=True)
    if miss <= 0.3 and (not risp or abs(drop + 4.4) <= 0.2):
        break
    for i, t in enumerate(T): use[t] = round(use[t] * (target[i] / sh[i]) ** 0.9, 4)
    if risp and drop is not None and abs(drop + 4.4) > 0.2:
        f = round(float(f * np.exp((-4.4 - drop) / 100 / 0.24)), 4)   # d(share)/d(ln f) is about p(1-p) = 0.24
json.dump(lev, open(f'{here}/out/levers_{name}.json', 'w'))
print('final levers', json.dumps(lev))
