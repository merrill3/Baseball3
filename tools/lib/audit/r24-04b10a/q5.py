# Question 5: one rule on paper. Our pitches, each off its pitcher's own mean, turned so it lies along MLB's axis for the type and the arm angle, total size kept.
#   python3 q5.py MLB.pkl OURS.pkl ARMS.tsv      rules: whole (aim and arm together laid on MLB's axis) and arm (only the arm's miss, Command's .48 ft)
import sys; from base10a import *
M,O=[pd.read_pickle(p) for p in sys.argv[1:3]]; rng=np.random.default_rng(10)
def off(D): g=D.groupby(['y','pitcher','t','c','same'],observed=True); return D.assign(ga=g.a.transform('mean'),gz=g.z.transform('mean'))
X=pd.read_csv(sys.argv[3],sep='\t'); X['y']=X.y.astype(str); O['y']=O.y.astype(str); O=O.drop(columns='arm_angle').merge(X,on=['y','pitcher'],how='left'); print('ours without an arm angle',int(O.arm_angle.isna().sum()),'scatter',round(O.sd.mean(),3)); O=off(O); O['arm_angle']=O.arm_angle.fillna(O.arm_angle.median()); O['sd']=O.sd.fillna(.48); tc=O.t.astype(str)
# MLB's rule: the long axis leans with the arm angle (one line for each type), along / across one ratio for each type at the arm's own axis
mr=resid(M); F={}
for t in T:
    q=mr[(mr.t==t)&mr.arm_angle.between(0,75)]; k=pd.cut(q.arm_angle,[0,20,25,30,35,40,45,50,55,75]); g=[(u.arm_angle.mean(),shape(u.ea,u.ez)[0]%180,len(u)) for _,u in q.groupby(k,observed=True) if len(u)>1000]; x,y,n=map(np.array,zip(*g)); c=np.polyfit(x,y,1,w=np.sqrt(n)); th=np.radians(np.polyval(c,q.arm_angle)); L=np.sqrt(((q.ea*np.cos(th)+q.ez*np.sin(th))**2).mean()); A=np.sqrt(((q.ez*np.cos(th)-q.ea*np.sin(th))**2).mean()); F[t]=(c[1],c[0],L,A)
    print('  ',t,'axis = %.0f + %.2f x arm angle; along %.2f across %.2f, ratio %.2f, total %.2f'%(c[1],c[0],L,A,L/A,np.hypot(L,A)),'| ours total %.2f, the arm\'s part of it %.0f %%'%(np.sqrt((lambda q:(q.ea**2+q.ez**2).mean())(resid(O[O.t==t]))),100*2*(O.sd[tc==t]**2).mean()/(lambda q:(q.ea**2+q.ez**2).mean())(resid(O[O.t==t]))))
th=np.radians(tc.map({t:F[t][0] for t in T}).values.astype(float)+tc.map({t:F[t][1] for t in T}).values.astype(float)*O.arm_angle.values); lam=tc.map({t:F[t][2]/F[t][3] for t in T}).values.astype(float)
def lay(u,v,tot2,lam): L=np.sqrt(tot2*lam**2/(1+lam**2)); A=L/lam; c,s=np.cos(th),np.sin(th); p=(u*c+v*s)*L; q=(v*c-u*s)*A; return p*c-q*s,p*s+q*c     # u, v: unit normals side and height; the symmetric root
ea,ez=(O.a-O.ga).values,(O.z-O.gz).values; g=lambda e:np.sqrt((pd.Series(e**2).groupby([O.y.values,O.pitcher.values,tc.values],observed=True).transform('mean')).values); sa,sz=np.maximum(g(ea),.05),np.maximum(g(ez),.05)
u,v=lay(ea/sa,ez/sz,sa**2+sz**2,lam); W=O.assign(a=O.ga+u,z=O.gz+v)
# arm only: the miss inside each pitch isn't in the export, so it is drawn given the pitch's whole deviation (normal aims assumed); its along / across is what MLB's slant needs, 4 at most
VM=O.sd.values**2; draw=lambda e,V:np.minimum(VM/V,1)*e+np.sqrt(np.maximum(VM-VM*VM/V,0))*rng.normal(size=len(e)); m1,m2=draw(ea,sa**2),draw(ez,sz**2)
need=(sa**2+sz**2)*(lam**2-1)/(lam**2+1)/(2*VM); la=np.where(need>=15/17,4,np.sqrt((1+np.minimum(need,.88))/(1-np.minimum(need,.88)))); n1,n2=lay(m1/np.sqrt(VM),m2/np.sqrt(VM),2*VM,la); A=O.assign(a=O.a-m1+n1,z=O.z-m2+n2)
print('the arm\'s lopsidedness needed (1 is a straight line; past 1 the arm alone cannot):',{t:round(float(need[tc.values==t].mean()),2) for t in T})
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
