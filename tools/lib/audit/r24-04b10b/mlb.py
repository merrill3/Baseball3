# MLB measured for 4b10b: places by type, side and count (fit 2024-25, test 2026), spreads, how pitchers' own places and distances differ, ties to miss, walks and zone share.   python3 mlb.py MLB.pkl PLACES.json
from lib10b import *
M=armfill(fast(pd.read_pickle(sys.argv[1]))); F=M[M.y!='2026']; C=centers(F); N=centers(M[M.y=='2026']) if (M.y=='2026').sum()>1e5 else None; json.dump(C,open(sys.argv[2],'w')); n=M[M.y=='2026'].groupby(['t','same','c']).size() if N else None
if N: d=[(k,abs(C[k[0]][0 if k[1] else 1][x][CS.index(k[2])]-N[k[0]][0 if k[1] else 1][x][CS.index(k[2])]),x) for k in n[n>=300].index for x in (0,1)]; print('2026 against 2024-25: cells off by over .1 ft, side %d height %d of %d; median %.3f'%(sum(v>.1 for _,v,x in d if x==0),sum(v>.1 for _,v,x in d if x==1),len(d)//2,np.median([v for _,v,_ in d])))
R=resid(M); print('spread along, across on arm angle + 15; tie left on that axis')
for t in T: q=R[R.t==t]; u,v=uv(q); print('  %s %.3f %.3f %+.2f'%(t,np.sqrt((u*u).mean()),np.sqrt((v*v).mean()),np.corrcoef(u,v)[0,1]),end='')
print(); idx={(t,s,c):(C[t][0 if s else 1][0][i],C[t][0 if s else 1][1][i]) for t in T for s in (True,False) for i,c in enumerate(CS)}; key=list(zip(M.t,M.same,M.c)); q=np.array([idx[k] for k in key]); M['ca'],M['cz']=q[:,0],q[:,1]; M['da'],M['dz']=M.a-M.ca,M.z-M.cz
g=M.groupby(K).agg(n=('a','size'),da=('da','mean'),dz=('dz','mean'),va=('da','var'),vz=('dz','var')).reset_index(); g=g[g.n>=40]
print('own places, ft, luck out: all together; shared by his types (same side); shared by the two sides (same type)')
for t in T:
    q=g[g.t==t]; o=[]
    for c in ('a','z'): x=q['d'+c]-np.average(q['d'+c],weights=q.n); o.append(np.sqrt(max(0,np.average(x*x-q['v'+c]/q.n,weights=q.n)))); W=q.pivot_table(index=['y','pitcher'],columns='same',values='d'+c).dropna(); o.append(np.cov(W.T)[0,1])
    print('  %s side %.2f (shared by sides, var %.3f) height %.2f (%.3f) n%d'%(t,o[0],o[1],o[2],o[3],len(q)),end=';')
print()
for c in ('a','z'):
    L=[]
    for s in (True,False):
        W=g[g.same==s].pivot_table(index=['y','pitcher'],columns='t',values='d'+c); X=W.cov(min_periods=60); L+=[(a,b,round(X.loc[a,b],3)) for i,a in enumerate(T) for b in T[i+1:] if a in X and b in X and X.loc[a,b]==X.loc[a,b]]
    d={}; [d.setdefault((a,b),[]).append(v) for a,b,v in L]; print('  covariance between types,',c,'mean %.3f'%np.mean([v for _,_,v in L]),' '.join('%s-%s %.3f'%(*k,np.mean(v)) for k,v in d.items()))
# each pitcher: miss (log, off the type's), distance k (his places against the league's, from the zone's middle), zone share off the mix's, walks
R=R.assign(**dict(zip('uv',uv(R)))); R['lu'],R['lv']=[R[x]**2/R.groupby('t')[x].transform(lambda w:(w*w).mean()) for x in 'uv']; Y=['y','pitcher']
P=R.groupby(Y).agg(u=('lu','mean'),v=('lv','mean')); P['u'],P['v']=np.log(P.u)/2,np.log(P.v)/2; M['inz']=inz(M).astype(float); M['zx']=M.inz-M.groupby(['t','same','c']).inz.transform('mean')
def dist(q): h=q.cz-MID; return ((q.a*q.ca+(q.z-MID)*h).groupby([q.y,q.pitcher]).sum()/(q.ca**2+h**2).groupby([q.y,q.pitcher]).sum())
P['k'],P['zx']=dist(M),M.groupby(Y).zx.mean(); P['k0'],P['k2']=dist(M[M.c==0]),dist(M[M.c%10==2]); P['z0']=M[M.c==0].groupby(Y).zx.mean(); P['z2']=M[M.c%10==2].groupby(Y).zx.mean(); P=P.join(M.groupby(Y).agg(n=('a','size'),pa=('pa','sum'),bb=('bb','sum'),hb=('hbp','sum')))
P['far2']=(M[M.c%10==2].z<1).groupby([M.y,M.pitcher]).mean(); P['w']=P.bb/P.pa; P['h']=P.hb/P.pa; P=P[P.n>=600].dropna(); m=(P.u+P.v)/2; P['m']=m; fz=np.polyfit(P.m,P.zx,1); P['int']=P.zx-np.polyval(fz,P.m)
print(len(P),'pitcher-seasons, 600+ pitches; sd: miss along %.3f across %.3f (tied %.2f); k %.3f (0-0 %.3f, two strikes %.3f); zone share %.3f, off the miss %.3f; walks %.3f'%(P.u.std(),P.v.std(),P.u.corr(P.v),P.k.std(),P.k0.std(),P.k2.std(),P.zx.std(),P.int.std(),P.w.std()))
print(P[['m','k','k0','k2','zx','z0','z2','int','far2','w','h']].corr().round(2).to_string())
print('by fifths of the miss: miss, k, k 0-0, k two strikes, zone share off mix: all, 0-0, two strikes; under 1 ft two strikes; walks; hit batters %')
for _,q in P.groupby(pd.qcut(P.m,5)): print('  ','%+.3f %.2f %.2f %.2f  %+.3f %+.3f %+.3f  %.3f  %.3f %.2f'%(*q[['m','k','k0','k2','zx','z0','z2','far2','w']].mean()[:9],100*q.h.mean()))
