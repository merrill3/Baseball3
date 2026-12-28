# 7b2r4c (570g): a delay of the defense the runner sees and our clock doesn't. 561's fit has an even one: "luck" (true seconds = clock + d + N(0,S); he goes by the true seconds + his error, and the race is run on the true seconds). Here: S held at sizes, S apart at each base, and a skewed one (a share q of catches costs D more, seen by him), flies only.   python3 -W ignore seen70.py PART (prof skew cells made)
import sys; PT=(sys.argv[1:] or ['prof'])[0]; sys.argv=[sys.argv[0]]
import ex70; from ex70 import *
# v: 0-14 as ex70 | 15 log S on flies to third (nan: as home's) | 16 q | 17 D
def cost2(D,v,parts=False):
    S,E=np.exp(v[4:6]),np.exp(v[6:8]); nv=1/(1+np.exp(-v[8])); S3=np.exp(v[15]) if v[15]==v[15] else S[0]
    if not((S>.01).all() and (S<1.5).all() and .01<S3<1.5 and (E>.05).all() and (E<1.5).all() and nv<.2 and 0<=v[16]<=.6 and 0<=v[17]<3) or abs(v[:4]).max()>2.5: return 1e9
    s=[]
    for i,(k,o,d,m0,r) in enumerate(D):
        hm=TO[k]==4; h=k[0]!='f'; d.k=np.clip(((np.clip(m0+(v[0] if hm else v[1])+v[2]*r+v[3]*h,-5.9,5.9)+6)/.01).astype(int),0,1200); a=(S[1] if h else S[0] if hm else S3,E[int(hm)],v[9+i],0,nv)
        c=curves(0,*a)
        if v[16]>0 and not h: c=[(1-v[16])*x+v[16]*y for x,y in zip(c,curves(v[17],*a))]
        s.append(c if parts else -d.ll(c))
    return s if parts else sum(s)
Z2=np.r_[Z0,np.nan,0.,0.]
def fit2(D,free=(),hold={},z0=None):
    best=None
    for w in range(2):
        z=(Z2 if z0 is None else z0).copy(); 
        if w: z[[0,1]]-=.12; z[2]+=.08
        if 15 in free: z[15]=z[4]
        if 16 in free: z[16]=.15
        if 17 in free: z[17]=.7
        for i,v in hold.items(): z[i]=v
        fr=[i for i in range(18) if i not in hold and (i<15 or i in free)]
        def f(q):
            p=z.copy(); p[fr]=q; return cost2(D,p)
        q=z[fr]
        for st in (.12,.08,.05): q,l=nm(f,q,500,st,.03)
        p=z.copy(); p[fr]=q
        if best is None or l<best[1]: best=(p,l)
    return best[0],-best[1]
def job(a):
    n,ys,free,hold,sim=a; D=load(ys)
    if sim: made(D,*sim)
    z,l=fit2(D,free,hold); t=-cost2(load(B),z) if ys==A and not sim else np.nan; return n,z,l,t
def made(D,T,sd,q,DD,seed):   # runners with a delay of their own seen by them: sd even, on top of the luck, or a share q costing DD
    g=np.random.default_rng(seed); S=np.exp(T[4:6]); E=np.exp(T[6:8])
    for i,(k,o,d,m0,r) in enumerate(D):
        hm=TO[k]==4; h=k[0]!='f'; m=m0+(T[0] if hm else T[1])+T[2]*r+T[3]*h; u=g.random(len(d.w))**(1/np.maximum(d.w,1e-9)); od=np.lexsort((u,d.inv)); key=d.inv[od]; pick=od[np.r_[key[1:]!=key[:-1],True]]
        M=m[pick]+S[int(h)]*g.standard_normal(d.n)+(0 if h else sd*g.standard_normal(d.n)+DD*(g.random(d.n)<q)); go=M+E[int(hm)]*g.standard_normal(d.n)>T[9+i]; ou=g.random(d.n)>1/(1+np.exp(-np.clip(M/.07,-60,60))); d.t=go*1.; d.o=(go&ou)*1.
sy=lambda z,l,b=0:'home %+.2f third %+.2f gap %+.2f | turn %.2f hits %+.2f | luck flies %.2f%s hits %.2f | skew: %.0f of 100 cost %.2f | errs %.2f %.2f | asks home %+.2f %+.2f third %+.2f %+.2f | %+.1f'%(z[0],z[1],z[0]-z[1],z[2],z[3],np.exp(z[4]),'' if z[15]!=z[15] else ' (third %.2f)'%np.exp(z[15]),np.exp(z[5]),100*z[16],z[17],*np.exp(z[6:8]),*z[9:13],l-b)
def one2(x,k,S,q,DD,race):   # a cell alone, as ex70.one, with the seen delay given
    d=Data(x); e=.32 if TO[k]==3 else .17; V=np.arange(-1.2,1.61,.05); L=[]; m0=x.m.values; t0=100*d.t.mean(); mix=lambda c,e_: [(1-q)*a+q*b for a,b in zip(curves(0,S,e_,c,0,.01),curves(DD,S,e_,c,0,.01))] if q else curves(0,S,e_,c,0,.01)
    CC=None if race else [mix(c,e) for c in np.arange(-1.2,1.6,.1)]
    for v in V:
        d.k=np.clip(((np.clip(m0+v,-5.9,5.9)+6)/.01).astype(int),0,1200)
        if race:
            a,b=-3.,3.
            for _ in range(12): c=(a+b)/2; a,b=(c,b) if d.rate(mix(c,e))[0]>t0 else (a,c)
            h,s,o=(np.bincount(d.inv,d.w*z[d.k],d.n) for z in mix(a,e)); g=d.t==1; p=np.clip(o/(s+o),1e-6,1-1e-6); L.append(np.log(np.where(d.o==1,p,1-p))[g].sum())
        else: L.append(max(d.ll(c) for c in CC))
    L=np.array(L); i=int(L.argmax()); w=slice(max(0,i-3),i+4); b=curve(V[w],L[w]) if 0<i<len(V)-1 else (V[i],9.); return b[0],b[1],d.n,int(d.t.sum()),int(d.o.sum()),L.max()
def cj(a): n,k,ys,cut,S,q,DD,race=a; return one2(cells(k,ys,CUT[cut]),k,S,q,DD,race)
CUT={'none out':lambda x:x.outs==0,'one out':lambda x:x.outs==1,'left':lambda x:x.pos==7,'center':lambda x:x.pos==8,'right':lambda x:x.pos==9,'all':lambda x:x.w>0,'nobody on third':lambda x:(x.occ.astype(int)&4)==0,'a man on third':lambda x:(x.occ.astype(int)&4)>0,'nobody on second':lambda x:(x.occ.astype(int)&2)==0,'a man on second':lambda x:(x.occ.astype(int)&2)>0}
def pool(f,J):
    with Pool(4) as p: return p.map(f,J,1)
if __name__=='__main__':
    if PT=='prof':
        V=(.05,.25,.4,.5,.6,.75,.95); J=[('%s free'%y,ys,(),{},None) for y,ys in Y]+[('%s luck on flies held at %.2f'%(y,v),ys,(),{4:np.log(v)},None) for y,ys in Y for v in V]+[('%s luck apart at each base'%y,ys,(15,),{},None) for y,ys in Y]
        R=pool(job,J); b={r[0].split()[0]:r[2] for r in R[:2]}; [print('%-36s'%r[0],sy(r[1],r[2],b[r[0].split()[0]]),'' if r[3]!=r[3] else '| on 2026 %+.1f'%(r[3]-R[0][3])) for r in R]
    if PT=='skew':
        J=[('%s free'%y,ys,(),{},None) for y,ys in Y]+[('%s skew free'%y,ys,(16,17),{},None) for y,ys in Y]+[('%s skew %.0f at %.1f'%(y,100*q,D_),ys,(),{16:q,17:D_},None) for y,ys in Y for q,D_ in ((.1,.5),(.1,1.),(.2,.5),(.2,1.),(.3,.7),(.1,1.8))]
        R=pool(job,J); b={r[0].split()[0]:r[2] for r in R[:2]}; [print('%-26s'%r[0],sy(r[1],r[2],b[r[0].split()[0]]),'' if r[3]!=r[3] else '| on 2026 %+.1f'%(r[3]-R[0][3])) for r in R]
    if PT=='cells':
        SH=((.05,0,0),(.25,0,0),(.5,0,0),(.75,0,0),(.45,.2,.5),(.4,.1,1.)); 
        for race in (False,True):
            print('\n'+('the race alone (outs among tries)' if race else 'goes and outs together')+': seconds, by the delay he sees: even .05 | .25 | .50 (570) | .75 | .45 and 20 of 100 cost .5 | .40 and 10 cost 1.0')
            for cuts in (('none out','one out'),('left','center','right'),('all','nobody on third','a man on third','nobody on second','a man on second')):
                J=[(0,k,ys,c,S,q,D_,race) for k in ('f3h','f2t') for c in cuts for y,ys in Y for S,q,D_ in SH if not(k=='f2t' and 'second' in c) and not(k=='f3h' and 'third' in c)]; R=pool(cj,J)
                for i in range(0,len(R),6): a=J[i]; r=R[i:i+6]; print('  %-24s %-17s %-6s %5d plays %4d tries %3d outs | '%(NAME[a[1]],a[3],'24-25' if a[2]==A else '2026',*r[0][2:5])+' | '.join('%+.2f (%.2f)'%t[:2] for t in r)+('' if race else ' | points against .50: '+' '.join('%+.1f'%(t[5]-r[2][5]) for t in r)))
    if PT=='made':
        T=truth(.10,.20); J=[('%s, draw %d, %s'%(n,s,f),A,(),h,(T0,sd,q,DD,s)) for n,T0,sd,q,DD in (('no other luck, seen .25 even',np.r_[T[:4],np.log(.02),T[5:]],.25,0,0),('luck .50 + seen .25 even',T,.25,0,0),('luck .50 + 20 of 100 cost .6',T,0,.2,.6),('luck .50 + 10 of 100 cost 1.2',T,0,.1,1.2)) for s in range(3) for f,h in (('561\'s fit',{}),('a fit with no luck',{4:np.log(.02)}))]
        R=pool(job,J)
        for r in R: print('TRUE home +.20 third +.10,',r[0],'>',sy(r[1],r[2]))
