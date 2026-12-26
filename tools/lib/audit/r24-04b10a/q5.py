# Question 5: one rule on paper. Our pitches, each off its pitcher's own mean, turned so side and height tie at MLB's r, spreads kept.
#   python3 q5.py MLB.pkl OURS.pkl      rules: whole (aim and arm together at MLB's r) and arm (only the arm's .48 ft miss turned, as far as it goes: r .95 at most)
import sys; from base10a import *
M,O=[pd.read_pickle(p) for p in sys.argv[1:3]]; rng=np.random.default_rng(10); VM=.48**2
def off(D): g=D.groupby(['y','pitcher','t','c','same'],observed=True); return D.assign(ga=g.a.transform('mean'),gz=g.z.transform('mean'))
mr=resid(M); R={t:shape(q.ea,q.ez)[3] for t in T for q in [mr[mr.t==t]]}; O=off(O); tc=O.t.astype(str); r=tc.map(R).values.astype(float); print('r by type',{k:round(v,2) for k,v in R.items()})
def turn(u,v,r): p,q=np.sqrt((1+np.sqrt(1-r*r))/2),0; q=r/(2*p); return p*u+q*v,q*u+p*v      # symmetric root of [[1,r],[r,1]]
ea,ez=(O.a-O.ga).values,(O.z-O.gz).values; g=lambda e:np.sqrt((pd.Series(e**2).groupby([O.y.values,O.pitcher.values,tc.values],observed=True).transform('mean')).values)
sa,sz=g(ea),g(ez); u,v=turn(ea/sa,ez/sz,r); W=O.assign(a=O.ga+u*sa,z=O.gz+v*sz)
# arm only: the miss inside each pitch isn't in the export, so it is drawn given the pitch's whole deviation (normal aims assumed)
va,vz=sa**2,sz**2; draw=lambda e,V:VM/V*e+np.sqrt(np.maximum(VM-VM*VM/V,0))*rng.normal(size=len(e)); m1,m2=draw(ea,va),draw(ez,vz); ra=np.clip(r*sa*sz/VM,-.95,.95); n1,n2=turn(m1,m2,ra); A=O.assign(a=O.a-m1+n1,z=O.z-m2+n2)
print('r the arm alone would need',{t:round(float((r*sa*sz/VM)[tc.values==t].mean()),2) for t in T})
S=[('MLB',M),('ours',O),('whole',W),('arm',A)]
for n,D in S: D['px']=np.where(D.p_throws=='R',-D.a,D.a); D['s']=(D.c%10); D['b']=(D.c//10); D['in']=(D.px.abs()<=.83)&D.z.between(1.6,3.4); D['ins']=np.where(D.stand=='R',-D.px,D.px)
e=resid(W); f=resid(A); print('r after: whole',{t:round(shape(q.ea,q.ez)[3],2) for t in T for q in [e[e.t==t]]},'arm',{t:round(shape(q.ea,q.ez)[3],2) for t in T for q in [f[f.t==t]]})
print('1. in the zone (.83 ft, 1.6 to 3.4) by count'); C=(0,1,2,10,11,12,20,21,22,30,31,32)
for n,D in S: print('  %-6s'%n,' '.join('%d-%d %4.1f'%(c//10,c%10,100*D['in'][D.c==c].mean()) for c in C))
yr=[M[M.y==y] for y in M.y.unique()]; print('   MLB years range',' '.join('%.1f'%(100*np.ptp([d['in'][d.c==c].mean() for d in yr])) for c in C))
print('2. nine boxes, share of pitches: above, level, below x arm side, over the plate, glove side; under two strikes | two strikes')
B=lambda D:[100*((D.z>3.4)&k).mean() for k in K(D)]+[100*(D.z.between(1.6,3.4)&k).mean() for k in K(D)]+[100*((D.z<1.6)&k).mean() for k in K(D)]; K=lambda D:(D.a>.83,D.a.abs()<=.83,D.a<-.83)
for ts in (('FF',),('SI',),('SL','ST'),('CU',),('CH','FS')):
    for n,D in S: q=D[D.t.isin(ts)]; h=lambda x:'%4.1f %4.1f %4.1f / %4.1f %4.1f %4.1f / %4.1f %4.1f %4.1f'%tuple(B(x)); print('  %-5s %-6s'%('+'.join(ts),n),h(q[q.s<2]),' | ',h(q[q.s==2]))
print('   misfit, sum of absolute gaps to MLB over the 9 boxes x 8 types x 2, points:',{n:round(sum(abs(np.array(B(D[(D.t==t)&((D.s==2)==k)]))-np.array(B(M[(M.t==t)&((M.s==2)==k)]))).sum()/16 for t in T for k in (0,1)),1) for n,D in S[1:]},'MLB year on year',round(sum(abs(np.array(B(yr[0][(yr[0].t==t)&((yr[0].s==2)==k)]))-np.array(B(yr[-1][(yr[-1].t==t)&((yr[-1].s==2)==k)]))).sum()/16 for t in T for k in (0,1)),1))
print('3. hit batters per 1,000 pitches, same / other side, ratio; share of them under 2 ft, 2-3.5, over 3.5: same | other. real, then by our own chance (PITCH.hbp) on every pitch')
def H(D,w): 
    x=lambda k:(w[k].sum()/k.sum()*1000,*[100*w[k&z].sum()/w[k].sum() for z in (D.z<2,D.z.between(2,3.5),D.z>3.5)]); s,o=x(D.same),x(~D.same); return '%.2f / %.2f = %.2f ; %.0f %.0f %.0f | %.0f %.0f %.0f'%(s[0],o[0],s[0]/o[0],*s[1:],*o[1:])
P=lambda D:pd.Series(np.where(D.ins>.83,1/(1+np.exp(10-3.52*D.ins-1.0*(D.z<1)-2.44*(D.z>=3))),0),index=D.index)
print('   real: MLB',H(M,M.hbp.astype(float)),'\n         ours',H(O,O.hbp.astype(float)))
for n,D in S: print('   chance: %-6s'%n,H(D,P(D)))
print('4. under 1 ft, % of pitches, all; two strikes; by type'); 
for n,D in S: print('  %-6s %.2f %.2f'%(n,100*(D.z<1).mean(),100*(D.z<1)[D.s==2].mean()),' '.join('%s %.1f'%(t,100*(D.z<1)[D.t==t].mean()) for t in T))
print('5. bases full: walks per 100 batters; in the zone all, 3 balls (else, 3 balls)')
for n,D in S: q=D[D.full]; e=D[~D.full]; print('  %-6s'%n,('%.1f (else %.1f)'%(100*q.bb.sum()/q.pa.sum(),100*e.bb.sum()/e.pa.sum()) if n in('MLB','ours') else '-'),'%.1f %.1f (%.1f)'%(100*q['in'].mean(),100*q['in'][q.b==3].mean(),100*e['in'][e.b==3].mean()))
