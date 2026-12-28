# 7b2r4c (570): the exchange, home against third. 561's joint fit (joint2.py: caught flies third to home and second to third, two-out singles to home and third) with any number held.   python3 -W ignore ex70.py PART (depth profile made race outs high exchange); /root/w9/q-g4x.pkl
# seconds are what MLB's defense takes over 561's clock without a turn: XF .90 to .95 catch to release, + .05 + flight, + .12 tag. Runner: start .74 shape, .33 a base rounded. The turn (free) is T x the share of 30 to 120 degrees.
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r4'); os.environ.setdefault('OMP_NUM_THREADS','1'); PART=(sys.argv[1:] or ['depth'])[0]; sys.argv=[sys.argv[0]]
import clock; from fit61 import *; from joint61 import KS
QF=pd.read_pickle('/root/w9/q-g4x.pkl'); PJ=dict(P0,one=True,ramp=(30.,120.,0.),tau=.74,turn=.33,eff=1.); A,B=(2024,2025),(2026,); Y=(('24-25',A),('2026',B))
RE=[[.50,.27,.10,0],[.88,.52,.22,0],[1.12,.68,.32,0],[1.45,.90,.43,0],[1.37,.96,.36,0],[1.76,1.15,.49,0],[2.00,1.40,.57,0],[2.30,1.55,.74,0]]
BEF={3:[(RE[2][a]-RE[0][a+1])/(RE[4][a]-RE[0][a+1]) for a in (1,2)],4:[(RE[4][a]-RE[0][a+1])/(1+RE[0][a]-RE[0][a+1]) for a in (1,2)]}   # after the catch
zz=lambda p:float(np.interp(p,PH,XX))
# flight as plain air drag (Cd .34, lift .12 of a ball thrown over the top), leaves 6 ft up, is taken 3 ft up, lowest throw that gets there
def dragtable():
    DD=np.arange(60,431,10.); AR=np.arange(70,107,3.); T=np.full((len(AR),len(DD)),np.nan); K=.5*.0740*.0458/.3203*1.0   # rho lb/ft3 x area ft2 / mass lb (/2)
    for i,v in enumerate(AR):
        for th in np.arange(-2,40,.5):
            x,z,vx,vz,t=0.,6.,v*1.46667*np.cos(np.radians(th)),v*1.46667*np.sin(np.radians(th)),0.; px=0.; 
            while (z>3 or vz>0) and t<7: s=np.hypot(vx,vz); ax=-K*s*(.34*vx+.12*vz); az=-32.17-K*s*(.34*vz-.12*vx); vx+=ax*.01; vz+=az*.01; px=x; x+=vx*.01; z+=vz*.01; t+=.01
            for j,d in enumerate(DD):
                if np.isnan(T[i,j]) and x>=d: T[i,j]=t*d/x
    return AR,DD,T
def drag(D,arm,eff=1.):
    global _T
    if '_T' not in globals(): _T=dragtable()
    AR,DD,T=_T; T=np.where(np.isnan(T),0,T); a=np.clip((np.asarray(arm,float)*np.ones(len(D))-AR[0])/3,0,len(AR)-1.001); d=np.clip((np.asarray(D)-DD[0])/10,0,len(DD)-1.001); i,j=a.astype(int),d.astype(int); u,v=a-i,d-j; r=(1-u)*(1-v)*T[i,j]+u*(1-v)*T[i+1,j]+(1-u)*v*T[i,j+1]+u*v*T[i+1,j+1]; ok=(T[i,j]>0)&(T[i+1,j]>0)&(T[i,j+1]>0)&(T[i+1,j+1]>0); return np.where(ok,r,1.04*OLD(D,arm,1.))
OLD=clock.thrown
def load(ys,air=False,cut=None):
    clock.thrown=drag if air else OLD; D=[]
    for k in KS:
        x=QF[(QF.kind==k)&QF.y.isin(ys)&((QF.la<=50) if k[0]=='f' else (QF.two==1)&(QF.full==0))].sort_values('id')
        if cut is not None: x=x[cut(x)]
        x=x.assign(m=spare(x,PJ)); r=np.clip((x.ang.values-30)/90,0,1)
        for o in ((0,1) if k[0]=='f' else (2,)): g=(x.outs==o).values; D.append((k,o,Data(x[g]),x.m.values[g],r[g]))
    clock.thrown=OLD; return D
N=['home','third','turn','hits','luck fly','luck hit','err third','err home','never','ask f home 0','ask f home 1','ask f third 0','ask f third 1','ask hit home','ask hit third']
Z0=np.array([.44,.09,.34,.34,-.7,-.39,-1.14,-1.83,-4.5,.14,-.08,.28,.53,-.18,.47])
# asks held at the run table's price for the error, + care at third: pass price=True (then ask slots 9..14 are read as care: only third's, slot 11, is free)
def cost(D,p,price=False,parts=False):
    S=np.exp(p[4:6]); E=np.exp(p[6:8]); nv=1/(1+np.exp(-p[8]))
    if not((S>.03).all() and (S<1.5).all() and (E>.05).all() and (E<1.5).all() and nv<.2) or abs(p[:4]).max()>2.5: return 1e9
    s=[]
    for i,(k,o,d,m0,r) in enumerate(D):
        hm=TO[k]==4; h=k[0]!='f'; e=E[int(hm)]; ask=p[9+i]
        if price: be=(BEF[TO[k]][o] if not h else (.42 if hm else .9)); ask=np.hypot(e,.12)*zz(be)+(p[11] if not hm else 0)
        d.k=np.clip(((np.clip(m0+(p[0] if hm else p[1])+p[2]*r+p[3]*h,-5.9,5.9)+6)/.01).astype(int),0,1200); c=curves(0,S[int(h)],e,ask,0,nv); s.append((-d.ll(c),d.rate(c)) if parts else -d.ll(c))
    return s if parts else sum(s)
def fit(D,hold={},z=None,price=False,tie=None):
    z=(Z0 if z is None else z).copy(); fr=[i for i in range(15) if i not in hold and not(price and i in (9,10,12,13,14))]
    for i,v in hold.items(): z[i]=v
    def f(q):
        p=z.copy(); p[fr]=q; return cost(D,p,price)
    q=z[fr]
    for st in (.12,.08,.05): q,l=nm(f,q,500,st,.03)
    z[fr]=q; return z,-l
say=lambda z,l:'home %+.2f third %+.2f (home less third %+.2f) turn %.2f hits %+.2f | luck %.2f %.2f | errs third %.2f home %.2f | asks fly home %+.2f %+.2f, fly third %+.2f %+.2f, hits %+.2f %+.2f | ll %.1f'%(z[0],z[1],z[0]-z[1],z[2],z[3],*np.exp(z[4:8]),*z[9:15],l)
def simulate(D,T,seed):
    g=np.random.default_rng(seed); S=np.exp(T[4:6]); E=np.exp(T[6:8])
    for i,(k,o,d,m0,r) in enumerate(D):
        hm=TO[k]==4; h=k[0]!='f'; m=m0+(T[0] if hm else T[1])+T[2]*r+T[3]*h; u=g.random(len(d.w))**(1/np.maximum(d.w,1e-9)); od=np.lexsort((u,d.inv)); key=d.inv[od]; pick=od[np.r_[key[1:]!=key[:-1],True]]
        M=m[pick]+S[int(h)]*g.standard_normal(d.n); go=M+E[int(hm)]*g.standard_normal(d.n)>T[9+i]; ou=g.random(d.n)>1/(1+np.exp(-np.clip(M/.07,-60,60))); d.t=go*1.; d.o=(go&ou)*1.
def run1(a):
    n,ys,kw,sim,air=a; D=load(ys,air)
    if sim is not None: simulate(D,*sim)
    z,l=fit(D,**kw); return n,z,l
def go(J):
    with Pool(4) as p: return p.map(run1,J,1)
def curve(v,l): # the best value and its error from a profile
    v,l=np.array(v),np.array(l); c=np.polyfit(v,l,2); return -c[1]/2/c[0],1/np.sqrt(max(1e-9,-2*c[0]))
def truth(third,home=.45,e3=.33,e4=.17):
    a=lambda e,p:np.hypot(e,.12)*zz(p); return np.array([home,third,.35,.33,np.log(.5),np.log(.68),np.log(e3),np.log(e4),-6,a(e4,BEF[4][0]),a(e4,BEF[4][1]),a(e3,BEF[3][0]),a(e3,BEF[3][1]),a(e4,.42),a(e3,.9)])
def cells(k,ys,cut=lambda x:x.w>0,air=False):
    clock.thrown=drag if air else OLD; x=QF[(QF.kind==k)&QF.y.isin(ys)&(QF.la<=50)].sort_values('id'); x=x[cut(x)]; x=x.assign(m=spare(x,dict(PJ,ramp=(30.,120.,.35)))); clock.thrown=OLD; return x
def one(x,k,S=.5,race=False):   # one kind and cell: luck .5, the turn .35 and his error held; the clock and his asking free. race: outs among those who tried only, the asking set by how many went
    d=Data(x); e=.32 if TO[k]==3 else .17; V=np.arange(-1.,1.51,.05); L=[]; m0=x.m.values; t0=100*d.t.mean()
    for v in V:
        d.k=np.clip(((np.clip(m0+v,-5.9,5.9)+6)/.01).astype(int),0,1200)
        if race:
            a,b=-3.,3.
            for _ in range(13): c=(a+b)/2; a,b=(c,b) if d.rate(curves(0,S,e,c,0,.01))[0]>t0 else (a,c)
            h,s,o=(np.bincount(d.inv,d.w*z[d.k],d.n) for z in curves(0,S,e,a,0,.01)); g=d.t==1; q=np.clip(o/(s+o),1e-6,1-1e-6); L.append(np.log(np.where(d.o==1,q,1-q))[g].sum())
        else: L.append(max(d.ll(curves(0,S,e,c,0,.01)) for c in np.arange(-1.2,1.6,.1)))
    L=np.array(L); i=int(L.argmax()); w=slice(max(0,i-3),i+4); b=curve(V[w],L[w]) if 0<i<len(V)-1 else (V[i],9.); return b[0],b[1],d.n,d.t.mean()*100,d.o.sum(),(V[L>L.max()-.5].min(),V[L>L.max()-.5].max())
if __name__=='__main__':
    print('price of a try after the catch (one gone, two gone): third %.2f %.2f, home %.2f %.2f'%(*BEF[3],*BEF[4]))
    if PART=='depth':
        for n,P in (("561's percentiles: the game's own clock (turn 0 to .5 home, none to third)",P0),("without its catch to release (the hand sum's)",dict(P0,rel=-.93)),("561's build: + .42 home, turn on both, start .74",dict(P0,one=True,tau=.74,turn=.33,relh=.42))):
            for k in ('f3h','f2t'):
                x=QF[(QF.kind==k)&(QF.la<=50)]; m=spare(x,P); print('\n%s, %s: 10 25 50 75 90 all: %s'%(NAME[k],n,pc(m)))
                for a,b in ((220,250),(250,280),(280,310),(310,450)): g=x.far.between(a,b,inclusive='left').values; print('  %d to %d ft: %d, went %.0f, out %.1f | %s'%(a,b,g.sum(),100*x.tried[g].mean(),100*x.out[g].sum()/max(1,x.tried[g].sum()),pc(m[g],None,(10,50,90),'%+.2f')))
    if PART=='profile':
        J=[('%s free'%y,ys,{},None,False) for y,ys in Y]+[('%s, asks at the price, third + care'%y,ys,dict(price=True),None,False) for y,ys in Y]
        for n,z,l in go(J): print(n,say(z,l),flush=True)
        for y,ys in Y:
            for i,V in ((0,(.24,.34,.44,.54,.64)),(1,(-.41,-.21,.0,.09,.2,.4,.6))):
                R=go([(v,ys,dict(hold={i:v}),None,False) for v in V]); print('\n%s, %s held, all else free:'%(y,N[i]),' | '.join('%+.2f: ll %.1f, asks %s'%(n,l,' '.join('%+.2f'%a for a in (z[9:11] if i==0 else z[11:13]))) for n,z,l in R),'| best %+.2f (%.2f)'%curve([r[0] for r in R],[r[2] for r in R]),flush=True)
    if PART=='made':
        J=[('third %+.2f, home %+.2f, draw %d'%(t,h,s),A,{},(truth(t,h),s),False) for t,h in ((.5,.45),(.07,.45)) for s in range(4)]
        for n,z,l in go(J): print('TRUE',n,'>',say(z,l),flush=True)
    if PART in('race','outs','high'):
        hang=lambda x:2*x.ev*1.46667*np.sin(np.radians(x.la))/32.17*.86   # s, about: only to sort
        easy=lambda x:(hang(x)>=4.8)&(np.hypot(x.x-x.sx,x.yy-x.sy)/hang(x)<14)
        C=[('all',lambda x:x.w>0)]+([('none out',lambda x:x.outs==0),('one out',lambda x:x.outs==1)] if PART!='high' else [('high and easy',easy),('the rest',lambda x:~easy(x)),('high and easy, none out',lambda x:easy(x)&(x.outs==0)),('high and easy, one out',lambda x:easy(x)&(x.outs==1))])
        for k in ('f3h','f2t'):
            for n,c in C:
                print('%-22s %-24s'%(NAME[k],n)+' || '.join('%s: %+.2f (%.2f), within half a point %+.2f to %+.2f; %d plays, went %.0f, %d out'%(y,r[0],r[1],*r[5],r[2],r[3],r[4]) for y,ys in Y for r in [one(cells(k,ys,c),k,race=PART=='race')]),flush=True)
    if PART=='exchange':
        J=[]
        for y,ys in Y:
            for air in (False,True):
                J+=[('%s%s, exchange free'%(y,', air drag' if air else ''),ys,{},None,air)]+[('%s%s, exchange %.2f s'%(y,', air drag' if air else '',v),ys,dict(hold={1:v-.93}),None,air) for v in (.65,.80,.95)]
            J+=[('%s, exchange free, home = third (no more at the plate)'%y,ys,'tie',None,False)]
        T=[j for j in J if j[2]=='tie']; J=[j for j in J if j[2]!='tie']
        for n,z,l in go(J): print('%-34s exchange %.2f'%(n,.93+z[1]),say(z,l),flush=True)
        x=load(A); d=np.array([150,200,250,280,300,330.]); print('flight, 89 mph, 150 200 250 280 300 330 ft: ours',np.round(OLD(d,89.),2),'air drag',np.round(drag(d,89.),2))
        for j in T: # home=third: one value for both, by a scan
            R=go([(v,j[1],dict(hold={0:v,1:v}),None,False) for v in (0,.1,.2,.3)]); b=max(R,key=lambda r:r[2]); print('%-34s exchange %.2f'%(j[0],.93+b[1][1]),say(b[1],b[2]),flush=True)
