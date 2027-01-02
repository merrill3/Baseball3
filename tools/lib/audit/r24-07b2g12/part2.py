# 7b2g12 (755) part 2: what kind of ball a slow and a fast swing make, touched balls.   python3 -I -B -W ignore part2.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib755 import *
ST=np.arange(-8,9,2); BN=('other way, past 20','7 to 20 other way','within 7','7 to 20 to pull','past 20 to pull'); P=[10,25,50,75,90]
m,o=theirs(),mine(); M=own(m,lim=9); U=own(o,lim=9)
def prep(q): q=q[(q.res>0)&q.dep.notna()&q.ad.notna()].reset_index(drop=True); q['s']=np.clip(np.round(q.d/2),-4,4).astype(int)+4; q['c']=cell84(q); q['b']=np.digitize(q.ad,DE5); q['u']=q.la-q.aa; return q
M,U=prep(M),prep(U); print('touched, |d| to 9: MLB',len(M),'ours',len(U),'| MLB touched left out: no bat speed, depth or direction %.1f of 100 (fair share of them %.1f, of those kept %.1f)'%((lambda t,n:(100*n.mean(),100*(t.res[n]==2).mean(),100*(t.res[~n]==2).mean()))(m[m.res>0],m[m.res>0][['bs','dep','ad']].isna().any(axis=1))))
def wts(q,mixq,least=5): # a weight a ball: its step's cells at the mix of mixq
    k=q.c.values*9+q.s.values; n=np.bincount(k,minlength=84*9); W=np.bincount(mixq.c,minlength=84)/len(mixq); g=n>=least; cov=[W[g[np.arange(84)*9+j]].sum() for j in range(9)]; w=np.where(g[k],W[q.c.values]/np.maximum(n[k],1),0)/np.maximum(np.array(cov)[q.s.values],1e-9); return w,cov
def sh(q,w,y): return np.array([100*(w*y)[(q.s==j).values].sum() for j in range(9)])
mk=lambda q:dict(fair=q.res==2,f0=(q.res==1)&(q.la<-20),f1=(q.res==1)&(q.la>=-20)&(q.la<25),f2=(q.res==1)&(q.la>=25)&(q.la<50),f3=(q.res==1)&(q.la>=50),fn=(q.res==1)&q.la.isna())
NM=dict(fair='fair',f0='foul under -20',f1='foul -20 to 25',f2='foul 25 to 50',f3='foul 50 up',fn='foul, no reading')
def table(A,B,mixq,T):
    R={}
    for n,q in (('MLB',A),('ours',B)):
        w,cov=wts(q,mixq); R[n]={k:sh(q,w,v.values) for k,v in mk(q).items()}; line(n+': mix covered, of 100',100*np.array(cov))
        yr=[q[q.y==y].reset_index(drop=True) for y in sorted(q.y.unique())]; yw=[wts(x,mixq)[0] for x in yr]; R[n+'y']={k:[sh(x,v,mk(x)[k].values) for x,v in zip(yr,yw)] for k in NM}
    for k,t in NM.items():
        line(t+': MLB',R['MLB'][k]); line('   ours',R['ours'][k])
        if T: [line('   MLB %d'%y,v) for y,v in zip((2024,2025,2026),R['MLBy'][k])]; g=np.array(R['MLBy'][k]); line('   MLB largest gap of two years',np.nanmax(g,0)-np.nanmin(g,0)); g=np.array(R['oursy'][k]); line('   ours largest gap of two seasons',np.nanmax(g,0)-np.nanmin(g,0))
    for n in ('MLB','ours'): line('fair of read balls: '+n,100*R[n]['fair']/(100-R[n]['fn']))
    return R
print('\n=== 2a. Of 100 touched, inside depth x kind x strikes, MLB\'s mix of those cells'); line('step of d, mph',ST,'%+5d'); table(M,U,M,True); w=wts(U,M)[0]
for t,r in (('glanced',(1,)),('backward',(2,)),('beaten down',(3,)),('by the lines',(4,5))): line('   ours, foul '+t,sh(U,w,U.route.isin(r).values))
for k in range(3):
    print(' --',KN[k]); a,b=M[M.kind==k].reset_index(drop=True),U[U.kind==k].reset_index(drop=True); wa,wb=wts(a,a)[0],wts(b,a)[0]
    for t,f in (('fair',lambda q:q.res==2),('foul 25 up',lambda q:(q.res==1)&(q.la>=25)),('foul under 25',lambda q:(q.res==1)&(q.la<25))): line(t+' MLB',sh(a,wa,f(a).values)); line('   ours',sh(b,wb,f(b).values))
print('\n=== 2b. The same by where the bat points (bands on both sides at 20 and 7 degrees)'); print('  balls in each band of 100: MLB',*('%.1f'%v for v in 100*np.bincount(M.b)/len(M)),'ours',*('%.1f'%v for v in 100*np.bincount(U.b)/len(U))); Wb=[]
for j in range(5):
    print(' -- bat',BN[j]); a,b=M[M.b==j].reset_index(drop=True),U[U.b==j].reset_index(drop=True); table(a,b,a,False)
print('\nfair share on each side\'s own fifths of direction'); fa,fb=(np.percentile(q.ad,[20,40,60,80]) for q in (M,U))
for j in range(5): a=M[np.digitize(M.ad,fa)==j].reset_index(drop=True); b=U[np.digitize(U.ad,fb)==j].reset_index(drop=True); line('fifth %d MLB'%(j+1),sh(a,wts(a,a)[0],(a.res==2).values)); line('   ours',sh(b,wts(b,a)[0],(b.res==2).values))
x=M[(M.res==1)&(M.la>=25)]; tot=[((x.s<=2)&(x.b==j)).sum() for j in range(5)]
def extra(q,mixq): w=wts(q,mixq)[0]; y=((q.res==1)&(q.la>=25)).values; i=q.s.values; return np.array([100*(w*y*(q.b.values==j))[i<=2].sum()/3-100*(w*y*(q.b.values==j))[i>=6].sum()/3 for j in range(5)]+[100*(w*((q.res==1).values&~y))[i<=2].sum()/3-100*(w*((q.res==1).values&~y))[i>=6].sum()/3])
print('\nslow (-8 to -4) less fast (+4 to +8), points of 100 touched, same cells: fouls 25 up by band (other way to pull) | all other fouls'); [line(n,extra(q,M),'%+5.1f') for n,q in (('MLB',M),('ours',U))]; [line('   MLB %d'%y,extra(M[M.y==y].reset_index(drop=True),M),'%+5.1f') for y in (2024,2025,2026)]
def qt(q,mixq,v,f): # weighted percentiles by step
    w=wts(q,mixq)[0]; i=f(q).values&q[v].notna().values; return [wq(q[v].values[i&(q.s==j).values],w[i&(q.s==j).values],P) for j in range(9)]
def msd(q,mixq):
    w=wts(q,mixq)[0]; r=[]
    for j in range(9): i=(q.s==j).values&q.u.notna().values; v,z=q.u.values[i],w[i]; a=(v*z).sum()/z.sum(); r.append([a,np.sqrt((z*(v-a)**2).sum()/z.sum())])
    return np.array(r).T
for t,f in (('fair balls',lambda q:q.res==2),('all balls with a reading',lambda q:q.res>0)):
    print('\n=== 2c. Launch, %s: by step, 10 25 50 75 90'%t); line('step',ST,'%+5d')
    a,b=np.array(qt(M,M,'la',f)).T,np.array(qt(U,M,'la',f)).T; Y=[np.array(qt(M[M.y==y].reset_index(drop=True),M,'la',f)).T for y in (2024,2025,2026)]
    for i,p in enumerate(P): line('%dth MLB'%p,a[i],'%5.0f'); line('   ours',b[i],'%5.0f'); g=np.array([v[i] for v in Y]); line('   MLB largest gap of two years',g.max(0)-g.min(0),'%5.0f')
def turn(a,b,mixq,years):
    A,Bb=msd(a,mixq),msd(b,mixq); qa,qb=np.array(qt(a,mixq,'u',lambda q:q.res>0)).T,np.array(qt(b,mixq,'u',lambda q:q.res>0)).T
    for i,t in enumerate(('mean','SD')):
        line(t+' MLB',A[i]); line('   ours',Bb[i])
        if years: g=np.array([msd(a[a.y==y].reset_index(drop=True),mixq)[i] for y in (2024,2025,2026)]); [line('   MLB %d'%y,v) for y,v in zip((2024,2025,2026),g)]; line('   MLB largest gap of two years',g.max(0)-g.min(0)); g=np.array([msd(b[b.y==y].reset_index(drop=True),mixq)[i] for y in SEEDS]); line('   ours largest gap of two seasons',g.max(0)-g.min(0))
    print('   SD at +4 over SD at -4: MLB %.3f ours %.3f'%(A[1][6]/A[1][2],Bb[1][6]/Bb[1][2]))
    for i,p in ((0,10),(2,50),(4,90)): line('%dth MLB'%p,qa[i],'%5.0f'); line('   ours',qb[i],'%5.0f')
print('\n=== 2d. The turn (launch less the climb), all read balls'); line('step',ST,'%+5d'); turn(M,U,M,True)
for j in range(5): print(' -- bat',BN[j]); a=M[M.b==j].reset_index(drop=True); turn(a,U[U.b==j].reset_index(drop=True),a,False)
