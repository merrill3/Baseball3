# 7b2z part 1: how much MLB's runners differ on each play, beyond chance and the ball; does it last; the shape.   python3 -I -W ignore sizes.py > out/sizes.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from lean import *; from concurrent.futures import ProcessPoolExecutor as Pool
xg,wg=np.polynomial.hermite_e.hermegauss(31); wg=wg/wg.sum(); lo=lambda p:np.log(p/(1-p))
def ml(q):
    """largest likelihood: one sd of a normal lean, one a runner-season, on the log-odds, the expectation as offset with its own slope"""
    y,off,ids=q; n=ids.max()+1; g=lambda s,a,b:(lambda e:np.log(np.exp((L:=np.stack([np.bincount(ids,np.where(y>0,-np.logaddexp(0,-(e+s*x)),-np.logaddexp(0,e+s*x)),n) for x in xg],1))-L.max(1,keepdims=True))@wg).sum()+L.max(1).sum())(a+b*off)
    best=(-1e18,)
    a=0.;b=1.;s=.5; st=[.3,.3,.15]
    cur=g(s,a,b)
    while max(st)>.004:
        for j in range(3):
            for sg in (1,-1):
                z=[s,a,b]; z[j]+=sg*st[j]; z[0]=max(z[0],0); v=g(*z)
                if v>cur: cur=v; s,a,b=z; break
            else: st[j]/=2
    v=g(s,a,b); h=.1; hi=g(s+h,a,b); lw=g(max(s-h,0),a,b); c=-(hi+lw-2*v)/h**2; return s,(1/c**.5 if c>0 else np.nan),2*(v-g(0,a,b))
if __name__=='__main__':
    d=pd.read_pickle('/root/w/ex.pkl'); P=Pool(4); T={}
    for p in ('p','pv'):
        z=d[d[p].notna()]; t=R(z,p); B=boot(t.who.max()+1); C,c,Cb,_=link(*t.parts(),B); V,Ve=np.diag(C),np.einsum('bii->bi',Cb).std(0); O,_,Ob,_=link(*t.parts(other=True),B); Ov,Oe=np.diag(O),np.einsum('bii->bi',Ob).std(0); yr=[np.diag(link(*t.parts(mask=t.y==y))[0]) for y in Y3]; T[p]=t
        M=list(P.map(ml,[(q.go.values,lo(q[p].values),pd.factorize(q.who.astype(str)+'/'+q.y.astype(str))[0]) for q in (z[z.kind==k] for k in K)])); sd=lambda v:np.sign(v)*abs(v)**.5
        print('\n'+('THE BALL AND THE STATE TAKEN OUT' if p=='p' else 'HIS SPEED TAKEN OUT TOO')+': one sd between runner-seasons, log-odds'); print('  %-16s %-14s %-20s %-16s %-22s %-10s %s'%('play','by pairs','years alone','season to season','largest likelihood','misfit won','of 100, a chance; on open plays (p .2 to .8)'))
        for i,k in enumerate(K):
            q=z[z.kind==k]; e=q.go-q[p]; f=lambda m:(lambda g:sd(((g.s**2-g.q).sum())/((g.n*(g.n-1)).sum())))(pd.DataFrame(dict(w=q.who.astype(str)+'/'+q.y.astype(str),e=e,s2=e**2))[m].groupby('w').agg(s=('e','sum'),q=('s2','sum'),n=('e','size'))) if m.sum()>50 else np.nan
            op=q[p].between(.2,.8); print('  %-16s %.2f (%.2f)     %-20s %5.2f (%.2f)     %.2f (%.2f)            %6.1f     %.1f; %.1f (%d of %d plays)'%(NM[k],sd(V[i]),Ve[i]/2/max(abs(V[i])**.5,.05),' '.join('%5.2f'%sd(v[i]) for v in yr),sd(Ov[i]),Oe[i]/2/max(abs(Ov[i])**.5,.05),*M[i],100*f(e==e),100*f(op),op.sum(),len(q)))
        print('  season to season over within a season (1 is wholly lasting): '+', '.join('%s %.2f'%(NM[k],Ov[i]/V[i]) for i,k in enumerate(K)))
    print('\nTHE SHAPE: tries less expected, of 100 chances, a runner-season; seen, and by chance alone (each play at the average runner\'s share, 400 leagues)'); r=np.random.default_rng(9); t=T['p']
    for i,k in enumerate(K):
        least={'grounder':10,'1toH':6,'tag3':8,'tag2':8,'steal':50,'mark':50}.get(k,12); q=d[d.kind==k]; ix=pd.factorize(q.who.astype(str)+'/'+q.y.astype(str))[0]; n=np.bincount(ix); m=n>=least; f=lambda y:np.percentile(100*(np.bincount(ix,y-q.p.values)/n)[m],[10,50,90]); s=f(q.go.values); c=np.mean([f((r.random(len(q))<q.p.values)*1.) for _ in range(400)],0); raw=np.percentile(100*(np.bincount(ix,q.go.values)/n)[m],[10,50,90])
        I=t.I[:,i]; rel=np.mean((I*(V0:=max(np.diag(link(*t.parts())[0])[i],0))/(1+I*V0))[t.n[:,i]>=least]); print('  %-16s %d or more chances: %4d | tries of 100 as counted %5.1f %5.1f %5.1f | less expected %+6.1f %+5.1f %+5.1f; chance alone %+6.1f %+5.1f %+5.1f | such a season\'s figure is %.0f of 100 his own'%(NM[k],least,m.sum(),*raw,*s,*c,100*rel))
    for p in ('p','pv'):
        print('\nPUT OUT, of 100 tries: runners who try more than expected (upper third by the lean in this season\'s OTHER games) against those who try less'+('' if p=='p' else '; speed out of the lean'))
        for i,k in enumerate(K[:-1]):
            q=d[(d.kind==k)&d[p].notna()].copy(); q['e']=q.go-q[p]; q['f']=q[p]*(1-q[p]); w=q.who.astype(str)+'/'+q.y.astype(str); g=w+q.gid.astype(str); q['l']=(q.groupby(w).e.transform('sum')-q.groupby(g).e.transform('sum'))/(q.groupby(w).f.transform('sum')-q.groupby(g).f.transform('sum')+2); a,b=q.l.quantile([1/3,2/3]); o=[]
            for m in (q.l>=b,q.l<=a): x=q[m]; o+=[100*x.go.mean(),100*x.out.sum()/x.go.sum(),100*(x.out.sum())**.5/x.go.sum(),100*x.out.mean()]
            print('  %-16s more: tries %4.1f, put out %4.1f (%.1f) of 100 tries, %.2f of 100 chances | less: tries %4.1f, put out %4.1f (%.1f), %.2f'%(NM[k],*o))
