# Part 1.16: the refitted rule told on our own touched balls (base arm g, 104 to 107), against the rule in play on the same balls: each ball drawn again REP times with one set of draws. The flight's turn is turnfit's (launch and mph); in play the rule takes out its table's (launch only).   python3 tell.py [NAME ..]
from lib7e import *; TF=json.loads(open('out/turnfit.txt').read().strip().split('\n')[-1]); REP=6; r=np.random.default_rng(11)
o=our(*G4); o=o[o.meant>-900].reset_index(drop=True); o=o.loc[np.repeat(o.index,REP)].reset_index(drop=True); n=len(o); L=o.R.values==0; la,ev=o.la.values,o.ev.values
z1,z2,z3,z4,uu=[r.normal(size=n) for _ in range(4)]+[r.random(n)]; TILT=32.15-6.8*(o.z-2.45)+4.3*o.ins+3.86*o.lean/1.938+3.4*z4; TT=np.tan(np.radians(TILT.clip(5,60).values)); print('our tilt: mean %.1f sd %.1f, tan mean %.4f (MLB .6385)'%(TILT.mean(),TILT.std(),TT.mean()))
TB=S['turn']; hh=lambda q:(lambda v:v/np.sqrt(1+v*v))((q-TB['at'])/TB['W']); told=np.interp(la,TB['la'],TB['by']); true=np.interp(la,TF['la'],TF['by'])*(ev.clip(50,120)/90)**np.interp(la,TF['la'],TF['pow'])
def leave(p,t):
    q=p.copy()
    for _ in range(4): v=(q-TB['at'])/TB['W']; h=np.sqrt(1+v*v); q-=(q+t*v/h-p)/(1+t/(TB['W']*h**3))
    return q
def field(y,K):   # K: (n,11) or two maps mixed; y -> where fielded
    i=np.clip((K<=y[:,None]).sum(1)-1,0,9); j=np.arange(n); p=FLD[i]+9*(y-K[j,i])/(K[j,i+1]-K[j,i]); return np.where(y<K[:,0],-45+y-K[:,0],np.where(y>K[:,10],45+y-K[:,10],p))
def old():
    u,lost,mid,sd,w=parts(o); air=1/(1+np.exp((10-la)/2)); K=(1-air)[:,None]*GR+air[:,None]*AI; p=field(mid+sd*z1,K)+np.where(L,.5,-.5)*((1-air)*S['left'][0]+air*S['left'][1]); return np.where(uu<w,S['stray']['mid']+S['stray']['sd']*z2,p)
def new(nm):
    R=json.load(open('/root/w/rule-%s.json'%nm)); X={**{'j%d'%i:0. for i in range(10)},**R['X']}; u=np.clip(la-o.aa.values,-70,70); T_=TT/R['TM']; lost=np.clip(1-ev/(1.23*o.bat_speed.values+.2116*o.release_speed.values),0,.7); g=1-X['tt']+X['tt']*T_; s3=3*np.logaddexp(0,u/3)
    mid=X['A']-g*(X['kt']*u+(X['ku']-X['kt'])*s3)+X['tc']*(T_-1)+X['bat']*o.ad.values+X['c']*o.ins.values+o.lean.values; q=u*u/1600; sd=np.exp(X['s0']+abs(X['kk'])*lost+X['uu']*q/(1+q))*o.wild.values; w=1/(1+np.exp(-(X['w']+X['wt']*np.clip(-u,0,40)/20+X['wk']*lost)))
    a=1/(1+np.exp((10-la)/2)); G_=np.array([X['g%d'%i] for i in range(10)]); H_=np.array([X['h%d'%i] for i in range(10)]); J_=np.array([X['j%d'%i] for i in range(10)]); at=int(nm.split('-h')[1]) if '-h' in nm else 0; e=np.maximum(0,(ev-at)/10).clip(0,3) if at else ((ev-90)/10).clip(-3,3); cen=lambda y:y-y[...,5:6]
    def kn(s): return cen(np.concatenate([np.zeros(s.shape[:-1]+(1,)),np.cumsum(s*9,-1)],-1))
    K=(1-a)[:,None]*kn(np.exp(G_))[None]+a[:,None]*kn(np.exp(G_+H_+J_*e[:,None])); p=field(mid+sd*z1,K)+np.where(L,.5,-.5)*((1-a)*X['rl']+a*X['ra']); return np.where(uu<w,X['m2']+np.exp(X['s2'])*z2,p)

HB=[np.arange(-45,46,5.),np.r_[-91,14,np.arange(17,45,3),50,91],np.r_[0,86,np.arange(89,113,3),130]]
b0=our(*G4); b0=b0[b0.fair&b0.p.notna()]; cell=lambda p,l,e:[np.clip(np.searchsorted(b,v,'right')-1,0,len(b)-2) for b,v in zip(HB,(p,l,e))]
A=np.zeros([len(b)-1 for b in HB]); B=A.copy(); np.add.at(A,tuple(cell(b0.p,b0.la,b0.ev)),b0.hr.values); np.add.at(B,tuple(cell(b0.p,b0.la,b0.ev)),1.); HRT=A/np.maximum(B,1)
D12=np.linspace(-45,45,13); m=big(); m=m[m.fair&m.p.notna()]; m6=big((2026,)); m6=m6[m6.fair&m6.p.notna()]; BA=[-60,-14,-6,1,8,15,60]
def read(nm,p,l,e,R_,w=None,hr=None,ad=None,all_=None):
    f=np.abs(p)<=45; h=f&(e>=98); a=h&(l>=18)&(l<=36); k=h&(l>=20)&(l<=40); s=lambda i,x:100*x[i].mean(); q=lambda v,b:100*np.histogram(v,b)[0]/len(v); hr=HRT[tuple(cell(p,l,e))] if hr is None else hr
    fl=lambda lo,hi:s(f&(l>=20)&(l<=40)&(e>=lo)&(e<hi),(p<-30)*1.)
    print('%-22s'%nm,'past 30 at 80 86 92 98 104 up',T([fl(80,86),fl(86,92),fl(92,98),fl(98,104),fl(104,130)]),'| 98 up %.2f (18-36 %.2f)'%(fl(98,130),s(a,(p<-30)*1.)),'| 86-98 %.1f'%fl(86,98),'\n     twelve',T(q(p[a],D12)),'sd %.1f'%p[a].std(),'\n     homers by sixth',T([100*hr[k&(p>=x)&(p<y)].mean() for x,y in zip([-60,-30,-15,0,15,30],[-30,-15,0,15,30,60])]),'| of 100 fair %.2f'%(100*hr[f].mean()),'| pulled past 20 R L',T([100*hr[f&(R_==v)&(p>20)].sum()/hr[f&(R_==v)].sum() for v in (1,0)]),
      '| share of touched fair %.2f'%(100*f.mean()) if all_ else '','| grounders, liners, flies: spread %s, past 30 opp %s, past 20 pulled %s'%tuple(T(x) for x in zip(*[(p[i].std(),s(i,(p<-30)*1.),s(i,(p>20)*1.)) for i in (f&(l<10),f&(l>=10)&(l<25),f&(l>=25)&(l<50))])),flush=True)
    if ad is not None: print('     bat direction on hard 18-36: sd %.2f; at 5 20 50 80 95 %s | bands: share, bat, ev'%(ad[a].std(),T(np.quantile(ad[a],[.05,.2,.5,.8,.95]))))
    return p,f
if __name__=='__main__':
    read('MLB 24-25',m.p.values,m.la.values,m.ev.values,m.R.values*1,hr=m.hr.values,ad=None); read('MLB 26',m6.p.values,m6.la.values,m6.ev.values,m6.R.values*1,hr=m6.hr.values)
    b1=our(*G4); b1=b1[b1.fair&b1.p.notna()]; read('base, played',b1.p.values,b1.la.values,b1.ev.values,b1.R.values*1,hr=b1.hr.values); print()
    turn=lambda p:(lambda q:q+true*hh(q))(leave(p,told)); R_=o.R.values*1; P=old(); read('in play, told, meant',P,la,ev,R_,all_=1); read('  ... and flown',turn(P),la,ev,R_,all_=1,ad=o.ad.values)
    for nm in sys.argv[1:] or ['tilt','mapev','tmap']: P=new(nm); read(nm+', told, meant',P,la,ev,R_,all_=1); read('  ... flown, old table',turn(P),la,ev,R_,all_=1); read('  ... flown, new table',(lambda q:q+true*hh(q))(leave(P,true)),la,ev,R_,all_=1,ad=o.ad.values)
    bs=np.arange(40,121,4.); HE=lambda e,w=None:(lambda h:h/h.sum())(np.histogram(np.clip(e,40.01,119.9),bs,weights=w)[0]); mm=HE(m.ev.values); print('fair balls\' exit speed in the wrong place, less the base\'s way: ',' '.join('%s %.2f'%(nm,50*np.abs(HE(ev[np.abs(P)<=45])-mm).sum()) for nm,P in [('in play',turn(old()))]+[(x,(lambda P:(lambda q:q+true*hh(q))(leave(P,true)))(new(x))) for x in sys.argv[1:]]))
