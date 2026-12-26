# MLB: at the same place, type, strikes and bat direction, how misses depend on who swings: the hitter's own misses, bat speed and climb (attack angle for his direction), all from the OTHER half of his games. Points and log-odds a true-ish sd (within thirds and by regression), by direction.   part1.py
import sys; from swings import *
D=pd.read_pickle('/root/w/mlbsw.pkl'); D=D[(D.bs>50)&D.aa.notna()].reset_index(drop=True); D['h']=(D.game%2).astype(int); D['m']=D.miss.astype(float)
e=np.array([-91,-40,-30,-20,-10,0,10,20,30,91]); B=len(e)-1; D['db']=np.clip(np.digitize(D.ad.values,e)-1,0,B-1); g=D.g.values
# leave place, type, strikes and direction out: expected miss of a cell, then a smooth part
D['pz']=np.clip(np.digitize(D.z.values,[.6,1.2,1.6,2.2,2.9,3.5]),0,6); D['px']=np.digitize(D.in_.values,[-1.2,-.83,-.3,.3,.83,1.2])
k=((D.t*3+D.s)*49+D.pz*7+D.px)*B+D.db; N=np.bincount(k); M=np.bincount(k,D.m)/np.maximum(N,1); D['e']=M[k.values]; D=D[N[k.values]>=8].reset_index(drop=True); g=D.g.values; D['r']=D.m-D.e
D['w']=D.e*(1-D.e)  # a hitter's shift in log-odds: sum of residuals over sum of p(1-p)
aa=D.groupby([D.g,D.db,D.pz]).aa.transform('mean'); D['ca']=D.aa-aa
H=D.groupby(['bat','h']).agg(n=('r','size'),r=('r','sum'),w=('w','sum'),bs=('bs','mean'),ca=('ca','mean')); H=H[H.n>=250]; H['q']=H.r/H.w
other=pd.MultiIndex.from_arrays([D.bat.values,1-D.h.values]); X=np.column_stack([H[c].reindex(other).values for c in ('q','bs','ca')]); ok=np.isfinite(X).all(1); D=D[ok].reset_index(drop=True); X=X[ok]; print('swings',len(D),'hitter halves',len(H)); U=H.unstack().dropna(); print('the two halves of a hitter agree: own misses %.2f, bat speed %.2f, climb %.2f; sds %.3f log-odds, %.2f mph, %.2f degrees; ties: misses-speed %.2f misses-climb %.2f speed-climb %.2f'%(*[np.corrcoef(U[c][0],U[c][1])[0,1] for c in ('q','bs','ca')],*[(np.cov(U[c][0],U[c][1])[0,1])**.5 for c in ('q','bs','ca')],np.corrcoef(U.q[0],U.bs[1])[0,1],np.corrcoef(U.q[0],U.ca[1])[0,1],np.corrcoef(U.bs[0],U.ca[1])[0,1]))
sd=[(np.cov(U[c][0],U[c][1])[0,1])**.5 for c in ('q','bs','ca')]; rel=[np.corrcoef(U[c][0],U[c][1])[0,1] for c in ('q','bs','ca')]; Z=(X-X.mean(0))/np.array(sd)
F=lambda a,f='%+.2f':' '.join(f%v for v in a)
def lo(z,m):   # log-odds a sd of each column of z, at the same cell: one weighted step, then its error
    w=D.w.values[m]; A=z[m]; G=(A*w[:,None]).T@A; b=np.linalg.solve(G,A.T@D.r.values[m]); return b,np.sqrt(np.diag(np.linalg.inv(G)))
nm=['-91:-40','-40:-30','-30:-20','-20:-10','-10:0','0:10','10:20','20:30','30:91']
for i in range(3):
    print('==',GN[i],'by direction',' '.join(nm)); s=[(g[ok]==i)&(D.db.values==b) if len(g)!=len(D) else (g==i)&(D.db.values==b) for b in range(B)]
    print('   swings %',F([100*q.mean()*len(D)/((D.g==i).sum()) for q in s],'%.0f'),'| missed %',F([100*D.m.values[q].mean() for q in s],'%.0f'))
    print('   own misses alone, log-odds a true sd',F([lo(Z[:,:1],q)[0][0]/1 for q in s]),'| points',F([100*lo(Z[:,:1],q)[0][0]*D.w.values[q].mean() for q in s],'%+.1f'),'| error',F([lo(Z[:,:1],q)[1][0] for q in s],'%.2f'))
    r=[lo(Z[:,1:],q) for q in s]; print('   bat speed (a sd, climb beside it)',F([v[0][0] for v in r]),'| climb',F([v[0][1] for v in r]),'| error',F([v[1][0] for v in r],'%.2f'))
    r=[lo(Z,q) for q in s]; print('   all three: own',F([v[0][0] for v in r]),'| speed',F([v[0][1] for v in r]),'| climb',F([v[0][2] for v in r]))
    for n,c in (('own',0),('speed',1),('climb',2)):
        q=np.quantile(Z[D.g.values==i][:,c],[0,1/3,2/3,1]); f=lambda a,b:[100*(D.r.values[m2].mean()+D.m.values[m].mean()) if m2.sum()>50 else np.nan for m in s for m2 in [m&(Z[:,c]>=a)&(Z[:,c]<=b)]]; print('   thirds by',n,'| low',F(f(q[0],q[1]),'%.0f'),'| high',F(f(q[2],q[3]),'%.0f'))
