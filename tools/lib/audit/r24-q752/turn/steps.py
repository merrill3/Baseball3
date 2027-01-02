import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from common import *
ST=np.arange(-8,9)
def cube(q,lo=-8,hi=8,grp='who'):
    f,_=pd.factorize(q[grp]); nb=f.max()+1; k=np.clip(q.k.values,lo-1,hi+1); i=(k>=lo)&(k<=hi); C=np.zeros((nb,hi-lo+1,3)); np.add.at(C,(f[i],k[i]-lo,q.res.values[i]),1.0); return C
def stats(S): # S[...,17,3] sums -> shares, slope per mph over -6..+6 (count-weighted), diffs
    sh=100*S/np.maximum(S.sum(-1,keepdims=True),1e-9); n=S.sum(-1); x=ST.astype(float); w=n*((ST>=-6)&(ST<=6)); xm=(w*x).sum(-1,keepdims=True)/w.sum(-1,keepdims=True)
    sl=np.stack([(w*(x-xm)*sh[...,j]).sum(-1)/(w*(x-xm)**2).sum(-1) for j in range(3)],-1)
    d1=sh[...,14,:]-sh[...,2,:]; d2=sh[...,14,:]-sh[...,8,:]; d3=sh[...,8,:]-sh[...,2,:]
    return sh,sl,d1,d2,d3
def curve(q,isM,B=300,seed=3):
    C=cube(q) if isM else None
    if isM:
        S=C.sum(0); base=stats(S); rng=np.random.default_rng(seed); nb=len(C); Wt=rng.multinomial(nb,np.ones(nb)/nb,size=B).astype(float); Sb=np.tensordot(Wt,C,1); bs=stats(Sb); se=[b.std(0) for b in bs]
    else:
        ys=sorted(q.y.unique()); Sy=np.stack([cube(q[q.y==y]).sum(0) for y in ys]); base=stats(Sy.sum(0)); by=stats(Sy); se=[b.std(0,ddof=1)/np.sqrt(len(ys)) for b in by]
    return base,se
def show(nm,q,isM,full=True):
    (sh,sl,d1,d2,d3),(es,el,e1,e2,e3)=curve(q,isM)
    if full:
        print(nm,'n',len(q),' steps -8..+8'); 
        for j,r in enumerate(('miss','foul','fair')): print('   %-5s'%r,fmt(sh[:,j]),' se',fmt(es[[0,2,8,14,16],j],'%.1f'))
    print('   %-34s slope/mph(-6..6): miss %+.2f(%.2f) foul %+.2f(%.2f) fair %+.2f(%.2f) | -6->+6: %+.1f(%.1f) %+.1f(%.1f) %+.1f(%.1f) | 0->+6: %+.1f %+.1f %+.1f | -6->0: %+.1f %+.1f %+.1f'%(nm if not full else '',sl[0],el[0],sl[1],el[1],sl[2],el[2],d1[0],e1[0],d1[1],e1[1],d1[2],e1[2],*d2,*d3))
    return sh,es
if __name__=='__main__':
    m=mlb(); o=ours(); M=prep(m); U=prep(o); print('kept MLB',len(M),'of tracked',int(m.bs.notna().sum()),'ours',len(U),'of',len(o)); print('within-unit SD of d: MLB %.2f ours %.2f'%(M.d.std(),U.d.std()))
    show('MLB',M,True); show('ours',U,False)
    for k,kn in enumerate(('fastballs','breaking','off-speed')): show('MLB '+kn,M[M.kind==k],True); show('ours '+kn,U[U.kind==k],False)
