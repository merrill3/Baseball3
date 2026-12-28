# 7b2r4 (561), part 2: what the clock's error goes with, kind by kind: seconds added to our margin for each thing, all in one fit with the choice free by outs (+: he has more than our clock says there: the throw is later, or he is sooner). errors from the curve of the fit.   python3 -W ignore lin61.py [YEARS]
import sys; from fit61 import *
YS=[int(y) for y in (sys.argv[1] if len(sys.argv)>1 else '2024,2025').split(',')]
def design(x,k):
    c={'level':np.ones(len(x)),'turn (120 up)':np.clip((x.ang-30)/90,0,1)*1.,'50 ft of throw':(x.D-(280 if TO[k]==4 else 220))/50,'5 mph of arm':(x.arm-88)/5,'1 ft/s of runner':x.v-27.5}
    if k[0]=='f': c['ran 50 ft']=(x.ranft-40)/50; c['left field']=(x.pos==7)*1.; c['right field']=(x.pos==9)*1.
    else: c['left field']=(x.pos==7)*1.; c['right field']=(x.pos==9)*1.; c['in the air']=(x.la>=10)*1.; c['wall']=(x.wall>0)*1.
    return c
def shifted(x,k,strip=True):   # the margin with no turn in it at all (the fit gives the turn itself)
    return spare(x,dict(P0,ramp=(30.,120.,0.),one=True) if k!='f' else P0)
def run1(a):
    k,ys,drop=a; x=pd.read_pickle('/root/w9/q.pkl'); x=x[(x.kind==k)&(x.full==0)&x.y.isin(ys)]
    if k[0]!='f' and k not in('b2','b3'): x=x[x.two==1]   # on contact: no wait in it
    x=x.assign(m=spare(x,dict(P0,ramp=(30.,120.,0.),one=True))).sort_values('id'); c={n:v for n,v in design(x,k).items() if n not in drop}; X=np.column_stack([np.asarray(v,float) for v in c.values()]); os_=sorted(x.outs.unique()) if k not in('b2','b3') else [9]; Ds=[]
    for o in os_:
        g=(x.outs==o).values if o!=9 else np.ones(len(x),bool); Ds.append((Data(x[g]),X[g]))
    nb=X.shape[1]
    def cost(p):
        b=p[:nb]; S,T,L=np.exp(p[nb]),np.exp(p[nb+1]),1/(1+np.exp(-p[nb+2])); 
        if not(.02<S<2 and .03<T<2 and L<.3 and abs(b).max()<3): return 1e9
        s=0
        for (D,Y),A in zip(Ds,p[nb+3:]):
            D.k=np.clip(((np.clip(D.m+Y@b,-5.9,5.9)+6)/.01).astype(int),0,1200); s-=D.ll(curves(0,S,T,A,0,L))
        return s
    z=np.r_[[.2]+[0.]*(nb-1),-.8,-1.2,-4,[.2]*len(Ds)]; 
    for _ in range(3): z,l=nm(cost,z,900,.12,.01)
    n=len(z); H=np.zeros((n,n)); h=np.r_[[.06]*nb,.1,.2,.8,[.06]*len(Ds)]; E=np.eye(n)*h; f0=l
    fp=[cost(z+E[i]) for i in range(n)]; fm=[cost(z-E[i]) for i in range(n)]
    for i in range(n):
        H[i,i]=(fp[i]+fm[i]-2*f0)/h[i]**2
        for j in range(i): H[i,j]=H[j,i]=(cost(z+E[i]+E[j])-fp[i]-fp[j]+f0)/h[i]/h[j]
    try: e=np.sqrt(np.clip(np.diag(np.linalg.inv(H+1e-3*np.eye(n))),0,None))
    except Exception: e=np.full(n,np.nan)
    return '%-26s %s %5d | '%(NAME[k],'-'.join(str(y)[2:] for y in ys),x.id.nunique())+' | '.join('%s %+.2f (%.2f)'%(c_,b,s) for c_,b,s in zip(c,z,e))+' | sig %.2f errs %.2f never %.1f asks %s | ll %.1f'%(np.exp(z[nb]),np.exp(z[nb+1]),100/(1+np.exp(-z[nb+2])),' '.join('%+.2f'%v for v in z[nb+3:]),-l)
if __name__=='__main__':
    J=[(k,ys,()) for k in ('f3h','f2t','s2h','s13','d1h','b2') for ys in ((2024,2025),(2026,))]
    with Pool(4) as p:
        for r in p.imap(run1,J,1): print(r,flush=True)
