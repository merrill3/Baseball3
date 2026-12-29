# 7b2f13 (667), parts 2 to 4: the verdict's 55 rows (the three ways by feet, speed and nearest man; hits' share of 100 the infield ended with, by feet and by man): ours less MLB, errors, by season, by year; MLB's years as the model; ours against ours; how often a right model passes. Counts only.   python3 -I -W ignore rule13.py ROWS ARM | RULE ARM ..
import sys; MODE=sys.argv[1]; ARGS=sys.argv[2:]; NOPRINT=1; sys.path.insert(0,'../r24-07b2f12'); sys.argv=['x',ARGS[0]]; src=open('../r24-07b2f12/ways12.py').read(); exec(src); from multiprocessing import Pool
W3=('out','hit','through'); LAB=['%s, %s ft'%(w,f) for f in FN for w in W3]+['%s, %s mph'%(w,e) for e in EN for w in W3]+['hits of 100 ended with, %s ft'%f for f in FN]+['%s, %s'%(w,n) for n in NP for w in W3]+['hits of 100 ended with, %s'%n for n in NP]
FAM=np.array(['feet']*18+['speed']*15+['share, feet']*6+['man']*12+['share, man']*4); OLD=tuple(range(607,611)); SETS=((631,632,633,634),(619,620,621,622),(607,608,609,610)); NR=len(LAB)
def side(z,K=None):   # what vec needs of one side, one draw: box by speed and feet, box by man and feet, mix, the three ways
    Y=ym(z) if K is None else yo(z,K); return dict(b=box(z).astype(int),n=(z.near.values.astype(int)*6+np.digitize(z.f,F6[1:-1])).astype(int),k=mix(z).astype(int),Y=[np.asarray(y,float) for y in Y])
def tab(R,wr,M,wm,key,nb):   # the reference's shares; the model's on its mix in each box
    N=nb*NK; kr,km=R[key]*NK+R['k'],M[key]*NK+M['k']; cr=np.bincount(kr,wr,N); cm=np.bincount(km,wm,N); g=cm>0; t=np.bincount(R[key],wr,nb); A=np.stack([np.bincount(R[key],wr*y,nb) for y in R['Y'][:3]],1)/np.maximum(t,1e-9)[:,None]; w=(cr*g).reshape(nb,NK); B=np.stack([(w*(np.bincount(km,wm*y,N)/np.maximum(cm,1e-9)).reshape(nb,NK)).sum(1) for y in M['Y'][:3]],1)/np.maximum(w.sum(1),1e-9)[:,None]; s=1000*t[:,None]/t.sum(); return s*A,s*B
def vec(R,wr,M,wm):
    a,b=[x.reshape(5,6,3) for x in tab(R,wr,M,wm,'b',30)]; c,d=[x.reshape(4,6,3).sum(1) for x in tab(R,wr,M,wm,'n',24)]; h=lambda x:100*x[:,1]/(x[:,0]+x[:,1]); D=lambda x,y,ax:(y-x).sum(ax).ravel(); return np.r_[D(a,b,0),D(a,b,1),h(b.sum(0))-h(a.sum(0)),(d-c).ravel(),h(d)-h(c)]
def lev(R,wr,M,wm): a,b=[x.reshape(5,6,3) for x in tab(R,wr,M,wm,'b',30)]; c,d=[x.reshape(4,6,3).sum(1) for x in tab(R,wr,M,wm,'n',24)]; h=lambda x:100*x[:,1]/(x[:,0]+x[:,1]); return [np.r_[p.sum(0).ravel(),p.sum(1).ravel(),h(p.sum(0)),q.ravel(),h(q)] for p,q in ((a,c),(b,d))]
def getm():
    U=usual(None,True); L=[]
    for s in DR: m=mine(s); m['f'],m['near']=aside_(m,U); L.append(m)
    return L
def geto(arm,seeds):
    global SEEDS; SEEDS=seeds; K=kinds(arm); L=[]; U=None
    for s in DR: z=oursat(arm,s+9); U=usual(z,False) if U is None else U; z['f'],z['near']=aside_(z,U); L.append(z)
    return L,K
one=lambda S:np.ones(len(S['k'])); sel=lambda S,q:dict(b=S['b'][q],n=S['n'][q],k=S['k'][q],Y=[y[q] for y in S['Y']])
def job(t):   # one comparison's error draws: ref and model names, which rows of each, which units are drawn
    r,m,qr,qm,n,seed=t; R,M=sel(G[r],qr),sel(G[m],qm); gr,gm=[UN[x][q] for x,q in ((r,qr),(m,qm))]; rng=np.random.default_rng(seed); o=[]
    for _ in range(n): a=rng.poisson(1,gr.max()+1)[gr].astype(float); b=rng.poisson(1,gm.max()+1)[gm].astype(float); o.append(vec(R,a,M,b))
    return np.array(o)
def boots(r,m,qr,qm,n=200): 
    with Pool(4) as P: return np.concatenate(P.map(job,[(r,m,qr,qm,n//4,s) for s in range(4)]))
def drop(D): return D
MM=getm(); G={}; UN={}; ALL={}
for i,m in enumerate(MM): G['M%d'%i]=side(m)
UN['M0']=pd.factorize(MM[0].game_pk)[0]; YR=MM[0].y.values
def addarm(arm,seeds,name):
    L,K=geto(arm,seeds)
    for i,o in enumerate(L): G['%s%d'%(name,i)]=side(o,K)
    UN[name+'0']=np.arange(len(K)); ALL[name]=(L[0].s.values.astype(int),K); return L,K
def point(name,qm=None,qr=None,ref='M'): return np.mean([vec(*(lambda R,M:(R,one(R),M,one(M)))(G[ref+str(i)] if qr is None else sel(G[ref+str(i)],qr),G[name+str(i)] if qm is None else sel(G[name+str(i)],qm))) for i in range(3)],0)
full=lambda n:np.ones(len(G[n+'0']['k']),bool)
if __name__=='__main__' and MODE=='ROWS':
    arm=ARGS[0]; addarm(arm,SETS[0],'A'); D=point('A'); B=boots('M0','A0',full('M'),full('A')); e=B.std(0); S=ALL['A'][0]; se=[point('A',S==s) for s in SETS[0]]; yr=[point('A',None,YR==y) for y in (2024,2025,2026)]; L=np.mean([lev(G['M%d'%i],one(G['M%d'%i]),G['A%d'%i],one(G['A%d'%i])) for i in range(3)],0)
    print('%s: the row | MLB, ours | ours less MLB (error, balls); in errors | seasons 631 632 633 634 | years 2024 2025 2026'%arm)
    for i,l in enumerate(LAB): print('  %-36s %6.1f %6.1f | %+5.1f (%.1f) %+5.1f | %s | %s'%(l,L[0][i],L[1][i],D[i],e[i],D[i]/e[i],' '.join('%+5.1f'%x[i] for x in se),' '.join('%+5.1f'%x[i] for x in yr)))
    z=abs(D/e); print('past 2 errors %d of 55, past 3 %d; largest miss of 1,000: feet %.1f, speed %.1f, man %.1f'%((z>2).sum(),(z>3).sum(),*(abs(D[FAM==f]).max() for f in ('feet','speed','man'))))
if __name__=='__main__' and MODE=='RULE':
    tell=lambda z:'past 2 %2d, past 3 %d, largest %.1f (%s)'%((abs(z)>2).sum(),(abs(z)>3).sum(),abs(z).max(),LAB[abs(z).argmax()]); Z=[]
    print('1. each MLB year as the model, against the other two (error by games on both sides)')
    for y in (2024,2025,2026): q=YR==y; D=point('M',q,~q); e=boots('M0','M0',~q,q).std(0); Z.append((D,e)); print('  %d: %s; largest miss of 1,000 by feet %.1f, speed %.1f, man %.1f; feet, out: %s'%(y,tell(D/e),*(abs(D[FAM==f]).max() for f in ('feet','speed','man')),' '.join('%+.1f (%.1f)'%(D[i],e[i]) for i in range(0,18,3))))
    zz=np.array([d/e for d,e in Z]); F=('feet','speed','share, feet','man','share, man'); RM={f:(zz[:,FAM==f]**2).mean() for f in F}; print('  mean squared z by family (1: the years agree as far as the balls can say): '+'; '.join('%s %.2f'%(f,v) for f,v in RM.items())+'; all %.2f'%(zz**2).mean())
    yr=np.array([[*Z[k][0]] for k in range(3)]); big=[(abs(yr[:,i]).max(),LAB[i]) for i in range(18)]; print('  a year against the other two, by feet, largest of 1,000: %.1f (%s)'%max(big))
    print('2. ours against ours, four seasons as the model against four'); 
    for i,s in enumerate(SETS): addarm('hb3',s,'S%d_'%i)
    zo=[]
    for i,j in ((0,1),(0,2),(1,2)): a,b='S%d_'%i,'S%d_'%j; D=point(b,ref=a); e=boots(a+'0',b+'0',full(a),full(b),100).std(0); zo.append(D/e); print('  %s against %s: %s'%(SETS[j],SETS[i],tell(D/e)))
    print('  mean squared z %.2f'%(np.array(zo)**2).mean())
    addarm('hb3',SETS[0],'A'); B=boots('M0','A0',full('M'),full('A'),600); e0=B.std(0); X=(B-B.mean(0))/e0/np.sqrt(len(B)-1); rng=np.random.default_rng(1); N0=rng.standard_normal((10000,len(B)))@X; wl=np.linalg.eigvalsh(X.T@X); print('3. a right model\'s verdict, four seasons against MLB\'s three years: 55 rows, worth %.0f separate ones (from their correlation)'%(wl.sum()**2/(wl**2).sum()))
    # the years' share: a true year-to-year spread, one number a family, as a share of the year fold's own error squared; the verdict's MLB is a mean of three years
    ef=np.sqrt(np.mean([e**2 for _,e in Z],0)); tau2=np.array([max(RM[f]-1,0) for f in FAM])*ef**2*2/3; vy=tau2/3; e1=np.sqrt(e0**2+vy); N1=(N0*e0+rng.standard_normal(N0.shape)*np.sqrt(vy))
    for t,n in (('balls only, truth and error',N0),('years in the truth, not in the error',N1/e0),('years in both',N1/e1)):
        a=abs(n); print('  %-38s K at most past two, none past 3 errors: '%t+' '.join('K%d %.1f'%(k,100*((a.max(1)<=3)&((a>2).sum(1)<=k)).mean()) for k in (2,3,4,5,6,8,10))+' | none past 3 alone %.1f; none past 3.5 and K: %s; none past 4 and K: %s | rows past 2, mean %.1f, 9 in 10 at or under %d; the largest, 9 in 10 under %.2f'%(100*(a.max(1)<=3).mean(),' '.join('K%d %.1f'%(k,100*((a.max(1)<=3.5)&((a>2).sum(1)<=k)).mean()) for k in (3,4,5,6,8)),' '.join('K%d %.1f'%(k,100*((a.max(1)<=4)&((a>2).sum(1)<=k)).mean()) for k in (3,4,5,6,8)),(a>2).sum(1).mean(),np.quantile((a>2).sum(1),.9),np.quantile(a.max(1),.9)))
    print('  the errors, middle of each family, balls; with the years: '+'; '.join('%s %.2f %.2f'%(f,np.median(e0[FAM==f]),np.median(e1[FAM==f])) for f in F)); np.save('/root/w/e13.npy',np.c_[e0,e1])
    print('4. where the arms stand (build seeds: a reading, no verdict)')
    for a in ARGS: addarm(a,SETS[0],'V'); D=point('V'); print('  %-6s balls\' error: %s | with the years: %s | by family past 2, past 3: %s'%(a,tell(D/e0),tell(D/e1),'; '.join('%s %d %d'%(f,(abs(D/e1)[FAM==f]>2).sum(),(abs(D/e1)[FAM==f]>3).sum()) for f in F)))
