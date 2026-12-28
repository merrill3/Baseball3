# 7b2f6e (582): how much farther ours stops balls at EQUAL seconds of our ball's clock, on Savant's own distance: (1) feet at which he stops half, by seconds; (2) the same shift by launch: balls that fly past him against balls that bounce; (3) the shift with speed only, with speed and depth, with seconds: the mix; MLB's fielders drawn again for the errors.   python3 -W ignore sec.py ARM-3 [YEARS=2026]
from ruler import *; NB=int(next((a[5:] for a in sys.argv if a[:5]=='BOOT='),40))
def prep(d):
    d=d[(d.ev>=85)&d.pos.isin([4,5,6])].copy(); d['st']=1.-d.thru; d['lev']=d.deep*np.sqrt(np.clip(1-(d.cells/d.deep)**2,.3,1)); d['s_']=tt(np.c_[d.ev,d.la,d.lev]); return d
def mlbj(j=1): q=mlbplays(); q=q[q.w>0]; q=put(q,[q.sx+7,q.sy-6.5,q.ix+7,q.iy-6.5],q.ft,q.way,j); return prep(q)
def ourj(g,j=1): d=our(g,j); return prep(d[d.way!='Back'])
SD=((5,1,'3B hole'),(5,-1,'3B line'),(6,-1,'SS hole'),(6,1,'SS middle'),(4,-1,'2B middle'),(4,1,'2B first'))
B=lambda f,t:np.c_[np.ones(len(f)),f,f*f/100,t,t*t,f*t]
nl=lambda z,y,w:np.sum(w*(np.logaddexp(0,z)-y*z))
def curve(f,t,y,w): X=B(f,t); return minimize(lambda q:nl(X@q,y,w),np.zeros(X.shape[1]),jac=lambda q:X.T@(w*(1/(1+np.exp(-X@q))-y)),method='BFGS').x
def shift(q,f,t,y,w): return minimize_scalar(lambda k:nl(B(f+k,t)@q,y,w),bounds=(-14,14),method='bounded',options=dict(xatol=.02)).x
def half(f,y,w): q=minimize(lambda q:nl(q[0]-f*q[1],y,w),[3.,.25],method='Nelder-Mead').x; return q[0]/q[1]
def boot(x,fn,n=NB):
    un,k=np.unique(x.id.values,return_inverse=True); ix=np.argsort(k,kind='stable'); st=np.r_[0,np.cumsum(np.bincount(k))]; R=np.random.default_rng(9); return np.nanstd([fn(x.iloc[np.concatenate([ix[st[i]:st[i+1]] for i in R.integers(0,len(un),len(un))])]) for _ in range(n)])
def cut(d,p,s,e,l=(-91,10)): f=s*d.own; return d[(d.pos==p)&(f>=5)&(f<30)&(d.ev>=e[0])&(d.ev<e[1])&(d.la>=l[0])&(d.la<l[1])]
F=lambda d,s,c='s_':((s*d.own).values,d[c].values,d.st.values,d.w.values.astype(float))
def eq(m,o,s,c='s_',wt=None):
    O=F(o,s,c) if wt is None else (*F(o,s,c)[:3],wt); q=curve(*O); return shift(q,*F(m,s,c)),(lambda: boot(m,lambda x:shift(q,*F(x,s,c)),NB))
if __name__=='__main__':
    m=mlbj(); O={n:ourj(g) for n,g in G_.items()}; al=lambda d:d[(d.ev<98)]; print(YR,'plays joined, 85 up, third short second: %d of %d of Savant\'s'%(len(m),(lambda a:(a.y.isin(YR)&(a.way!='Back')&(a.ev>=85)&a.pos.isin([4,5,6])).sum())(pd.read_pickle('/root/w/oaa.pkl'))))
    print('1. feet aside at which he stops half, by the seconds till the ball is level with him (our ball\'s clock): MLB (error) | ours by direction, nearest')
    T=((.7,.9),(.9,1.),(1.,1.1),(1.1,1.2),(1.2,1.35),(1.35,1.6))
    for p,s,n in SD:
        r=[]
        for a,b in T:
            k=lambda d:(lambda x:x[(x.s_>=a)&(x.s_<b)])(cut(d,p,s,(85,130))); x=k(m)
            if len(x)<150: r.append('       .       '); continue
            h=lambda d:half((s*d.own).values,d.st.values,d.w.values.astype(float)); r.append('%4.1f (%.1f) %4.1f %4.1f'%(h(x),boot(x,h,20),*[h(k(o)) for o in O.values()]))
        print('   %-9s %s'%(n,' | '.join(r)))
    print('   seconds   ',' | '.join('   %.2f to %.2f   '%t for t in T))
    print('2. feet ours reaches farther than MLB\'s, one shift (error by fielders); by direction, nearest')
    for p,s,n in SD:
        for e in ((85,98),(98,130)):
            r=[]
            for nm,o in O.items():
                x,y=cut(m,p,s,e),cut(o,p,s,e); y=y.assign(one=0.,ev_=(y.ev-95)/10); x=x.assign(one=0.,ev_=(x.ev-95)/10)
                bn=lambda d:pd.cut(d.deep,[0,95,105,112,119,126,133,140,147,154,161,300],labels=False).astype(int)*2+d.R.astype(int); W=pd.Series(x.w.values).groupby(bn(x).values).sum()/x.w.sum(); V=bn(y).value_counts(normalize=True); wt=bn(y).map(W/V).fillna(0).clip(0,6).values
                a=eq(x,y,s,'ev_')[0]; b=eq(x,y,s,'ev_',wt)[0]; c,ce=eq(x,y,s); r.append('speed only %+.1f, ours given MLB\'s depths %+.1f, at equal seconds %+.1f (%.1f)'%(a,b,c,ce()))
            print('   %-9s %d-%d n %d: %s'%(n,*e,len(x),' | '.join(r)))
    print('3. the shift at equal seconds by launch (balls through by direction; nearest); seconds ours loses on the ground (over air alone), middle')
    L=((-35,-15),(-15,-8),(-8,-3),(-3,1),(1,4),(4,7),(7,10))
    lost=lambda d:d.s_-(np.exp(.001524*d.lev)-1)/(.001524*d.ev*1.46667*np.cos(np.radians(d.la)))
    for p,s,n in SD+((0,0,'all six'),):
        r=[]
        for l in L:
            if p: x=cut(m,p,s,(85,130),l); g=[cut(o,p,s,(85,130),l) for o in O.values()]
            else: x=pd.concat([cut(m,P,S,(85,130),l).assign(own=lambda d:S*d.own) for P,S,_ in SD]); g=[pd.concat([cut(o,P,S,(85,130),l).assign(own=lambda d:S*d.own) for P,S,_ in SD]) for o in O.values()]
            S1=s or 1; 
            if len(x)<200: r.append('.'); continue
            a,ae=eq(x,g[0],S1); b,_=eq(x,g[1],S1); r.append('%+.1f (%.1f) %+.1f [%.2f s, n %d]'%(a,ae(),b,lost(x).median(),len(x)))
        print('   %-9s %s'%(n,' | '.join(r)))
    print('   launch    ',' | '.join('%d to %d'%l for l in L))
