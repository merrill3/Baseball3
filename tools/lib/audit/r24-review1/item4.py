# Item 4's table from breakit.sh's files.   python3 item4.py OUT_DIR
import json, glob, sys, numpy as np
d = sys.argv[1]; R = sorted((json.load(open(f)) for f in glob.glob(d + '/[0-9]*.json')), key=lambda r: -r['wins']); c = next(r for r in R if 'control' in r['name'])
o = ['A SILLY CLUB OR TACTIC AGAINST THE THIRTY CLUBS OF AN ORDINARY LEAGUE (spent season 501; half at home; everything else about the club ordinary)', 'wins of 162, good to about 1.7 (two standard errors 3.3); "beyond control": wins past the ordinary club; "promised": runs a game the lineup\'s own ratings promise past control\'s', '%-66s %6s %8s %7s %8s %6s %6s %6s %5s %5s %5s %5s %5s %8s' % ('', 'games', 'wins', 'beyond', 'promised', 'runs', 'agst', 'avg', 'HR', 'BB', 'K', 'SB', 'CS', 'overall')]
for r in R: o.append('%-66s %6d %8.1f %+7.1f %+8.2f %6.2f %6.2f  %.3f %5.2f %5.2f %5.2f %5.2f %5.2f %8.1f' % (r['name'], r['n'], r['wins'], r['wins'] - c['wins'], r['promised'] - c['promised'], r['RS'], r['RA'], r['AVG'], r['HR'], r['BB'], r['K'], r['SB'], r['CS'], r['overall']))
S = [json.load(open(f)) for f in sorted(glob.glob(d + '/season-*.json'))]
if S:
    o += ['', 'A TACTIC FOR SIX CLUBS OF A WHOLE SEASON (tired bullpens count), beside the same clubs without it: wins a club, runs for, runs against']; B = {s['seed']: s for s in S if s['tac'] == 'none'}
    for s in S:
        if s['tac'] == 'none': continue
        b = B[s['seed']]; m = lambda x, k: np.mean([t[k] for t in x['teams']]); o.append('%s %-34s %5.1f -> %5.1f   runs %4.0f -> %4.0f   against %4.0f -> %4.0f   most wins %d' % (s['seed'], s['tac'], m(b, 'W'), m(s, 'W'), m(b, 'RS'), m(s, 'RS'), m(b, 'RA'), m(s, 'RA'), max(t['W'] for t in s['teams'])))
t = '\n'.join(o); print(t); open('out/item4.txt', 'w').write(t + '\n')
