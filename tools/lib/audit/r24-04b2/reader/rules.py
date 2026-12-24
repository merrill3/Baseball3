# How small can the aim rule be? Place and height are straight lines in the chance of the arm side and of low, so any rule can be fitted on two sim.js runs (all arm + low, all glove + high).
#   python3 -I rules.py TARGETS.json HI,HI LO,LO TODAY,TODAY SEASON.json [LEVERS.json OUT_LEVERS.json] (SEASON: a stored season, for the types' movement)
import sys, json, numpy as np
J = json.load(open(sys.argv[1])); K = list(J['cells']); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; G = ['ahead','even','behind','two strikes','3-0']; w0 = np.array([J['cells'][k]['weight'] for k in K]); w = w0/w0.sum(); U = 21.615
def rd(a):
    R = [json.load(open(f)) for f in a.split(',')]; q = lambda f: sum(np.array([[c[f] for c in r] for r in x['cells']]).sum(0) for x in R); return q('x')/q('n'), U*q('h')/q('n')
hi, lo, td = map(rd, sys.argv[2:5]); Y = [np.array([J['cells'][k]['place'] for k in K]), U*np.array([J['cells'][k]['height'] for k in K])]; mv = json.load(open(sys.argv[5]))['move']
HB = np.array([mv[t]['hb'] if t in mv else mv['ST']['hb'] for t in T])/10; VB = np.array([mv[t]['ivb'] for t in T])/10
ty = np.repeat(np.arange(8),10); sd = np.tile(np.repeat([0,1],5),8); g = np.tile(np.arange(5),16); s2 = (g==3)*1.; ah = (g==0)*1.; one = np.ones(80)
def fams(s): F = sorted(set(s)); return np.array([[s[t]==f for f in F] for t in ty])*1.
def ts(): return np.array([(ty==t)&(sd==k) for t in range(8) for k in (0,1)]).T*1.
def by(s): F = fams(s); return np.hstack([F*s2[:,None], F*ah[:,None]])
def fit(X, i, pen):
    best = None; y, a, b, t0 = Y[i], lo[i], hi[i], abs(td[i]-Y[i]); big = w0>=.1
    for st in range(3):
        be = np.random.default_rng(st).normal(0,.3*st,X.shape[1]); m = np.zeros_like(be); v = m.copy()
        for it in range(6000):
            p = 1/(1+np.exp(-np.clip(X@be,-8,8))); e = a+p*(b-a)-y; ov = np.where(big, np.maximum(0, abs(e)-t0-.5), 0); gr = X.T@((w*np.tanh(e/.1)+pen*.05*(ov>0)*np.sign(e))*(b-a)*p*(1-p))+1e-5*be; m = .9*m+.1*gr; v = .999*v+.001*gr*gr; be = be-(.05 if it<3000 else .01)*(m/(1-.9**(it+1)))/(np.sqrt(v/(1-.999**(it+1)))+1e-9)
        p = 1/(1+np.exp(-np.clip(X@be,-8,8))); e = a+p*(b-a)-y; c = (w*abs(e)).sum()+pen*10*np.maximum(0,(abs(e)-t0-1)*big).sum()
        if best is None or c<best[0]: best = (c, e, be)
    return best[1:]
sp = np.array([sd==0, sd==1]).T*1.; hb, vb = HB[ty][:,None], VB[ty][:,None]
RU = {'24 fitted a side + 4 families (478)': (np.hstack([ts(),by('fsfbbboo')]),)*2,
 'same, cutters with the breaking balls': (np.hstack([ts(),by('fsbbbboo')]),)*2,
 'same, cutters a family of their own (+4)': (np.hstack([ts(),by('fscbbboo')]),)*2,
 'type x side only': (ts(),)*2,
 'type x side; two strikes alone moves, 5 families': (np.hstack([ts(), fams('fscbbboo')*s2[:,None]]),)*2,
 'place type x side; height type + families by count': (ts(), np.hstack([fams('01234567'), by('fscbbboo')])),
 'no table: a formula in side break and rise': (np.hstack([sp, sp*hb]), np.hstack([one[:,None], vb, s2[:,None], s2[:,None]*vb, ah[:,None], ah[:,None]*vb]))}
big = w0>=.1; print('today: place %.2f, height %.2f' % tuple((w*abs(td[i]-Y[i])).sum() for i in (0,1)))
fr = [np.clip((Y[i]-lo[i])/(hi[i]-lo[i]),0,1) for i in (0,1)]; print('a free chance in every cell (160): place %.2f, height %.2f' % tuple((w*abs(lo[i]+fr[i]*(hi[i]-lo[i])-Y[i])).sum() for i in (0,1)))
for nm,X in RU.items():
    for pen in (0,1):
        q = [fit(X[i],i,pen) for i in (0,1)]; e = [v[0] for v in q]; cau = [f"{k} {'place' if i==0 else 'height'} {td[i][c]-Y[i][c]:+.1f}->{e[i][c]:+.1f}" for i in (0,1) for c,k in enumerate(K) if big[c] and abs(e[i][c])>abs(td[i][c]-Y[i][c])+1]
        print(f"{nm} | {X[0].shape[1]+X[1].shape[1]} numbers | {'target 8 held to' if pen else 'means only'}: place {(w*abs(e[0])).sum():.2f}, height {(w*abs(e[1])).sum():.2f}; caught by 8: {cau or 'none'}")
        if pen and 'their own' in nm.replace('of their own','their own') and len(sys.argv) > 6:                                       # the point the reader checks (sim.js levers)
            P = json.load(open(sys.argv[6])); s = P['CPU.pitch.spots']; s['family'] = dict(zip(T,'fscbbboo')); F = sorted(set('fscbbboo')); r2 = lambda v: round(float(v),2)
            for nm2, by2, (_, be) in (('arm','armBy',q[0]),('low','lowBy',q[1])): be = np.clip(be,-5,5); s[nm2] = {t:[r2(be[2*i]),r2(be[2*i+1])] for i,t in enumerate(T)}; s[by2] = {f:[r2(be[16+i]),r2(be[16+len(F)+i])] for i,f in enumerate(F)}
            P['CPU.pitch.inside'] = .05; json.dump(P, open(sys.argv[7],'w'), indent=1)
