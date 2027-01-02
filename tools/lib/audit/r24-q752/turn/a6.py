import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from steps import *
m=mlb(); o=ours(); SI,HT=thirds(m); M=cuts(prep(m),SI,HT); U=cuts(prep(o),SI,HT)
def wq(x,w,p): i=np.argsort(x); c=np.cumsum(w[i])/w.sum(); return x[i][np.minimum(np.searchsorted(c,np.array(p)/100),len(x)-1)]
def same(q,cell,val='d',isM=True,B=100):
    c=pd.factorize(cell)[0]; nc=c.max()+1; a=(q.res==0).values; v=q[val].values
    n1=np.bincount(c[a],minlength=nc); n0=np.bincount(c[~a],minlength=nc); ok=(n0>0)[c]; cov=100*(a&ok).sum()/a.sum()
    w=(n1/np.maximum(n0,1))[c[~a]]; x=v[~a]; y=v[a&ok]; mu=(x*w).sum()/w.sum(); sd=np.sqrt((w*(x-mu)**2).sum()/w.sum())
    out=np.array([y.mean()-mu,y.std()-sd,*(np.percentile(y,[10,50,90])-wq(x,w,[10,50,90]))])
    # error of the mean diff
    if isM:
        f,_=pd.factorize(q.who); nb=f.max()+1; key=f*nc+c
        def mat(i,vals): return np.bincount(key[i],vals,nb*nc).reshape(nb,nc)
        S1=mat(a&ok,v[a&ok]); N1=mat(a&ok,np.ones((a&ok).sum())); S0=mat(~a,v[~a]); N0=mat(~a,np.ones((~a).sum())); r=np.random.default_rng(2); D=[]
        for _ in range(B):
            wt=np.bincount(r.integers(0,nb,nb),minlength=nb).astype(float); s1,n1_,s0,n0_=wt@S1,wt@N1,wt@S0,wt@N0; g=(n0_>0)&(n1_>0); D.append(s1[g].sum()/n1_[g].sum()-(n1_[g]*s0[g]/n0_[g]).sum()/n1_[g].sum())
        e=np.std(D)
    else:
        Y=[]
        for s in sorted(q.y.unique()):
            i=(q.y==s).values; cc=pd.factorize(cell[i])[0]; aa=a[i]; vv=v[i]; k1=np.bincount(cc[aa],minlength=cc.max()+1); k0=np.bincount(cc[~aa],minlength=cc.max()+1); g=(k0>0)[cc]; ww=(k1/np.maximum(k0,1))[cc[~aa]]; Y.append(vv[aa&g].mean()-(vv[~aa]*ww).sum()/ww.sum())
        e=np.std(Y,ddof=1)/2
    return out,e,cov
coarse=lambda q:(q.kind*1000+q.v*100+q.sd*20+q.ht*4+q.two).values
fine=lambda q:(q.kind*1e6+q.v*1e5+q.sd*1e4+q.ht*1e3+q.balls*10+q.st).values
print('C5: missed less touched bat speed (over own mean) at the same cell: mean (se), SD, p10, p50, p90 differences')
for k,kn in ((None,'all'),(0,'fastballs'),(1,'breaking'),(2,'off-speed')):
    for n,q,isM in (('MLB',M,True),('ours',U,False)):
        x=q if k is None else q[q.kind==k].reset_index(drop=True)
        for cn,cf in (('coarse',coarse),('fine(count)',fine)):
            v,e,cov=same(x,cf(x),'d',isM); print('  %-10s %-5s %-11s mean %+.2f (%.2f) sd %+.2f p10 %+.2f p50 %+.2f p90 %+.2f  [misses matched %.1f]'%(kn,n,cn,v[0],e,*v[1:],cov))
print('\nMLB only: swing length (ft), missed less touched at the same cell; and bat speed with swing-length bin (0.5 ft) ALSO held; tips separate')
for k,kn in ((0,'fastballs'),(1,'breaking'),(2,'off-speed')):
    x=M[(M.kind==k)&M.sl.notna()].reset_index(drop=True); v,e,c=same(x,fine(x),'sl'); print('  %-10s swing length: mean %+.2f (%.2f) sd %+.2f p10 %+.2f p50 %+.2f p90 %+.2f'%(kn,v[0],e,*v[1:]))
    cell=fine(x)*100+np.clip(np.floor(x.sl.values/0.5),8,19); v,e,c=same(x,cell,'d'); print('  %-10s bat speed, swing length held too: mean %+.2f (%.2f) sd %+.2f p10 %+.2f p50 %+.2f p90 %+.2f [matched %.1f]'%(kn,v[0],e,*v[1:],c))
    y=x[~x.tip].reset_index(drop=True); v,e,c=same(y,fine(y),'d'); print('  %-10s bat speed, foul tips dropped: mean %+.2f (%.2f)'%(kn,v[0],e)); y=x[~x.blocked].reset_index(drop=True); v,e,c=same(y,fine(y),'d'); print('  %-10s bat speed, blocked dropped: mean %+.2f (%.2f)'%(kn,v[0],e))
# floors for C5
print('\nC5 mean by floor (fine cells): floor 0 no 10-mph limit / floor 40 / 60')
for fl,lim in ((0,999),(0,10),(40,10),(60,10)):
    Mx=cuts(prep(m,floor=fl,lim=lim),SI,HT); Ux=cuts(prep(o,floor=fl,lim=lim),SI,HT)
    print('  floor %d lim %d:'%(fl,lim),' | '.join('%s MLB %+.2f ours %+.2f'%(kn,same(Mx[Mx.kind==k].reset_index(drop=True),fine(Mx[Mx.kind==k]),'d',True,B=20)[0][0],same(Ux[Ux.kind==k].reset_index(drop=True),fine(Ux[Ux.kind==k]),'d',False)[0][0]) for k,kn in ((0,'fast'),(1,'break'),(2,'off'))))
# raw distributions of d by outcome
print('\nd by outcome: mean sd p10 p50 p90')
for n,q in (('MLB',M),('ours',U)):
    for j,r in enumerate(('missed','foul','fair')): x=q.d[q.res==j].values; print('  %-5s %-7s %+.2f %.2f %+.1f %+.1f %+.1f'%(n,r,x.mean(),x.std(),*np.percentile(x,[10,50,90])))
# MLB fastballs: survivor test along swing length
print('\nMLB fastballs: by swing length less unit mean (ft): n share | miss share | mean d touched | all | missed ; then ours by meets-equivalent not possible')
x=M[(M.kind==0)&M.sl.notna()].copy(); x['s']=x.sl-x.groupby('unit').sl.transform('mean')
for a,b in ((-9,-1.5),(-1.5,-1),(-1,-.5),(-.5,0),(0,.5),(.5,1),(1,1.5),(1.5,9)):
    z=x[(x.s>=a)&(x.s<b)]; print('   sl %+.1f to %+.1f  share %4.1f | miss %4.1f | touched %+.2f | all %+.2f | missed %+.2f'%(a,b,100*len(z)/len(x),100*(z.res==0).mean(),z.d[z.res>0].mean(),z.d.mean(),z.d[z.res==0].mean()))
