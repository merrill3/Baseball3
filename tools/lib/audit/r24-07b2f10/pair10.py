# 7b2f10 (654), part 3, second reader (written after scat10.py's READ gave .2 to 1 ft deep at short and second, which can't be: its planted middles were spread evenly over the squares; the real ones pile up at one depth, and a pile in the middle of a square hides spread). Two times up drawn from one group, both on their squares: the spot's middle, how far groups' middles differ, what is left, and its shape (a bell, or a part of it wider) are fitted together to (1) the squares the men stand on and (2) how many squares the two are apart.   python3 -I -W ignore pair10.py PLANT | READ | YEARS
import sys; sys.path.insert(0,'.'); from scat10 import *; from scipy.optimize import differential_evolution
N=16000; TB=((4.5,7),(4.5,7))
def pairs(h,rng,k=60000):   # one pair a draw: groups by their count of free pairs (n - 1)
    h=h.sort_values('g'); g=h.g.values; s=np.r_[0,np.flatnonzero(np.diff(g))+1]; n=np.diff(np.r_[s,len(g)]); w=n-1.; i=rng.choice(len(s),k,p=w/w.sum()); a=(rng.random(k)*n[i]).astype(int); b=(a+1+(rng.random(k)*(n[i]-1)).astype(int))%n[i]; X=h[['x','yy']].values; return X[s[i]+a],X[s[i]+b]
def stat(A,B,o):   # the squares stood on (11 x 11 about o) and the squares between the two (turned so that a pair has no order)
    f=lambda v,c:np.clip(np.round((v-c)/D2)+5,0,10).astype(int); H=np.bincount(f(A[:,0],o[0])*11+f(A[:,1],o[1]),minlength=121)+np.bincount(f(B[:,0],o[0])*11+f(B[:,1],o[1]),minlength=121); d=np.round((A-B)/D2).astype(int); s=np.where((d[:,0]<0)|((d[:,0]==0)&(d[:,1]<0)),-1,1); d=np.clip(d*s[:,None],-4,4); P=np.bincount((d[:,0]+4)*9+d[:,1]+4,minlength=81); return np.sqrt(H/H.sum()),np.sqrt(P/P.sum())
def sim(q,z,o):   # q: the middle's shift x y; middles' sd across deep; left across deep (true sd); part wide, times
    m=np.array(o)+q[:2]; r=np.hypot(*m); ua,ud=np.array([m[1],-m[0]])/r,m/r; c=m+np.outer(z[0]*q[2],ua)+np.outer(z[1]*q[3],ud); u=1/np.sqrt(1-q[6]+q[6]*q[7]**2); O=[]
    for j in (0,1): w=np.where(z[4+j]<q[6],q[7],1.)*u; O.append(np.floor((c+np.outer(z[6+2*j]*w*q[4],ua)+np.outer(z[7+2*j]*w*q[5],ud))/D2)*D2+5)
    return O
def draws(rng,n=N): return [rng.normal(0,1,n),rng.normal(0,1,n),None,None,rng.random(n),rng.random(n)]+[rng.normal(0,1,n) for _ in range(4)]
def fit(A,B,seed=1,it=60):
    o=np.round(np.r_[np.median(np.r_[A[:,0],B[:,0]]),np.median(np.r_[A[:,1],B[:,1]])]/D2-.5)*D2+5; T=stat(A,B,o); z=draws(np.random.default_rng(seed)); L=lambda q:(lambda S:((S[0]-T[0])**2).sum()+2*((S[1]-T[1])**2).sum())(stat(*sim(q,z,o),o))
    R=differential_evolution(L,[(-9,9),(-9,9),(0,14),(0,14),(0,15),(0,20),(0,.4),(1.5,5)],seed=seed,maxiter=it,popsize=8,tol=1e-6,polish=False); q=R.x; z=draws(np.random.default_rng(99),40000); u=1/np.sqrt(1-q[6]+q[6]*q[7]**2); w=np.where(z[4]<q[6],q[7],1.)*u; return dict(a=q[4],d=q[5],ta=q[2],td=q[3],f=q[6],t=q[7],loss=1000*R.fun,mid=o+q[:2],dist=np.percentile(np.hypot(z[6]*w*q[4],z[7]*w*q[5]),[10,50,90]),q=q,o=o)
def job(t):
    s,p,R,y,seed=t; h=pd.read_pickle('/root/w/hp10r.pkl'); h=h[(h.st==s)&(h.pos==p)&(h.R==R)]; h=h[h.y==y] if y else h; return t,fit(*pairs(h,np.random.default_rng(seed)),seed),len(h)
def pjob(t):   # planted: middles piled at one place (mx,my) with sd ta td; left sa sd; shape
    q,o,seed=t; z=draws(np.random.default_rng(seed+50),60000); A,B=sim(np.array(q,float),z,o); r=fit(A,B,seed); v=lambda i:np.sqrt(max(((A[:,i]-B[:,i])**2).mean()/2-CV,0)); return q,o,r,(v(0),v(1))
if __name__=='__main__':
    W=sys.argv[1]
    if W=='PLANT':
        J=[]
        for o in ((-35,145),(-75,85)):
            for q in ((0,0,5,2,0,0,0,2),(0,0,5,2,3,3,0,2),(0,4,5,2,3,3,0,2),(0,0,5,2,6,6,0,2),(0,1,5,2,3,2,.2,3.5),(2,3,6,4,5,4,.1,4)): J.append((q,o,1))
        print('planted left, across; deep (middles piled, sd 5 to 6 across, 2 to 4 deep) -> read across; deep | the old way\'s, x; y | distances 10 50 90 read (true)')
        with Pool(4) as P:
            for q,o,r,v in P.imap(pjob,J): z=draws(np.random.default_rng(9),40000); u=1/np.sqrt(1-q[6]+q[6]*q[7]**2); w=np.where(z[4]<q[6],q[7],1.)*u; t=np.percentile(np.hypot(z[6]*w*q[4],z[7]*w*q[5]),[10,50,90]); print('  at %4d %3d, middle off the square\'s by %g %g: %g; %g%s -> %.1f; %.1f | %.1f; %.1f | %s (%s)'%(*o,q[0],q[1],q[4],q[5],' (%d of 100 at %g times)'%(100*q[6],q[7]) if q[6] else '',r['a'],r['d'],*v,' '.join('%.1f'%x for x in r['dist']),' '.join('%.1f'%x for x in t)),flush=True)
    else:
        H=load(); H=H[(H.ven>0)&(H.n>=2)]; H['g']=pd.factorize(H.g)[0]; H.to_pickle('/root/w/hp10r.pkl'); YS=(2024,2025,2026) if W=='YEARS' else (0,); J=[(s,p,R,y,k) for s in ('0','1','27') for p in (5,6,4,3) for R in (True,False) for y in YS for k in ((1,2) if W=='READ' else (1,))]; out={}
        print('left about the club\'s usual spot for that hitter, sd across; deep, feet (two fits) | groups\' middles differ by | shape | a man\'s distance 10 50 90 | misfit')
        with Pool(4) as P:
            for t,r,n in P.imap(job,J):
                out[t]=r
                if W=='READ' and t[4]==2: a=out[t[:4]+(1,)]; print('  %-10s %-6s v %-5s n %5d: %4.1f; %4.1f (%.1f; %.1f) | %4.1f; %4.1f | %2.0f of 100 at %.1f times | %s | %.1f'%(ST[t[0]],PO[t[1]],'right' if t[2] else 'left',n,a['a'],a['d'],r['a'],r['d'],a['ta'],a['td'],100*a['f'],a['t'],' '.join('%.1f'%x for x in a['dist']),a['loss']),flush=True)
                if W=='YEARS' and t[3]==2026: print('  %-10s %-6s v %-5s: %s'%(ST[t[0]],PO[t[1]],'right' if t[2] else 'left',' | '.join('%.1f; %.1f, dist %s'%(out[t[:3]+(y,1)]['a'],out[t[:3]+(y,1)]['d'],' '.join('%.1f'%x for x in out[t[:3]+(y,1)]['dist'])) for y in (2024,2025,2026))),flush=True)
        pd.to_pickle(out,'/root/w/pair10-%s.pkl'%W)
