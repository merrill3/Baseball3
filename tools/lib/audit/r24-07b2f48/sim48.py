# 7b2f48 (717): part 2, plan.md's simulation (seed 717). How often a right model passes; the k's; MLB's own years; the null pair.   python3 -I -W ignore sim48.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib48 import *
M,T,N=T48('MLB'),T48('t14'),T48('t14n'); g=M['g']; n=len(g); R=np.random.default_rng(717); D=100000; GS='ABCDEF'; C=M['cov']+T['cov']; s=np.sqrt(np.diag(C)); C=C/np.outer(s,s)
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
for cap in (3,3.5,4):
    K={G:next(k for k in range(20) if min(100*(cnt(z,g==G,cap)[0]<=k).mean() for z in (z1,z2))>=97) for G in GS}; K0=dict(K)
    while min(whole(K,cap))<90 and sum(K.values())<40:
        best=max(GS,key=lambda G:min(whole(dict(K,**{G:K[G]+1}),cap)))
        if min(whole(dict(K,**{best:K[best]+1}),cap))-min(whole(K,cap))<.05: break
        K[best]+=1
    print('none past %.1f: start %s whole %s | end %s whole by way 1 and 2: %s'%(cap,K0,' '.join('%.1f'%v for v in whole(K0,cap)),K,' '.join('%.1f'%v for v in whole(K,cap))))
print('ADDED after the first run (not in plan.md): of ALL rows at most m past three, none past four, and the k a group')
for m_ in (1,2):
    for K in ({'A':3,'B':1,'C':3,'D':3,'E':2,'F':2},{'A':4,'B':2,'C':3,'D':3,'E':2,'F':3},{'A':5,'B':2,'C':4,'D':4,'E':3,'F':4}):
        r=[]
        for z in (z1,z2):
            a=np.abs(z); ok=((a>3).sum(1)<=m_)&~(a>4).any(1)
            for G in GS: ok&=(a[:,g==G]>2).sum(1)<=K[G]
            r.append(100*ok.mean())
        print('  m %d, k %s: way 1 %.1f, way 2 %.1f'%(m_,' '.join('%s%d'%x for x in K.items()),*r))
def show(t,z):
    print(t,' '.join('%s %d/%d'%(G,(np.abs(z[g==G])>2).sum(),(np.abs(z[g==G])>3).sum()) for G in GS),'| all %d/%d, mean squared %s'%((np.abs(z)>2).sum(),(np.abs(z)>3).sum(),' '.join('%.1f'%(z[g==G]**2).mean() for G in GS)),'| past three:','; '.join('%s %s %+.1f'%(g[i],M['n'][i],z[i]) for i in np.where(np.abs(z)>3)[0]))
print('MLB\'s years against the other two (past two / past three)')
for j,y in enumerate(Y):
    o=[k for k in range(3) if k!=j]; a,e=M['yv'],M['ys']; mo=a[:,o].mean(1); es=np.sqrt((e[:,o]**2).sum(1))/2; sp=a[:,o].std(1,ddof=1)/np.sqrt(2); d=a[:,j]-mo
    show('  %d'%y,d/np.hypot(np.maximum(es,sp),e[:,j])); show('    sampling only',d/np.hypot(es,e[:,j]))
off=lambda a,b:(a['lv']-b['lv'])/np.hypot(a['er'],b['er']); print('null pair'); show('  t14 against MLB',off(T,M)); show('  t14n against MLB',off(N,M)); show('  t14n against t14',off(N,T))
