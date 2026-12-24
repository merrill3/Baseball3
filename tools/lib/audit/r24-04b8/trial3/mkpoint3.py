# A point of the third trial written into a fresh UNSALTED copy of the repo, for the guards: trial2/mkpoint2.py, then the share for no strikes.   python3 mkpoint3.py POINT.json NEW_FOLDER     from the repo's root; NEW_FOLDER must not exist
import json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); pt, out = json.load(open(sys.argv[1])), sys.argv[2]; no = pt.pop('SWING.noStrike')
with tempfile.NamedTemporaryFile('w', suffix='.json') as f: json.dump(pt, f); f.flush(); subprocess.run([sys.executable, H + '/../trial2/mkpoint2.py', f.name, out], check=True)
def ed(p, a, b): j = open(out + p).read(); assert j.count(a) == 1, a; open(out + p, 'w').write(j.replace(a, b))
ed('/js/core/pitch.js', 'g.strikes === 1 ? S.oneStrike : 1;', 'g.strikes === 1 ? S.oneStrike : S.noStrike;'); ed('/js/core/tune.js', '    oneStrike: ', f'    noStrike: {no},      // the same with none\n    oneStrike: ')
