# A point's numbers written into a fresh UNSALTED copy of the repo with trial.patch in, for the guards.   python3 mkpoint9.py POINT.json NEW_FOLDER     from the repo's root; NEW_FOLDER must not exist
import json, os, re, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); pt, out = json.load(open(sys.argv[1])), sys.argv[2]; assert not os.path.exists(out); os.makedirs(out)
for f in subprocess.run(['git', 'ls-files', 'js', 'css', 'tools', 'docs', 'index.html', 'package.json', '*.md'], capture_output=True, text=True, check=True).stdout.split('\n'):
    if f and 'lib/audit' not in f: os.makedirs(os.path.dirname(f'{out}/{f}') or out, exist_ok=True); shutil.copy(f, f'{out}/{f}')
subprocess.run(['patch', '-p1', '-s', '-d', out], input=open(H + '/trial.patch').read(), text=True, check=True); t = out + '/js/core/tune.js'; j = open(t).read(); js = lambda v: re.sub(r'"(\w+)":', r'\1:', json.dumps(v)).replace('{', '{ ').replace('}', ' }')
for k, v in pt.items():
    if k.startswith('TYPE.'): ty = k.split('.')[1]; j, n = re.subn(r'^(    %s: \{ bite:.*%s: )-?[\d.]+' % (ty, k.split('.')[2]), lambda m: m.group(1) + str(v), j, flags=re.M)
    else: nm = k.split('.')[1]; j, n = re.subn(r'^    %s: (null|\[[^\]]*\]|[\d.]+),' % nm, lambda m: f'    {nm}: {js(v)},', j, flags=re.M)
    assert n == 1, (k, n)
open(t, 'w').write(j)
