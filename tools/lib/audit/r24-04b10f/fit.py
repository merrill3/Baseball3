# Fits what a mistimed swing costs each hitter: MLB's log-odds by direction of (own) a hitter's own misses, (speed) a mph of bat speed and (climb) a sd of climb beside it (part1.py), never strikeouts nor the spread of misses. The league's misses by type x strikes and by direction are held at W2's.
# CASE with m: fastballs' misses by direction aim at MLB's own (same places) in place of W2's, with the fastballs' centre and their where spread beside them; misses by height held too.   free: a (the hitter's part in the spread, SWING.pass.own), b fast, slow (mistime.own), path fast, slow (mistime.path); league: cost x2, strikes' shares x3, reach by type x8.   fit.py CASE OUT.json REC..    CASE: which of a b c(two b's) p q(two paths) are free, e.g. abp; '-' none
from paper import *; from scipy.optimize import least_squares
case,out=sys.argv[1:3]; O=read(*sys.argv[3:]); n=O.groupby('id').id.transform('size').values; O=O[n>=300].reset_index(drop=True); lo_=np.log(O.own.values); PA=O.path.values; i2=(O.g.values>0)*1; T0=O.t.values; J=T0*3+O.s.values; k=cells(O).values; G=O.g.values; DB=O.db.values; GD=G*27+O.s.values*9+DB
N=np.bincount(k); ok=N[k]>=8; hid,inv=np.unique(O.id.values,return_inverse=True); nh=np.bincount(inv); X1=np.column_stack([O.mph.values,PA]); p0=pmiss(O); B=lambda x,m,w=None:np.bincount(x,w,m); hT=B(J,24,p0)/B(J,24); hG=B(GD,81,p0)/np.maximum(B(GD,81),1); wG=np.sqrt(B(GD,81)/np.add.reduceat(B(GD,81),np.arange(0,81,9)).repeat(9))
HZ=T0*8+np.digitize(O.z.values,[.6,1.2,1.6,2.2,2.9,3.5,4.])+(O.s.values==2)*64; nz=np.maximum(B(HZ,128),1); hZ=B(HZ,128,p0)/nz; hZ0=hZ; zW=np.sqrt(np.minimum(nz/len(O),.05))
if 'm' in case:
    M_=pd.read_pickle('/root/w/mlbsw.pkl'); ref=B(O.c.values+400*O.s.values,1200); km=M_.c.values+400*M_.s.values; nm=np.bincount(km,minlength=1200); wm=np.where(nm>=5,ref/np.maximum(nm,1),0)[km]; gm=M_.g.values*27+M_.s.values*9+np.clip(np.digitize(M_.ad.values,E_)-1,0,8); hm=np.bincount(gm,wm*M_.miss.values,81)/np.maximum(np.bincount(gm,wm,81),1e-9); W2c=hG.copy(); hG=np.where(np.arange(81)<27,hm,hG)
MO=np.array([[.43,.52,.42,.33,.27,.26,.31,.39,.47],[.57,.56,.52,.43,.36,.28,.29,.33,.47],[.63,.54,.58,.51,.46,.30,.30,.37,.34]])/.92    # own, a true sd; .92: the halves agree
MS=np.array([[.37,.23,.21,.25,.21,.18,.18,.19,.20],[.20,.20,.19,.16,.19,.16,.12,.17,.15],[.31,.13,.19,.20,.22,.21,.15,.17,.12]])/2.55    # a mph
MC=np.array([[.27,.37,.29,.14,.07,.09,.17,.25,.41],[.40,.40,.35,.29,.21,.17,.23,.27,.40],[.30,.35,.42,.37,.28,.14,.17,.26,.17]])        # a sd of climb
def reads(p):
    e=(np.bincount(k,p)/np.maximum(N,1))[k]; w=np.where(ok,e*(1-e),0); r=np.where(ok,p-e,0); q=np.bincount(inv,r)/np.maximum(np.bincount(inv,w),1e-9); sq=np.sqrt(np.cov(q,aweights=nh)); S=np.zeros((3,3,9)); W=np.zeros((3,9)); z=q[inv]/sq*sq; cid=G*9+DB
    f=lambda a,b:np.bincount(cid,w*a*b,27); s=np.maximum(np.bincount(cid,w,27),1e-9); c=lambda a,b:f(a,b)-np.bincount(cid,w*a,27)*np.bincount(cid,w*b,27)/s; y=lambda a:np.bincount(cid,r*a,27)
    S[0]=(y(z)/np.maximum(c(z,z),1e-9)*sq).reshape(3,9); a,b=X1.T; A,Bb,C,u,v=c(a,a),c(a,b),c(b,b),y(a),y(b); d=np.maximum(A*C-Bb*Bb,1e-9); S[1]=((C*u-Bb*v)/d).reshape(3,9); S[2]=((A*v-Bb*u)/d).reshape(3,9); W=(s/np.add.reduceat(s,[0,9,18]).repeat(9)).reshape(3,9); return S,W,sq
P0=A['SWING.pass']; c0=np.array(A['SWING.mistime']['cost']); k0=np.array([A['SWING.noStrike'],A['SWING.oneStrike'],A['SWING.twoStrike']])
def unpack(v):
    v=list(v); a=v.pop(0) if 'a' in case else 1+P0['wider']; b=[0,0]
    if 'b' in case: b=[v.pop(0)]*2
    if 'c' in case: b=[v.pop(0),v.pop(0)]
    h=[0,0]
    if 'p' in case: h=[v.pop(0)]*2
    if 'q' in case: h=[v.pop(0),v.pop(0)]
    return a,b,h,np.exp(v[0:2]),np.exp(v[2:5]),np.array(v[5:13])
def ext(v): return (v[-4],np.exp(v[-3]),v[-2],np.exp(v[-1])) if 'm' in case else (0.,1.,0.,1.)
def model(v): a,b,h,c,s,R=unpack(v); at,fs,md,sh=ext(v); Q=json.loads(json.dumps(A)); Q['SWING.mistime']['at'][0]+=at; Q['SWING.pass']['sd'][0]/=fs**(1/P0['wider']); Q['SWING.pass']['mid'][0]+=md; Q['SWING.pass']['share'][0]*=sh; return pmiss(O,a=Q,f=np.exp(np.array(b)[i2]*lo_+np.array(h)[i2]*PA),sf=np.exp((a-1-P0['wider'])*lo_),cost=c0*c,k=k0*s,lift=R[T0])
def res(v):
    p=model(v); S,W,sq=reads(p); w=np.sqrt(W); R=unpack(v); return np.concatenate([(10*w*(S[0]-MO)).ravel(),(10*w*(S[1]-MS)*2.55).ravel()*.7,(10*w*(S[2]-MC)).ravel()*.7,100*(B(J,24,p)/B(J,24)-hT)*.7,25*wG*(B(GD,81,p)/np.maximum(B(GD,81),1)-hG),R[5]*3,*([60*zW*(B(HZ,128,p)/nz-hZ)] if 'm' in case else [])])
x=[1.2]*('a' in case)+[.6]*(('b' in case)+2*('c' in case))+[.1]*(('p' in case)+2*('q' in case))+[0]*13+[0.,0.,0.,0.]*('m' in case)
r=least_squares(res,x,diff_step=.01,x_scale=[.3]*(len(x)-13-4*('m' in case))+[.1]*13+[4,.2,.3,.2]*('m' in case),max_nfev=20) if case!='-' else None; v=r.x if r else np.array(x); a,b,h,c,s,R=unpack(v); p=model(v); S,W,sq=reads(p); F=lambda q,f='%+.2f':' '.join(f%u for u in q)
print('=====',case,'cost %.1f'%((res(v)**2).sum()/2),'| a %.2f b %.2f %.2f path %.2f %.2f'%(a,*b,*h),'| league: cost x',np.round(c,3),'strikes x',np.round(s,3),'reach',np.round(R,3)); print('missed %.2f, was %.2f | hitters\' log-odds sd %.3f (MLB .408) | true spread of misses %.2f, was %.2f | types off, worst %.2f, by direction and strikes worst (1000+) %.1f'%(100*p.mean(),100*p0.mean(),sq,spread(O,p)[0],spread(O,p0)[0],100*abs(B(J,24,p)/B(J,24)-hT).max(),100*np.abs(np.where(B(GD,81)>1000,B(GD,81,p)/np.maximum(B(GD,81),1)-hG,0)).max()))
if 'm' in case:
    at,fs,md,sh=ext(v); print('   fastballs: centre %+.1f ms, where spread x %.2f, middle %+.2f in, x %.2f'%(at,fs,md,sh),'| heights off W2 worst (1000+) %.1f'%(100*np.abs(np.where(nz>1000,B(HZ,128,p)/nz-hZ,0)).max())); cc=B(GD,81,p)/np.maximum(B(GD,81),1)
    MZ=M_.t.values*8+np.digitize(M_.z.values,[.6,1.2,1.6,2.2,2.9,3.5,4.])+(M_.s.values==2)*64; mz=np.bincount(MZ,M_.miss,128)/np.maximum(np.bincount(MZ,minlength=128),1); hz=B(HZ,128,p)/nz
    for q in (0,1,2,8,9,10): print('   ',T[q%8],'2 strikes' if q>7 else '0-1','by height MLB/W2/now',' '.join('%.0f/%.0f/%.0f'%(100*mz[q*8+b],100*hZ[q*8+b],100*hz[q*8+b]) if nz[q*8+b]>150 else '.' for b in range(8)))
    for j in range(3): print('   fast %d missed by direction MLB/W2/now'%j,' '.join('%.0f/%.0f/%.0f'%(100*hG[j*9+b],100*W2c[j*9+b],100*cc[j*9+b]) for b in range(9)))
for i in range(3): print('  ',GN[i],'share',F(100*W[i],'%.0f'),*['\n      %-6s MLB '%n+F(m[i]*u)+' | ours '+F(S[j][i]*u) for j,(n,m,u) in enumerate((('own',MO,1),('speed',MS,2.55),('climb',MC,1)))])
if case!='-':
    Z=json.loads(json.dumps(A)); Z['SWING.pass'].update(own=round(a,3)); Z['SWING.mistime'].update(cost=[round(float(u),4) for u in c0*c],own=[round(float(u),3) for u in b],path=[round(float(u),3) for u in h])
    at,fs,md,sh=ext(v); Z['SWING.pass']['mid'][0]=round(float(Z['SWING.pass']['mid'][0]+md),4); Z['SWING.pass']['share'][0]=round(float(Z['SWING.pass']['share'][0]*sh),4); Z['SWING.mistime']['at'][0]=round(float(Z['SWING.mistime']['at'][0]+at),2); Z['SWING.pass']['sd'][0]=round(float(Z['SWING.pass']['sd'][0]/fs**(1/P0['wider'])),4)
    for n_,u in zip(('noStrike','oneStrike','twoStrike'),k0*s): Z['SWING.'+n_]=round(float(u),4)
    for t,u in zip(T,R): Z['TYPE.%s.reach'%t]=round(float(A['TYPE.%s.reach'%t]*np.exp(u)),4)
    json.dump(Z,open(out,'w'))
