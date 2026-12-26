# 4c part 1: the platoon edge, part by part, with the hitters held (each batter-year weighs the same against both hands). A walk through the counts in which one part after another is taken from the opposite hand, the rest from the same hand; every part at the same type, place and strikes.
# python3 -I split.py NAME=DIR,DIR[@2024,2025] ..   MLB's folder: ruled
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *
PARTS=['types, counts','place','swings','called','misses','fouls','exit speed','launch','direction','rest of contact']
def tables(q,w,vals):
    "one hand's tables"
    n=len(vals); c=q.b.values*3+q.s.values; s=q.s.values; t=q.t.values; pl=cell(q); k=(s*8+t)*49+pl; M=3*8*49; B=lambda i,x,m:np.bincount(i,x,m)
    r={}; r['types, counts']=B(c*8+t,w,96).reshape(12,8); r['place']=B((c*8+t)*49+pl,w,12*8*49).reshape(12,8,49)
    r['swings']=(B(k,w*q.sw,M),B(k,w*~q.bunt,M)); tk=~q.sw&~q.bunt; r['called']=(B(k,w*(tk&q.cs),M),B(k,w*tk,M)); r['hbp']=(B(k,w*(tk&q.hbp),M),B(k,w*tk,M)); r['misses']=(B(k,w*q.miss,M),B(k,w*q.sw,M)); hit=q.sw&~q.miss; r['fouls']=(B(k,w*(hit&q.foul),M),B(k,w*hit,M))
    x=q.X&q.vok; r['con']=[(B(k,w*x*v,M),B(k,w*x,M)) for v in vals]; r['hrv']=(B(k,w*x*q.hr,M),B(k,w*x,M)); return r
def rate(own,oth,k0=25.):
    "a cell's rate, leaning on the two hands' together where a cell is thin"
    p=(own[0]+oth[0])/np.maximum(own[1]+oth[1],1e-9); return (own[0]+k0*p*(own[1]>=0))/(own[1]+k0) if k0 else own[0]/np.maximum(own[1],1e-9)
def chain(P):
    V=np.zeros((4,3,5))  # woba, k, bb, hr, contact pa
    ty=P['types, counts']/P['types, counts'].sum(1,keepdims=True)
    pl=P['place']/np.maximum(P['place'].sum(2,keepdims=True),1e-9)
    for b in (3,2,1,0):
        for s in (2,1,0):
            c=b*3+s; m=(ty[c][:,None]*pl[c]); g=lambda a:P[a].reshape(3,8,49)[s]
            sw,cs,hb,mi,fo=g('swings'),g('called'),g('hbp'),g('misses'),g('fouls'); ball=m*(1-sw)*(1-cs-hb); st=m*((1-sw)*cs+sw*mi); f=m*sw*(1-mi)*fo; x=m*sw*(1-mi)*(1-fo); h=(m*(1-sw)*hb).sum()
            o=np.zeros(5); o+=h*np.array([.72,0,0,0,0]); o+=np.array([(x*g('con')).sum(),0,0,(x*g('hrv')).sum(),x.sum()]); B,S,F=ball.sum(),st.sum(),f.sum()
            o+=B*(np.array([.69,0,1,0,0]) if b==3 else V[b+1,s]); o+=S*(np.array([0,1.,0,0,0]) if s==2 else V[b,s+1]); stay=0
            if s==2: stay=F
            else: o+=F*V[b,s+1]
            V[b,s]=o/(1-stay)
    return V[0,0]
def prep(D):
    D=D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()].copy(); D['vok']=D.ev.notna()&D.la.notna()&D.pull.notna()
    x=D[D.X&D.vok]; a=(x.ev//4).clip(8,29).astype(int); l=(x.la//5).clip(-8,14).astype(int)+8; p=(x.pull.clip(-59,59)//15).astype(int)+4; g1=x.w.groupby(a).transform('mean'); g2=x.w.groupby([a,l]).transform('mean'); g3=x.w.groupby([a//2,l//2,p]).transform('mean'); g3=g3+(g2-g2.groupby([a//2,l//2,p]).transform('mean'))
    for n,g in (('v1',g1),('v2',g2),('v3',g3),('v4',x.w)): D[n]=0.; D.loc[x.index,n]=g
    return D
def run(q):
    w,h=hold(q); q=q[w>0]; w=w[w>0]; o=~q.same.values; vals=['v1','v2','v3','v4']; A=tables(q[o],w[o],[q[v].values[o] for v in vals]); Z=tables(q[~o],w[~o],[q[v].values[~o] for v in vals])
    def full(X,Y):
        P={k:X[k] for k in ('types, counts','place')}
        # a type or place this hand never sees leans on the other's
        for k in ('swings','called','hbp','misses','fouls'): P[k]=rate(X[k],Y[k])
        P['cons']=[rate(a,b) for a,b in zip(X['con'],Y['con'])]; P['hrv']=rate(X['hrv'],Y['hrv']); return P
    a,z=full(A,Z),full(Z,A); cur=dict(z); cur['con']=z['cons'][3]; out=[]; prev=chain(cur); base=prev
    for p in PARTS:
        if p in ('exit speed','launch','direction','rest of contact'):
            i=['exit speed','launch','direction','rest of contact'].index(p); d=a['cons'][i]-z['cons'][i]; e=(a['cons'][i-1]-z['cons'][i-1]) if i else 0; cur=dict(cur); cur['con']=cur['con']+d-e
            if p=='rest of contact': cur['hrv']=a['hrv']
        else:
            cur=dict(cur); cur[p]=a[p]
            if p=='called': cur['hbp']=a['hbp']
        v=chain(cur); out.append(v-prev); prev=v
    # the raw edge, no model
    pa=q.pa.values; f=lambda c,m:(q[c].values[m]*w[m]).sum()/w[m].sum(); raw=[f(c,pa&o)-f(c,pa&~o) for c in ('w','k','bb','hr')]; bip=pa&q.X.values; raw.append(f('w',bip&o)-f('w',bip&~o)); return np.array(out),prev-base,raw,base,len(h),h.sum()
def go(n,D):
    D=prep(D)
    for L in (True,False):
        o,tot,raw,base,m,h=run(D[D.L==L]); print('%s, %s hitters (%d, %.0f weighed PA) | same hand, walk through the counts: wOBA %.3f K %.1f BB %.1f HR %.2f'%(n,'left' if L else 'right',m,h,base[0],*(100*base[1:4])))
        print('   as counted: wOBA %+.1f K %+.2f BB %+.2f HR %+.2f contact %+.1f | walk: wOBA %+.1f K %+.2f BB %+.2f HR %+.2f'%(1e3*raw[0],100*raw[1],100*raw[2],100*raw[3],1e3*raw[4],1e3*tot[0],*(100*tot[1:4]))); print('   '+' | '.join('%s %+.1f (K %+.2f BB %+.2f)'%(p,1e3*v[0],100*v[1],100*v[2]) for p,v in zip(PARTS,o)))
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,x=a.split('='); x,_,y=x.partition('@'); go(n,load(x,[int(k) for k in y.split(',')] if y else None))
