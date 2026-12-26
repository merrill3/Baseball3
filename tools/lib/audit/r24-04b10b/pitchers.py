# What a pitcher's own aim goes with: miss (log, off his types'), distance k (his places against the league's, from the zone's middle), zone share off his mix's, low pitches, walks, hit batters; MLB or ours.
#   python3 pitchers.py PLACES.json MLB=MLB.pkl NAME=FILE_OR_DIR,.. ..      NMIN=600 pitches
from lib10b import *; from read10b import load; NMIN=int(os.environ.get('NMIN',600)); C=json.load(open(sys.argv[1]))['at']; IDX={(t,s,c):(C[t][0 if s else 1][0][i],C[t][0 if s else 1][1][i]) for t in T for s in (True,False) for i,c in enumerate(CS)}
for a in sys.argv[2:]:
    nm,x=a.split('='); M=armfill(fast(pd.read_pickle(x)) if x.endswith('.pkl') else load(x)); q=np.array([IDX[k] for k in zip(M.t,M.same,M.c)]); M['ca'],M['cz']=q[:,0],q[:,1]
    for c in ('pa','bb','hbp'):
        if c not in M: M[c]=0
    # each pitcher: miss (log, off the type's), distance k (his places against the league's, from the zone's middle), zone share off the mix's, walks
    R=resid(M); R=R.assign(**dict(zip('uv',uv(R)))); R['lu'],R['lv']=[R[x]**2/R.groupby('t')[x].transform(lambda w:(w*w).mean()) for x in 'uv']; Y=['y','pitcher']
    P=R.groupby(Y).agg(u=('lu','mean'),v=('lv','mean')); P['u'],P['v']=np.log(P.u)/2,np.log(P.v)/2; M['inz']=inz(M).astype(float); M['zx']=M.inz-M.groupby(['t','same','c']).inz.transform('mean')
    def dist(q): h=q.cz-MID; return ((q.a*q.ca+(q.z-MID)*h).groupby([q.y,q.pitcher]).sum()/(q.ca**2+h**2).groupby([q.y,q.pitcher]).sum())
    P['k'],P['zx']=dist(M),M.groupby(Y).zx.mean(); P['k0'],P['k2']=dist(M[M.c==0]),dist(M[M.c%10==2]); P['z0']=M[M.c==0].groupby(Y).zx.mean(); P['z2']=M[M.c%10==2].groupby(Y).zx.mean(); P=P.join(M.groupby(Y).agg(n=('a','size'),pa=('pa','sum'),bb=('bb','sum'),hb=('hbp','sum')))
    P['far2']=(M[M.c%10==2].z<1).groupby([M.y,M.pitcher]).mean(); P['w']=P.bb/P.pa; P['h']=P.hb/P.pa; P=P.fillna({'w':0,'h':0}); P=P[P.n>=NMIN].dropna(); m=(P.u+P.v)/2; P['m']=m; fz=np.polyfit(P.m,P.zx,1); P['int']=P.zx-np.polyval(fz,P.m)
    print(nm,len(P),'pitcher-seasons, 600+ pitches; sd: miss along %.3f across %.3f (tied %.2f); k %.3f (0-0 %.3f, two strikes %.3f); zone share %.3f, off the miss %.3f; walks %.3f'%(P.u.std(),P.v.std(),P.u.corr(P.v),P.k.std(),P.k0.std(),P.k2.std(),P.zx.std(),P.int.std(),P.w.std()))
    X=P[['m','k','k0','k2','zx','z0','z2','int','far2','w','h']].corr(); print('  r with the miss:',X.m.round(2).to_dict()); print('  r with zone share off the miss:',X['int'].round(2).to_dict())
    print('by fifths of the miss: miss, k, k 0-0, k two strikes, zone share off mix: all, 0-0, two strikes; under 1 ft two strikes; walks; hit batters %')
    for _,q in P.groupby(pd.qcut(P.m,5)): print('  ','%+.3f %.2f %.2f %.2f  %+.3f %+.3f %+.3f  %.3f  %.3f %.2f'%(*q[['m','k','k0','k2','zx','z0','z2','far2','w']].mean()[:9],100*q.h.mean()))
