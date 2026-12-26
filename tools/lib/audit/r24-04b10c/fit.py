# 4b10c part 1's fit: our hitters' swing numbers on MLB's own pitches, by type, count, side and height; cells' misses squared. The count's and the type's numbers touch only their own cells, so one step each gives all their slopes.
from eyes import *; import time
from scipy.optimize import least_squares
TW=float(os.environ.get('TW',1.5)); TF=np.array([1.26,1.96,2.20,3.01,3.39,4.45,2.60,3.03]); lo=lambda p:np.log(p/(1-p))    # the types' falls, ft: js fallOf (MLB's own means are within .1, a splitter's .2)
class Fit:
    def __init__(s,d,J='/root/b3-audit/bats.json',n=300000,seed=5):
        s.on=np.load('/root/b3-audit/ourn.npy'); s.all=d; d=d.sample(min(len(d),n),random_state=seed).reset_index(drop=True); s.d=d; s.e=e=Eyes(d,J); s.y=d.sw.values; s.F=e.fall; s.Fm=TF[e.t]; s.k=e.k; s.t=e.t; s.z=e.z
        c=((e.t*12+e.b*3+e.k)*6+np.digitize(np.abs(e.x),[.45,.83,1.1,1.4,1.8]))*9+np.digitize(e.z,[.3,.9,1.5,2.0,2.8,3.3,3.7,4.2]); m=np.bincount(c); u=np.flatnonzero(m>=25); s.c,s.u,s.m=c,u,m[u]; s.Y=np.bincount(c,s.y)[u]/m[u]; s.sg=np.sqrt(np.maximum(s.Y*(1-s.Y),.03)/s.m+.02**2); ct=u//54; s.ct=ct%12; s.tt=ct//12
        w=(np.abs(e.x)<.83)&(e.z>=0)&(e.z<4.2); s.tm=np.flatnonzero(w); s.ti=(G[e.t[w]]*3+e.k[w])*11+np.digitize(e.z[w],HB)-1; s.tn=np.maximum(np.bincount(s.ti,minlength=99),1); s.TY=np.bincount(s.ti,s.y[w],99)/s.tn; s.tw=(s.on>1000)/np.sqrt(s.TY*(1-s.TY)/s.tn+.02**2)*TW
        S=e.S; W=S['type']; s.base=dict(line=np.ravel(S['line']),take=lo(np.ravel(S['take'])),lean=np.array([W[t]['lean'] for t in T]),tk=np.log([W[t]['take'] for t in T]),rnd=np.array([S['eyeRound']]),two=np.array([S['twoSd']]))
    def opt(s,o): return dict(line=o['line'].reshape(4,3),take=1/(1+np.exp(-o['take'].reshape(4,3))),lean=o['lean'],ttake=np.exp(o['tk']),round=o['rnd'][0],twoSd=o['two'][0])
    def split(s,q):
        i=s.k0; o={}
        for k,v in s.base.items(): o[k]=q[i:i+len(v)]; i+=len(v)
        return o
    def P(s,q): a=s.mk(q[:s.k0]); s.e.seen=lambda E:a; return s.e.p({},**s.opt(s.split(q)))
    def r(s,q): p=s.P(q); v=np.r_[(np.bincount(s.c,p)[s.u]/s.m-s.Y)/s.sg,(np.bincount(s.ti,p[s.tm],99)/s.tn-s.TY)*s.tw]; g=(q-s.q0)*.5; g[:s.k0]=0; return np.r_[v,g]
    def J(s,q):
        "the count's and the type's numbers: one step for all, split over the fine cells; the table's own rows sum over the pitches of each count or type"
        N=len(s.u)+99; p0=s.P(q); A=np.zeros((N,len(q))); h=1e-3
        def fine(d): return np.bincount(s.c,d)[s.u]/s.m/s.sg
        def tab(d): return np.bincount(s.ti,d[s.tm],99)/s.tn*s.tw
        def step(idx): a=q.copy(); a[idx]+=h; return (s.P(a)-p0)/h
        for i in range(s.k0): d=step(i); A[:,i]=np.r_[fine(d),tab(d)]
        i=s.k0; R=np.arange(len(s.u)); cnt=s.e.b*3+s.e.k
        for k,v in s.base.items():
            n=len(v); d=step(slice(i,i+n))
            if n==1: A[:,i]=np.r_[fine(d),tab(d)]
            else:
                g,G2=(cnt,s.ct) if n==12 else (s.e.t,s.tt); A[R,i+G2]=fine(d); X=np.bincount(s.ti*n+g[s.tm],d[s.tm],99*n).reshape(99,n); A[len(s.u):,i:i+n]=X/s.tn[:,None]*s.tw[:,None]
            i+=n
        g=np.eye(len(q))*.5; g[:s.k0]=0; return np.r_[A,g]
    def run(s,nm,seem0,mk,show=False,nfev=25):
        t0=time.time(); s.mk=mk; s.k0=len(seem0); s.q0=np.r_[seem0,np.concatenate(list(s.base.values()))]; r=least_squares(s.r,s.q0,jac=s.J,max_nfev=nfev,x_scale='jac',ftol=1e-5); s.q=r.x; p=s.P(r.x); a,b,c=table(s.t,s.k,s.e.x,s.z,s.y,p); w=s.on>1000
        print('%-34s cost %.3f gap %.2f worst %.1f (%d) %s %.0fs'%(nm,(r.fun[:len(s.u)]**2).mean(),np.average(abs(a-b),weights=s.on),abs(a-b)[w].max(),r.nfev,np.round(r.x[:s.k0],3),time.time()-t0),flush=True)
        i=np.argsort(-abs(a-b)*w)[:6]; print('      ',' '.join('%s%d@%.1f %.0f/%.0f'%(GN[j//33],j//11%3,HB[j%11],a[j],b[j]) for j in i))
        if show:
            for i in range(9): print('  ',GN[i//3],i%3,' '.join('%.0f/%.0f'%v for v in zip(a[i*11:i*11+11],b[i*11:i*11+11])))
            print('  ',{k:np.round(v,3).tolist() for k,v in s.opt(s.split(r.x)).items()})
        return p

def arm(f,E,out):
    "the fit as levers: CPU.swing's own numbers and seem"
    o=f.opt(f.split(f.q)); r=lambda x,n=4:np.round(np.asarray(x,float),n).tolist(); W=f.e.S['type']
    json.dump({'CPU.swing.seem':E,'CPU.swing.line':r(o['line']),'CPU.swing.take':r(o['take']),'CPU.swing.type':{t:{'lean':r(o['lean'][i]),'two':W[t]['two'],'take':r(o['ttake'][i],3)} for i,t in enumerate(T)},'CPU.swing.eyeRound':r(o['round'],3),'CPU.swing.twoSd':r(o['twoSd'],3)},open(out,'w'))
