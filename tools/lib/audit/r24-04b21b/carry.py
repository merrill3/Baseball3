# fitn.py's new numbers with an earlier point's launch, loss and usual swing speed carried over, as aimn.py's start.   python3 carry.py FIT.json EARLIER.json OUT.json
import sys, json; a, b = (json.load(open(f)) for f in sys.argv[1:3]); T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']; v = lambda x: [x[t] for t in T] if isinstance(x, dict) else x
a['by']['lift'], a['by']['loss'], a['up'] = v(b['by']['lift']), v(b['by']['loss']), b.get('up', 0); a.setdefault('strk', b.get('strk', [0, 0, 0])); json.dump(a, open(sys.argv[3], 'w'), indent=1)
