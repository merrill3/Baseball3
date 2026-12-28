# 7b2r5f parts 1, 2, 4.   python3 -W ignore dist.py > out/dist.txt
from two import *
M=frame(); A=M[M.year<2026].reset_index(drop=True); B=M[M.year==2026].reset_index(drop=True); DS=dict(a=A,b=B,m=M); BD=[('under 220',0,220),('220 to 260',220,260),('260 to 300',260,300),('300 up',300,999)]
for d in DS.values():
    for n,l,h in BD: d[n]=((d.D3>=l)&(d.D3<h))*1.
FORMS={'flat':dict(),'share of his arm':dict(free=('home','S','a','share')),'seconds a foot (each 100)':dict(X=('len',)),'by band':dict(X=('under 220','220 to 260','300 up')),'share and by band under 220':dict(free=('home','S','a','share'),X=('under 220',)),'late or slow: length and arm':dict(X=('len','arm5')),
 'length, asks by length too':dict(X=('len',),Y=('len',)),'run-in':dict(X=('inft',)),'length + run-in':dict(X=('len','inft')),'speed':dict(X=('fast',)),'length + speed':dict(X=('len','fast')),'length + launch + speed + arm + outs':dict(X=('len','hi','fast','arm5'),Y=('none',)),'... + run-in':dict(X=('len','hi','fast','arm5','inft'),Y=('none',)),'... + run-in + speed on the asking':dict(X=('len','hi','fast','arm5','inft'),Y=('none','fast'))}
def job(a): w,n,L,s=a; d=DS[w]; d=d if s is None else redraw(d,0,s); k=dict(FORMS[n]); k['hold']=dict(S=L) if L else {}; f=k.pop('free',('home','S','a')); f=tuple(x for x in f if not(L and x=='S')); return read(d,f,**k)
def alone(a): w,n,L,s=a; l,h=[(l,h) for q,l,h in BD if q==n][0]; d=DS[w]; d=d if s is None else redraw(d,0,s); return read(d[(d.D3>=l)&(d.D3<h)].reset_index(drop=True),('home','a') if L else ('home','S','a'),hold=dict(S=L) if L else {})
def prb(s,y):
    f=lambda p:1e9 if not .02<p[1]<3 else -(np.log(np.clip(PHI((s-p[0])/p[1]),1e-4,1))*y+np.log(np.clip(1-PHI((s-p[0])/p[1]),1e-4,1))*(1-y)).sum()
    return clock.nm(f,[.1,.35])[0]
def inside(d,key):   # one width, each cell its own half point
    g=pd.Series(key).astype('category').cat.codes.values; n=g.max()+1; s,y=d.s.values,d.went.values*1.; V=np.arange(-1.5,1.51,.05); best=(1e9,0)
    for w in np.arange(.2,.6,.01):
        q=np.clip(PHI((s[:,None]-V[None,:])/w),1e-4,1-1e-4); L=np.log(q)*y[:,None]+np.log(1-q)*(1-y[:,None]); T=np.zeros((n,len(V))); np.add.at(T,g,L); T-=.5*(V-.12)**2/.25**2; l=-T.max(1).sum()   # a cell's half point is held to within .25 s of the league's, or few plays would each have their own
        if l<best[0]: best=(l,w)
    return best[1]
if __name__=='__main__':
    print('PART 1. by the catch\'s distance from home (it is the throw\'s length too)')
    U=ours(); U['D3']=np.hypot(U.x,U.y_)
    for n,l,h in BD:
        for w,d in (('MLB',M),('2026',B),('ours',U)):
            x=d[(d.D3>=l)&(d.D3<h)]; p=prb(x.s.values,x.went.values*1.); print('  %-10s %-5s %4d flies, tries %5.1f, outs of tries %4.1f [%d] | seconds over the price 10 50 90: %s | half go at %+.2f, width %.2f'%(n,w,len(x),100*x.went.mean(),100*x.o.sum()/max(1,x.went.sum()),x.o.sum(),' '.join('%.2f'%v for v in np.percentile(x.s,(10,50,90))),*p))
    N=10; J=[(w,n,L,s) for w in 'ab' for n in FORMS for L in (None,) for s in [None]+list(range(N))]+[(w,n,.35,None) for w in 'ab' for n in FORMS]; J2=[(w,n,L,s) for w in 'abm' for n,_,_ in BD for L in (None,.35) for s in [None]+list(range(N))]
    with Pool(4) as p: R2=dict(zip(J2,p.map(alone,J2,4))); R=dict(zip(J,p.map(job,J,2)))
    print('\n`home` read in each band alone (error)')
    for n,_,_ in BD:
        print('  %-10s '%n+' || '.join('%s: '%q+' | '.join('luck %s: home %.2f (%.2f) asks %+.2f (%.2f) luck %.2f'%('.35' if L else 'free',R2[(w,n,L,None)][0]['home'],np.std([R2[(w,n,L,s)][0]['home'] for s in range(N)]),R2[(w,n,L,None)][0]['a'],np.std([R2[(w,n,L,s)][0]['a'] for s in range(N)]),R2[(w,n,L,None)][0]['S']) for L in (None,.35)) for w,q in (('a','24-25'),('b','2026'),('m','all'))))
    print('\nTHE FORMS, every band together, 24-25: sizes in seconds on the clock (plus: the throw takes longer); points over flat; on 2026 with 24-25\'s numbers; 2026\'s own'); l0=R[('a','flat',None,None)][1]; b0=score(B,R[('a','flat',None,None)][0])
    for n,k in FORMS.items():
        x,y=k.get('X',()),k.get('Y',()); nm=[q for q in ('home','share','S','a') if q!='share' or 'share' in k.get('free',())]+list(x)+['ask '+q for q in y]; v,l=R[('a',n,None,None)]; e={q:np.std([R[('a',n,None,s)][0][q] for s in range(N)]) for q in nm}; u,m=R[('b',n,None,None)]; h,hl=R[('a',n,.35,None)]
        print('  %-36s %s | %+.1f; on 2026 %+.1f\n  %-36s   2026: %s, %+.1f | luck held at .35 (24-25): %s, %+.1f'%(n,' '.join('%s %.2f (%.2f)'%(q,v[q],e[q]) if q!='fast' else '%s %.3f (%.3f)'%(q,v[q],e[q]) for q in nm),l-l0,score(B,v,x,y)-b0,'',' '.join('%s %.2f'%(q,u[q]) if q!='fast' else '%s %.3f'%(q,u[q]) for q in nm),m-R[('b','flat',None,None)][1],' '.join('%s %.2f'%(q,h[q]) if q!='fast' else '%s %.3f'%(q,h[q]) for q in nm if q!='S'),hl-R[('a','flat',.35,None)][1]))
    print('\nPART 2. Fast (28.3 ft/s up) and slow (under 27) runners in a band of seconds over the price: feet from home 10 50 90; outs of tries')
    for a,b in ((-.3,0),(0,.3),(.3,.6),(.6,1.)):
        print('  %4.1f to %3.1f: '%(a,b)+' | '.join('%s %3d flies, %s ft, tries %.0f, outs %.0f of %d'%(n,len(x),pct(x.D3,'%.0f').split()[0]+' '+pct(x.D3,'%.0f').split()[2]+' '+pct(x.D3,'%.0f').split()[4],100*x.went.mean(),x.o.sum(),x.went.sum()) for n,x in (('fast',M[(M.v>=28.3)&(M.s>=a)&(M.s<b)]),('slow',M[(M.v<27)&(M.s>=a)&(M.s<b)]))))
    print('\nPART 4. The width of the choice, each cell with its own half point; in brackets the same with the cells\' names shuffled (what the cutting does alone)'); rg=np.random.default_rng(4)
    q=lambda d:np.digitize(d.D3,(220,240,260,280,300)); la=lambda d:np.digitize(d.la,(20,35,50))
    for w,d in (('24-25',A),('2026',B),('all',M)):
        C=dict(pooled=np.zeros(len(d)),distance=q(d),launch=la(d),field=d.pos.values,outs=d.outs.values,**{'distance and launch':q(d)*10+la(d),'distance, launch, field, outs':q(d)*1000+la(d)*100+d.pos.values*10+d.outs.values}); print('  %-6s '%w+' | '.join('%s %.2f (%.2f)'%(n,inside(d,k),np.mean([inside(d,rg.permutation(k)) for _ in range(3)])) for n,k in C.items()))
