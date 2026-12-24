# Target 7's eight numbers, the noise of its mean line, and how much room today leaves under the guards.   python3 -I guards.py TARGETS.json GROUND.json SEASONS_DIR RULE.json
import sys, json, glob, numpy as np
J, G = (json.load(open(f)) for f in sys.argv[1:3]); S = [json.load(open(f)) for f in sorted(glob.glob(sys.argv[3]+'/build-1[12]*.json'))]; R = json.load(open(sys.argv[4])); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; print(len(S), 'seasons')
u = np.array([G[t]['use'] for t in T]); u /= u.sum(); mlb = np.array([G[t]['mlb'] for t in T]); X = np.array([[s['types'][t]['ground'] for t in T] for s in S]); td = X.mean(0); al = []
for i,t in enumerate(T):
    y = np.array(G[t]['by_season']); x = np.arange(6); r = y-np.polyval(np.polyfit(x,y,1),x); wob = (r@r/4)**.5; e = X[:,i].std(ddof=1); al.append(max(1., 2*(wob**2+e**2/12)**.5)); m0 = abs(td[i]-mlb[i])
    print(f"{t}: MLB {mlb[i]:.2f}, today {td[i]:.2f}, miss {m0:.2f}, MLB wobble {wob:.2f}, engine season sd {e:.2f}, allowance {al[-1]:.2f}, largest miss allowed {m0+al[-1]:.2f} ({mlb[i]-m0-al[-1]:.1f} to {mlb[i]+m0+al[-1]:.1f}); 478's estimate {G[t]['guess']:.1f} {'passes' if abs(G[t]['guess']-mlb[i])<=m0+al[-1] else 'FAILS'}")
mm = lambda v: float((u*abs(v-mlb)).sum()); rng = np.random.default_rng(1); D = [mm(X[rng.integers(0,12,12)].mean(0))-mm(X[rng.integers(0,12,12)].mean(0)) for _ in range(4000)]
print('mean line: today', round(mm(td),2), '; two sets of 12 seasons of the same engine differ by sd', round(float(np.std(D)),3), '-> an untouched engine fails "no farther than today" half the time; 2 sd =', round(2*float(np.std(D)),2))
# bad builds: which pass?
al = np.array(al); g = np.array([G[t]['guess'] for t in T]); ok = lambda v: bool((abs(v-mlb)<=abs(td-mlb)+al).all() and mm(v)<=mm(td)); sg = np.sign(td-mlb)
print('bad builds:', {'every type 1 point farther': ok(td+sg), 'cutters 1.3 farther, the rest as today': ok(td+sg*np.array([0,0,1.3,0,0,0,0,0])), 'fastballs right, every other type 0.95 farther': ok(np.where(np.arange(8)<2, mlb, td+sg*.95)), 'the 478 estimate': ok(g), 'all types down 1.5': ok(td-1.5), 'all types down 3': ok(td-3)})
for l in R['lines']:
    if l['id'] in ('g runs','g HR','g K%','g BB%'):
        v = [s['line'][l['read'].split('/')[1]] for s in S]; print(l['id'], 'today', round(np.mean(v),3), 'season sd', round(np.std(v,ddof=1),3), 'band', l['band'])
h = [s['line']['league.hbp_pct'] for s in S]; print('hit batters, % of plate appearances, today', round(np.mean(h),3))
print('whiffs, today by type', {t: round(float(np.mean([s['types'][t]['whiff'] for s in S])),1) for t in T}); print('is hbp in the rule?', any('hbp' in json.dumps(l).lower() or 'hit batter' in json.dumps(l).lower() for l in R['lines']))
