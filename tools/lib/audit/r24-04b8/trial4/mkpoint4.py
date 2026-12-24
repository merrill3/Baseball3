# A point of the fourth trial written into a fresh UNSALTED copy of the repo, for the guards: trial3/mkpoint3.py, then cutters' lean toward the zone.   python3 mkpoint4.py POINT.json NEW_FOLDER     from the repo's root; NEW_FOLDER must not exist
import json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); pt, out = json.load(open(sys.argv[1])), sys.argv[2]; z = pt.pop('CPU.pitch.zoneType'); T = out + '/js/core/tune.js'
with tempfile.NamedTemporaryFile('w', suffix='.json') as f: json.dump(pt, f); f.flush(); subprocess.run([sys.executable, H + '/../trial3/mkpoint3.py', f.name, out], check=True)
a = 'zoneType: { FF: 0.0656, SI: 0.0345, FC: 0.0394, SL: -0.034, ST: -0.033, CU: -0.065, CH: -0.1675, FS: -0.1912 }'; j = open(T).read(); assert j.count(a) == 1 and {k: v for k, v in z.items() if k != 'FC'} == dict(FF=.0656, SI=.0345, SL=-.034, ST=-.033, CU=-.065, CH=-.1675, FS=-.1912); open(T, 'w').write(j.replace(a, a.replace('FC: 0.0394', f"FC: {z['FC']}")))
