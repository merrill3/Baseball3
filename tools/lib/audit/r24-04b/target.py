# MLB's zone % by count and the weights of gate 1 (out/mlb.json), and the gate's measure.
import json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); _m = json.load(open(H + '/out/mlb.json')); COUNTS = _m['counts']
MLB = np.array([t['value'] for t in _m['target']]); SE = np.array([t['se'] for t in _m['target']]); WEIGHT = np.array(_m['weight'])
def pooled(n, z): return 100 * z / n      # n, z: (..., 12) pitches, pitches in the zone
def miss(zone): return (WEIGHT * np.abs(zone - MLB)).sum(-1)
def load(d, arm, seeds):
    C = [json.load(open(f'{d}/{arm}-{s}.json'))['count'] for s in seeds]; n = np.array([c['n'] for c in C], float); return n, n * np.array([c['zone'] for c in C]) / 100
