import sys; from nine import *
M=json.load(open(H+'/out/mlb.json'))['cells']; print(list(next(iter(M.values())).keys()))
one=np.ones((1,6))
hw=lambda C,f:(lambda n,v:100*v/n)(*(one@np.array([[c[k] for c in q['cells']] for q in C],float) for k in ('n',f)))[0]
mw=np.array([M[k]['waste']['value'] if 'waste' in M[k] else np.nan for k in K]); mh=np.array([M[k]['heart']['value'] for k in K]);tw=np.array([M[k]['cw']['value'] for k in K])
for arm in sys.argv[1:]:
    _,C=load(H+'/out/seasons',arm,range(104,110)); cw,ws,ht,zn=(hw(C,f) for f in('cw','waste','heart','zone')); print(arm)
    for nm,ix in [(t,np.arange(80)//10==i) for i,t in enumerate(T)]+[(g,np.arange(80)%5==j) for j,g in enumerate(('ahead','even','behind','two','3-0'))]+[('all',np.ones(80,bool))]:
        a=lambda v:np.average(v[ix],weights=w[ix]); print(f"  {nm:7s} cw {a(cw):5.1f} MLB {a(tw):5.1f} | waste {a(ws):5.1f} MLB {a(mw):5.1f} | heart {a(ht):5.1f} MLB {a(mh):5.1f} | zone {a(zn):5.1f} MLB {a(TG['zone']):5.1f}")
