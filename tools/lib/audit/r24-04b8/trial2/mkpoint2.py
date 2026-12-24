# A point's levers written into a fresh UNSALTED copy of the repo with this trial's patch in: for the tests, ladders, worth, the old save and the time guard.   python3 mkpoint2.py POINT.json NEW_FOLDER     from the repo's root; NEW_FOLDER must not exist
# The first trial's mkpoint.py does the swing numbers and reach (with its own patch); then this trial's pitch.js and the two shares.
import json, os, re, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); pt, out = json.load(open(sys.argv[1])), sys.argv[2]; one, two = pt.pop('SWING.oneStrike'), pt.pop('SWING.twoStrike')
with tempfile.NamedTemporaryFile('w', suffix='.json') as f: json.dump(pt, f); f.flush(); subprocess.run([sys.executable, H + '/../mkpoint.py', f.name, out], check=True)
P = open(H + '/trial.patch').read(); part = '--- a/js/core/pitch.js' + P.split('--- a/js/core/pitch.js')[1].split('--- a/js/core/tune.js')[0]; subprocess.run(['patch', '-p1', '-s', '-d', out], input=part, text=True, check=True)
t = out + '/js/core/tune.js'; j = open(t).read(); j, n = re.subn(r'^    twoStrike: \[0\.80, 1\],', lambda m: f'    oneStrike: {one},      // the share of his *where* spread with one strike (R2.4 step 4b8)\n    twoStrike: {json.dumps(two)},', j, count=1, flags=re.M); assert n == 1; open(t, 'w').write(j)
