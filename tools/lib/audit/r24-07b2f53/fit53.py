# 7b2f53 (721): run by part2.py fit: the fit, its errors and trades, and part 3's rows
proof46(A); m=runners(low(mlb53()),['v']); mm=low(mlb53()); m['st']=(mm.on1*1+mm.on2*2+mm.on3*4).astype(int).reindex(m.i).values; say=out('part2.txt'); T=lambda *a:say(*a,top=True)
pp=Paper(); r0=pp.rows((0,0,0)); OB=[[sel(m,b,**k) for b,k in c] for c in PC]; OU=[[sel(r0,b,**k) for b,k in c] for c in PC]
def pin(db): return 100*np.array([db[OB[0][0]].mean()]+[db[a].mean()-db[b].mean() for a,b in OB[1:]])
y=m.db.values*1.; pins=pin(y); E2=[]
for o,u in zip(OB,OU): E2.append(100*np.sqrt(sum(max(bi(y[a].mean(),a.sum()),np.std([y[a&(m.y==z).values].mean() for z in (2024,2025,2026)],ddof=1)/3**.5)**2+bi(y[a].mean(),b.sum())**2 for a,b in zip(o,u))))
E2=np.array(E2); T('pins, MLB (both sides\' error): level %.1f (%.1f); forced less not, second under 10, middle men %+.1f (%.1f); corner less middle, first empty %+.1f (%.1f)'%tuple(x for z in zip(pins,E2) for x in z)); T('runners: MLB %d, ours %d; ours going with the pitch, left out: %d'%(len(m),len(r0),(pp.go&pp.on).sum()))
lo,hi=(-2,-1,-.5),(2,3,4); best=None
for z0 in ((.2,.2,.5),(.5,.2,1.5),(.3,.0,.1),(.6,.8,2.5),(0,.3,1)):
    val,f=fit(pp,r0,pins,E2,z0,lo,hi)
    if best is None or f.cost<best.cost: best=f
    say('  start',z0,'->',np.round(f.x,3),'misfit %.2f'%(2*f.cost))
x=best.x; J=np.stack([(val(x+d)-val(x-d))/(2*np.abs(d).sum()) for d in np.diag([.05,.05,.15])],1); C=np.linalg.pinv((J/E2[:,None]).T@(J/E2[:,None])); se=np.sqrt(np.diag(C)); N=('gap','lean','wait')
T('FIT: '+'; '.join('%s %+.2f s (%.2f)'%z for z in zip(N,x,se))+'; misfit %.2f; the pins then %s'%(2*best.cost,np.round(val(x),1))); T('  trades (correlation): gap and lean %+.2f, gap and wait %+.2f, lean and wait %+.2f'%tuple(C[i,j]/se[i]/se[j] for i,j in ((0,1),(0,2),(1,2)))); T('  slopes, of 100 a second, pins down, numbers across:',np.round(J,0).tolist())
T('  late that goes with read .2 .4 .6 .9: '+' '.join('%.2f'%(x[0]+q) for q in (.2,.4,.6,.9)))
for w in (0,.5,1,1.5,2,3,4): say('  wait held at %.1f: the pins %s'%(w,np.round(val((x[0],x[1],w)),1)))
rng=np.random.default_rng(1); ip,ic=np.unique(m.i.values,return_inverse=True); B=[]
for _ in range(60): 
    w=rng.multinomial(len(ip),np.ones(len(ip))/len(ip))[ic].astype(float); av=lambda a:np.average(y[a],weights=w[a]); q=100*np.array([av(OB[0][0])]+[av(a)-av(b) for a,b in OB[1:]]); B.append(fit(pp,r0,q,E2,x,lo,hi)[1].x)
B=np.array(B); T('  60 redraws of MLB\'s plays: 16th, middle, 84th: '+'; '.join('%s %s'%(n,np.round(np.quantile(B[:,i],[.16,.5,.84]),2).tolist()) for i,n in enumerate(N))+'; wait at an end of its range in %d'%((B[:,2]<-.49)|(B[:,2]>3.99)).sum())
r=pp.rows(x); al=pp.rows(x,one=False); r['alone']=al.p.values
def line(n,b,k,a=None,c=None):
    a=r if a is None else a; c=m if c is None else c; z,w=a[sel(a,b,**k)],c[sel(c,b,**k)]; s=sh(w); v=100*z.p.mean(); e=np.hypot(s[1],100*bi(v/100,len(z))); T('  %-38s %.1f for %.1f (%.1f), %+.1f errors, of %d and %d'%(n,v,s[0],s[1],(v-s[0])/e,len(z),len(w))); return (v-s[0])/e
T('PART 3, not fitted: paper for MLB'); D=[line(*q) for q in ROWS]; T('  past two errors: %d of %d'%(sum(abs(d)>2 for d in D),len(D)))
T('WHO IS PAST THE FORM: the fall across seconds in the air, by state (unfitted)')
for st,n in ((2,'second alone'),(4,'third alone'),(1,'first alone')):
    for bn,a,b in BANDS: line('%s, %s'%(n,bn),None,dict(tc=(a,b)),r[r.st==st],m[m.st==st])
T('CROWDING: paper racing one runner | each alone')
for b,f,n in ((1,None,'first'),(2,True,'second, taken'),(2,False,'second, empty'),(3,True,'third, full'),(3,False,'third, not full')): z=r[(r.b==b)&((r.f==f) if f is not None else True)]; T('  %-16s %.1f | %.1f'%(n,100*z.p.mean(),100*z.alone.mean()))
# a right model: the paper true, MLB's plays drawn again (at most one runner a play), every row read with its own error
q=r.p.values; RA=[(sel(r,b,**k),sel(m,b,**k)) for _,b,k in ROWS]; ok=0; n2=[]
P=pp.p(x); tot=P.sum(1); R=2000
mi=m.i.values; mb=m.b.values; key={s:np.where(pp.o.st.values==s)[0] if 'st' in pp.o else None for s in range(1,8)}; ost=(pp.o.on1*1+pp.o.on2*2+pp.o.on3*4).astype(int).values
mp=mm.copy(); mst=(mp.on1*1+mp.on2*2+mp.on3*4).astype(int).values; lb=lambda la:np.digitize(la,[10]); pos={v:i for i,v in enumerate(mp.index)}; pool={}
tb=lambda t:np.digitize(t,[.8,1.2])
ok_=(mm.tc.notna()).values; kM=list(zip(mst,mp.who.astype(int).values,lb(mp.la.values),tb(mp.tc.fillna(1).values))); kO={}
for i,t in enumerate(zip(ost,pp.o.who.astype(int).values,lb(pp.o.la.values),tb(pp.o.tc.values))): kO.setdefault(t,[]).append(i); kO.setdefault(t[:3],[]).append(i); kO.setdefault(t[:2],[]).append(i); kO.setdefault(t[0],[]).append(i)
PM=np.stack([P[kO.get(t,kO.get(t[:3],kO.get(t[:2],kO[t[0]])))].mean(0) for t in kM]); cum=np.cumsum(PM,1); pi=np.array([pos[i] for i in mi])
TR=[PM[pi[c],mb[c]-1].mean() for _,c in RA]; NO=[a.sum() for a,_ in RA]; yr=m.y.values
for _ in range(R):
    u=rng.random(len(PM)); hit=(u[:,None]>=np.c_[np.zeros(len(PM)),cum[:,:2]])&(u[:,None]<cum); d=hit[pi,mb-1]; k=0
    for (_,c),t,no in zip(RA,TR,NO):
        h=d[c]; p_=h.mean(); yy=yr[c]; e=max(bi(p_,len(h)),np.std([h[yy==z].mean() for z in (2024,2025,2026)],ddof=1)/3**.5); ours=rng.normal(t,bi(t,no)); k+=abs(ours-p_)>2*max(np.hypot(e,bi(ours if 0<ours<1 else t,no)),1e-9)
    ok+=k==0; n2.append(k)
T('a right model has all %d within two errors %.0f times in 100; at most 2 past, %.0f; at most 3, %.0f'%(len(ROWS),100*ok/R,100*np.mean(np.array(n2)<=2),100*np.mean(np.array(n2)<=3)))
