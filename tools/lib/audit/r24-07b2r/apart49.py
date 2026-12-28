# superseded (unstable, and run before the accents were mended): only its helpers nm, F, Z and PZ are used, by tagfit.py, hitfit.py and sec49.py
# 7b2r (549): the clock and the choice, told apart by two things MLB's plays show at each of our margins: how often he tried, and how many who tried were out. Model: his true seconds to spare M = a + b x ours + N(0, sig) (sig: what our copy of the ball can't know); he goes if M + N(0, tau) > ask; if he goes he is out by the game's own close-play curve (sd .07 s). Three outcomes a play (held, safe, out), fitted whole by likelihood.
#   clock: the mean of M less the mean of ours on the same plays (+: MLB's runner has more to spare than ours says). ask: seconds he wants, with his chance to be safe there. No full counts. Fielders who don't throw count as a runner with time.   python3 -W ignore apart49.py [NAME]
from start49 import *
Z=np.linspace(-3.5,3.5,57); PZ=np.exp(-Z*Z/2); PZ/=PZ.sum(); Phi=lambda x:.5*(1+np.vectorize(__import__('math').erf)(np.clip(x,-8,8)/2**.5))
XX=np.linspace(-8,8,4001); PH=Phi(XX); F=lambda x:np.interp(x,XX,PH)
def cells(x,m,step=.1):   # by our margin: weight of held, safe, out
    k=np.round(x[m].clip(-2.5,3.5)/step)*step; return pd.DataFrame(dict(m=k,w=x.w,h=x.w*(x.tried==0),s=x.w*((x.tried==1)&(x.out==0)),o=x.w*(x.out==1))).groupby('m',as_index=False).sum()
def probs(p,m): a,b,ls,lt,c=p; M=a+b*m[:,None]+np.exp(ls)*Z[None]; g=F((M-c)/np.exp(lt)); q=1/(1+np.exp(np.clip(M/.07,-50,50))); return ((1-g)*PZ).sum(1),(g*(1-q)*PZ).sum(1),(g*q*PZ).sum(1)
def nll(p,C):
    if not(-4<p[2]<1.5 and -3.5<p[3]<1.5 and 0<p[1]<1.6): return 1e9
    h,s,o=probs(p,C.m.values); return -(C.h*np.log(h+1e-9)+C.s*np.log(s+1e-9)+C.o*np.log(o+1e-9)).sum()
def nm(f,x0,n=900):   # Nelder and Mead
    k=len(x0); S=[np.array(x0,float)]+[np.array(x0,float)+np.eye(k)[i]*(.3 if abs(x0[i])<1 else .4) for i in range(k)]; V=[f(x) for x in S]
    for _ in range(n):
        o=np.argsort(V); S=[S[i] for i in o]; V=[V[i] for i in o]
        if V[-1]-V[0]<1e-4: break
        c=np.mean(S[:-1],0); r=c+(c-S[-1]); fr=f(r)
        if fr<V[0]: e=c+2*(c-S[-1]); fe=f(e); S[-1],V[-1]=(e,fe) if fe<fr else (r,fr)
        elif fr<V[-2]: S[-1],V[-1]=r,fr
        else:
            q=c+.5*(S[-1]-c); fq=f(q)
            if fq<V[-1]: S[-1],V[-1]=q,fq
            else: S=[S[0]]+[S[0]+.5*(s-S[0]) for s in S[1:]]; V=[V[0]]+[f(s) for s in S[1:]]
    return S[0],V[0]
def fit(C): return min((nm(lambda p:nll(p,C),x0) for x0 in ([0,.6,-.7,-1.2,.3],[.8,.4,-.2,-.7,.8],[-.3,.9,-1.5,-2,.1])),key=lambda t:t[1])
def say(n,x,m='u_true'):
    C=cells(x,m); p,l=fit(C); mu=wav(x[m],x.w); mm=p[0]+p[1]*mu; sg,ta=np.exp(p[2]),np.exp(p[3]); safe=1/(1+np.exp(-p[4]/.07)); print('  %-26s plays %5d tried %3.0f out %4.1f | clock %+.2f (ours %5.2f, his %5.2f) | asks %.2f s | sig %.2f tau %.2f b %.2f | %.1f'%(n,x.w.sum(),100*wav(x.tried,x.w),100*wav(x[x.tried==1].out,x[x.tried==1].w),mm-mu,mu,mm,p[4],sg,ta,p[1],l)); return p
if __name__=='__main__':
    for k in ('s13','s2h','d1h'):
        q=d[d.kind==k]; print('\n== '+KN[k])
        for n,m in [('two out',q.outs==2),('  2024, 2025',(q.outs==2)&q.y.isin([2024,2025])),('  2026',(q.outs==2)&(q.y==2026)),('none or one',q.outs<2),('  none',q.outs==0),('  one',q.outs==1),('  under two, grounder',(q.outs<2)&(q.la<0)),('  under two, 10 to 30',(q.outs<2)&q.la.between(10,30)),('  two out, grounder',(q.outs==2)&(q.la<0)),('  slow, two out',(q.outs==2)&(q.v<26.5)),('  fast, two out',(q.outs==2)&(q.v>28.5))]: say(n,q[m])
