# 7b2f13 (667): ../r24-07b2f12/fit12.py for the arms named.   python3 -I -W ignore fit13.py ARM ..
import sys; ARMS13=sys.argv[1:]
# 7b2f12 (666), part 1, second reader (written after start12.py's rows were seen: taking a square's width off reads a true 3.5 ft as 0 when the spot is mid-square): the normal spread, across and deep, that best gives the counts in the 15 ft squares, by position, side and state. Checked on ours, whose spread is known.   python3 -I -W ignore fit12.py
import sys; src=open('../r24-07b2f12/start12.py').read().split("A={a:ourmen")[0]; exec(src); from scipy.optimize import minimize; from scipy.special import ndtr
q=np.linspace(-7.5,7.5,13)[:-1]+.625; U,V=[a.ravel() for a in np.meshgrid(q,q)]; 
def fit(x,y):   # x y: square centres. Returns mean feet, degrees, sd across, sd deep
    x,y=np.asarray(x,float),np.asarray(y,float); r0,a0=np.hypot(x.mean(),y.mean()),np.arctan2(x.mean(),y.mean()); k=(abs(x-x.mean())<45)&(abs(y-y.mean())<45); x,y=x[k],y[k]; c,n=np.unique(np.c_[x,y],axis=0,return_counts=True); gx=np.arange(c[:,0].min()-15,c[:,0].max()+16,15); gy=np.arange(c[:,1].min()-15,c[:,1].max()+16,15); C=np.array([(a,b) for a in gx for b in gy]); I={tuple(z):i for i,z in enumerate(C)}; W=np.zeros(len(C)); W[[I[tuple(z)] for z in c]]=n
    PX=C[:,0,None]+U; PY=C[:,1,None]+V; R=np.hypot(PX,PY); T=np.arctan2(PX,PY)
    def f(b):
        s1,s2=np.exp(b[2]),np.exp(b[3]); m=r0+b[0]*5; g=a0+b[1]*.04; p=np.exp(-.5*((m*(T-g)/s1)**2+((R-m)/s2)**2)).mean(1)/(s1*s2); p=.985*p/p.sum()+.015/len(C); return -(W*np.log(p)).sum()/W.sum()
    z=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=500,xatol=.003,fatol=1e-7)) for x0 in ([0,0,1.2,1.2],[0,0,2,2])),key=lambda z:z.fun); return r0+z.x[0]*5,np.degrees(a0+z.x[1]*.04),np.exp(z.x[2]),np.exp(z.x[3])
def job(t):
    st,L,p=t; o_=[]; z=m[(m.pos==p)&(m.st==st)&(m.L==L)&m.low]; M=fit(z.x,z.y0); Y=[fit(z.x[z.y==y],z.y0[z.y==y]) for y in (2024,2025,2026)]
    for a in tuple(ARMS13):
        o=A[a]; o=o[(o.pos==p)&(o.st==st)&(o.L==L)]; h=o[o.had]; F=fit(GX(h.x),GY(h.y0)); e=lambda z:(lambda r,g:((r.mean()*np.radians(g-g.mean())).std(),r.std()))(np.hypot(z.x,z.y0),dg(z.x,z.y0)); o_.append((F[2],F[3],*e(h),*e(o)))
    return t,len(z),M,Y,o_
A={a:ourmen(a) for a in tuple(ARMS13)}
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as P: R=P.map(job,[(st,L,p) for st in (0,1) for L in (0,1) for p in (5,6,4,3)],chunksize=1)
    print('sd across, deep, ft. MLB fitted through the squares (by year) | ours, the man who had it: fitted through the squares; true; [every man, true]'); tot={(a,s):[] for a in tuple(ARMS13) for s in (0,1)}
    for (st,L,p),n,M,Y,o in R:
        print('  %-12s v %s %-6s %6d MLB %4.1f %4.1f (%s) at %.1f ft %.1f deg'%(ST[st],'RL'[L],NM[p],n,M[2],M[3],'; '.join('%.1f %.1f'%(y[2],y[3]) for y in Y),M[0],M[1]),' | '.join('%s %.1f %.1f; %.1f %.1f; [%.1f %.1f]'%(a,*v) for a,v in zip(tuple(ARMS13),o)))
        for a,v in zip(tuple(ARMS13),o): tot[a,st].append((p,abs(v[2]-M[2]),abs(v[3]-M[3])))
    for (a,s),v in tot.items(): v=np.array(v); print('  mean miss (ours true less MLB fitted), %s, %s: across %.1f deep %.1f, all %.1f; by third short second first: %s'%(a,ST[s],v[:,1].mean(),v[:,2].mean(),v[:,1:].mean(),' ; '.join('%.1f %.1f'%tuple(v[v[:,0]==p][:,1:].mean(0)) for p in (5,6,4,3))))
