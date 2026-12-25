# Where a rating's runs come from: homers, fewer or more strikeouts, walks, and the rest (other hits and outs on balls in play), a mph. Paired games (worthq.sh) beside MLB's regression (price.py's numbers).   python3 split.py DIR SEEDS ARM ..
# One set of weights for both (price.py's: homers 2.0, walks 0.7 over 1.24, a ball in play that is no homer 0.235 runs, a strikeout 0; 37.6 batters a game). The rest = the total less those three.
import json, sys, os, statistics as st; H = os.path.dirname(os.path.abspath(__file__)); D, S, A = sys.argv[1], sys.argv[2].split(','), sys.argv[3:]; F = {'today': H + '/../out/worth-j4/w-head-%s.json', 'j4': H + '/../out/worth-j4/w-build-%s.json'}
W = dict(HR=2 / 1.24 - .235, K=-.235 * .376, BB=(.7 / 1.24 - .235) * .376); MLB = dict(velocity=dict(tot=-.138, HR=-.056, K=.950, BB=.111), rawPower=dict(tot=.168, HR=.118, K=1.123, BB=.144)); line = lambda n, d: print('  %-10s total %+.3f = homers %+.3f, strikeouts %+.3f, walks %+.3f, the rest %+.3f   (homers a game %+.3f, strikeouts %+.2f points)' % (n, d['tot'], *[d[k] * W[k] for k in ('HR', 'K', 'BB')], d['tot'] - sum(d[k] * W[k] for k in W), d['HR'], d['K']))
for r, per in (('velocity', 1.5), ('rawPower', 1.724)):
    print(r + ', runs a team-game for a mph'); line('MLB', MLB[r])
    for a in A:
        R = [json.load(open(p)) for p in ((F.get(a) or D + f'/w-{a}-%s.json') % s for s in S) if os.path.exists(p) and os.path.getsize(p)]; g = lambda k: st.mean(next(x['v'][k] for x in q['rows'] if x['name'] == r) - q['base'][k] for q in R) / per
        if R: line(a, dict(tot=(g('runs') + g('LW')) / 2, HR=g('HR'), K=g('K'), BB=g('BB')))
