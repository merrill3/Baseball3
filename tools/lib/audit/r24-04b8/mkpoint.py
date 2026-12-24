# Writes a point's levers into a fresh UNSALTED copy of the repo with trial.patch in: for the tests, ladders, the old save and the time guard.
#   python3 mkpoint.py POINT.json NEW_FOLDER     from the repo's root; NEW_FOLDER must not exist
import json, os, re, shutil, subprocess, sys
pt, out = json.load(open(sys.argv[1])), sys.argv[2]; assert not os.path.exists(out); os.makedirs(out)
for p in subprocess.run(['git', 'ls-files', 'js', 'tools', 'index.html', '*.md', 'docs', 'css'], capture_output=True, text=True, check=True).stdout.split('\n'):
    if p and '/out/' not in p: os.makedirs(os.path.dirname(f'{out}/{p}') or out, exist_ok=True); shutil.copy(p, f'{out}/{p}')
subprocess.run(['patch', '-p1', '-s', '-d', out, '-i', os.path.abspath(os.path.dirname(__file__) + '/trial.patch')], check=True)
f = out + '/js/core/tune.js'; j = open(f).read(); sw = j.index('    swing: {'); a, b = j[:sw], j[sw:]
def one(s, pat, new): s, n = re.subn(pat, lambda m: m.group(1) + new + m.group(2), s, count=1, flags=re.M); assert n == 1, pat; return s
js = lambda v: json.dumps(v).replace('"', '')
b = one(b, r'^(      line: )\[\[.*?\]\](,)', js(pt.pop('CPU.swing.line'))); b = one(b, r'^(      take: )\[\[.*?\]\](,)', js(pt.pop('CPU.swing.take'))); b = one(b, r'^(      type: )null(,)', js(pt.pop('CPU.swing.type')))
for k in [k for k in pt if k.startswith('TYPE.')]: a = one(a, r'^(    %s: \{.*?reach: )[\d.]+(\b)' % k.split('.')[1], str(pt.pop(k)))
assert not pt, pt; open(f, 'w').write(a + b)
