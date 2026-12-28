# 7b2r4 (561), part 2, together: one set of clocks for caught flies (third to home, second to third) and hits with two out, where he goes on contact (second to home, first to third). home, third: seconds more the throw and the tag cost there than ours; one turn for all; G: what a hit adds (a ball picked up off the ground, less the runner's start and his turn at a base), one number or one a kind.   python3 -W ignore joint61.py
from fit61 import *
KS=('f3h','f2t','s2h','s13')
def load(ys,P,air=None):
    q=pd.read_pickle('/root/w9/q.pkl'); D=[]
    for k in KS:
        x=q[(q.kind==k)&q.y.isin(ys)&((q.la<=50) if k[0]=='f' else (q.two==1)&(q.full==0))].sort_values('id')
        if air is not None and k[0]!='f': x=x[(x.la>=10)==air]
        x=x.assign(m=spare(x,P)); r=np.clip((x.ang.values-30)/90,0,1)
        for o in ((0,1) if k[0]=='f' else (2,)): g=(x.outs==o).values; D.append((k,o,Data(x[g]),x.m.values[g],r[g]))
    return D
def fit(D,mode,z=None,errs=None):
    # p: H T turn G_home G_third | luck fly, luck hit, errs third, errs home, never | asks x6
    fr=dict(one=('G',),two=(),noturn=('G','t'))[mode]
    def full(p):
        p=p.copy()
        if 'G' in fr: p[4]=p[3]
        if 't' in fr: p[2]=0
        return p
    def cost(p,parts=False):
        p=full(p); S=np.exp(p[5:7]); E=np.exp(p[7:9]); N=1/(1+np.exp(-p[9]))
        if not((S>.03).all() and (S<1.5).all() and (E>.05).all() and (E<1.5).all() and N<.2): return 1e9
        s=[]
        for i,(k,o,d,m0,r) in enumerate(D):
            hm=TO[k]==4; h=k[0]!='f'; d.k=np.clip(((np.clip(m0+(p[0] if hm else p[1])+p[2]*r+((p[3] if hm else p[4]) if h else 0),-5.9,5.9)+6)/.01).astype(int),0,1200); c=curves(0,S[int(h)],E[int(hm)],p[10+i],0,N); s.append((-d.ll(c),d.rate(c)) if parts else -d.ll(c))
        return s if parts else sum(s)
    z=np.array([.4,.1,.35,0,0,-.8,-.6,-1.2,-1.6,-4,.1,0,.3,.5,-.2,.3]) if z is None else z.copy()
    for _ in range(5): z,l=nm(cost,z,900,.1,.02)
    e=[]
    for i in range(5): h=.06; a,b=z.copy(),z.copy(); a[i]+=h; b[i]-=h; c=(cost(a)+cost(b)-2*l)/h/h; e.append(1/np.sqrt(max(c,1e-2)))
    return full(z),l,e,cost(z,True)
def say(z,l,e,c,n): return '%-34s home %+.2f (%.2f) third %+.2f (%.2f) turn %.2f (%.2f) | hits: home %+.2f (%.2f) third %+.2f (%.2f) | luck fly %.2f hit %.2f | errs third %.2f home %.2f never %.1f | asks fly home %+.2f %+.2f, fly third %+.2f %+.2f, two out home %+.2f, third %+.2f | ll %.1f\n     fitted tries, outs: '%(n,z[0],e[0],z[1],e[1],z[2],e[2],z[3],e[3],z[4],e[4],*np.exp(z[5:9]),100/(1+np.exp(-z[9])),*z[10:],-l)+' '.join('%.0f %.1f;'%r for _,r in c)
def one(a):
    n,ys,ov,mode,air=a; P=dict(P0,one=True,ramp=(30.,120.,0.),tau=.74,**ov); return say(*fit(load(ys,P,air),mode),n)
if __name__=='__main__':
    A,B=(2024,2025),(2026,); J=[]
    for y,ys in (('24-25',A),('2026',B)):
        J+=[(y+' G one, our pace',ys,{},'one',None),(y+' G one, full arm on hits',ys,dict(eff=1.),'one',None),(y+' G each, our pace',ys,{},'two',None),(y+' no turn, G one',ys,{},'noturn',None),(y+' G each, ground',ys,{},'two',False),(y+' G each, in the air',ys,{},'two',True)]
    with Pool(4) as p:
        for r in p.imap(one,J,1): print(r,flush=True)
