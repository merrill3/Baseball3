# 7b2f50 (722): sim48.py's own draws (seed 717, 100,000, both ways) with the four read-only rows out: the pair of k for D and F.   python3 -W ignore sim50.py ARM
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])))); from lib50 import *; ARM=sys.argv[1]
M,T=T50('MLB'),T50(ARM); J=judged(M); pick=lambda t:dict(g=t['g'][J],n=[x for x,j in zip(t['n'],J) if j],**{k:t[k][J] for k in 'lv er sm yv ys N'.split()},cov=t['cov'][np.ix_(J,J)]); M,T=pick(M),pick(T); g=M['g']; print('rows judged:',' '.join('%s %d'%(G,(g==G).sum()) for G in 'ABCDEF')); n=len(g); R=np.random.default_rng(717); D=100000; GS='ABCDEF'; C=M['cov']+T['cov']; s=np.sqrt(np.diag(C)); C=C/np.outer(s,s)
root=lambda c:(lambda w,v:v*np.sqrt(np.clip(w,0,None)))(*np.linalg.eigh(c)); zz=lambda k,L:R.standard_normal((k,n))@L.T
z1=zz(D,root(C)); z3=R.standard_normal((D,n)); hi=(np.abs(C)>.3).sum()-n; print('pairs of rows correlated past .3: %d of %d; largest off the diagonal %.2f'%(hi//2,n*(n-1)//2,np.abs(C-np.eye(n)).max()))
def side(t,J,k):   # J years or seasons drawn apart; level, error as the readers make it
    sc=np.sqrt(np.diag(t['cov'])); r=t['cov']/np.outer(sc,sc); L=root(r); v=t['yv'].var(1,ddof=1); tau=np.sqrt(np.maximum(0,v-(t['ys']**2).mean(1))); X=np.stack([zz(k,L)*t['sm']*np.sqrt(J)+R.standard_normal((k,n))*tau for _ in range(J)]); return X.mean(0),np.maximum(t['sm'],X.std(0,ddof=1)/np.sqrt(J))
z2=[]
for _ in range(10): a,ea=side(M,3,D//10); b,eb=side(T,4,D//10); z2.append((b-a)/np.hypot(ea,eb))
z2=np.concatenate(z2); W_={'1 errors known':z1,'2 as the rule is used':z2,'3 independent':z3}
def cnt(z,q,cap): a=np.abs(z[:,q]); return (a>2).sum(1),(a>cap).any(1)
al=np.ones(n,bool); print('share of right models passing: no more than k past two and none past three, k = 0 1 2 ..')
for w,z in W_.items():
    print(' way',w,'| rows past two of 100: %.1f, past three %.2f'%(100*(np.abs(z)>2).mean(),100*(np.abs(z)>3).mean()))
    for G in GS+'*': q=al if G=='*' else g==G; c,x=cnt(z,q,3); print('   %s (%2d)'%(G if G!='*' else 'all',q.sum()),' '.join('%.1f'%(100*((c<=k)&~x).mean()) for k in range(0,10 if G=='*' else 7)),'| none past three alone %.1f, past 3.5 %.1f, past 4 %.1f'%tuple(100*(~cnt(z,q,t)[1]).mean() for t in (3,3.5,4)))
def whole(K,cap):
    r=[]
    for z in (z1,z2):
        ok=np.ones(len(z),bool)
        for G in GS: c,x=cnt(z,g==G,cap); ok&=(c<=K[G])&~x
        r.append(100*ok.mean())
    return r
R_=[]
for d in range(4):
    for f in range(3): K=dict(A=3,B=2,C=3,D=d,E=2,F=f); w=whole(K,4); R_.append((d,f,*w)); print('k D %d F %d: way 1 %.1f, way 2 %.1f%s'%(d,f,*w,' *' if min(w)>=90 else ''))
ok=[r for r in R_ if min(r[2:])>=90]; best=min(ok,key=lambda r:(r[0]+r[1],-min(r[2:]))) if ok else None; print('the pair:',best)
