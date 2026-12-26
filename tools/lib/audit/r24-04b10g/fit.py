# 4b10g part 2, paper: the fewest numbers that give MLB's fastball misses by direction and by the swing's own speed, with the heights and types. Never strikeouts.
#   fit.py CASE OUT.json REC..    CASE, letters: d timing (cost, at), m middle and share, w wider for fastballs, k strikes' shares (fastballs only: K), e effort by kind, l slow.late fastballs, c effort in what mistiming costs too (fastballs, slow pitches), p a price a mph of the swing's own speed (spread x e^(p x mph), fast and slow, up to top mph) in place of effort, P the same in what mistiming costs, a slow.early and back for slow pitches (A: early alone, back 0), u the price as SWING.push has it: fastballs in the cost, slow pitches in the spread, top, t reach by type (always)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from both import *; from scipy.optimize import least_squares
case,out=sys.argv[1:3]; O=ours(*sys.argv[3:]); M=mlb(); i=grp(O); fa=i==0; b=dirb(O); s3=O.s.values; t=O.t.values; pl=O.c.values+400*s3; W=dict(late=.0998,frm=(-5.0054,-21.224),soft=10,early=.0091,back=-20,reach=4.1403,near=.1728,pw=.6974,two=1.2487,tip=3.0219,tail=.0917,bend=1.922,up=2.4984,sd=3.4824)
edge=lambda x,z:np.maximum(abs(x)-.83,np.maximum(1.6-z,z-3.5))
def lost(late,ea=W['early'],bk=W['back'],place=1):
    f=np.array(W['frm'])[i]; so=lambda x:W['soft']*np.logaddexp(0,x/W['soft']); L=np.where(fa,late,W['late']); return L*so(O.tm.values-f)+np.where(fa,W['early'],ea)*so(np.where(fa,W['back'],bk)-O.tm.values+f)+place*(W['reach']*np.maximum(0,edge(O.in_.values,O.z.values)+W['near'])**W['pw']+(s3==2)*W['two'])
def dvof(y): return W['up']+y-W['tail']*np.maximum(0,-y-W['tip'])**W['bend']
yy=np.linspace(-60,20,8001); dv0=O.bs.values-O.mph.values; dv0=dv0-np.median(dv0-dvof(-lost(W['late']))); Z=np.clip((np.interp(dv0,dvof(yy),yy)+lost(W['late']))/W['sd'],-4,2.5)
if __name__=='__main__': print('the swing\'s own draw read back: mean %.3f sd %.3f (0, 1); tie with timing %.3f'%(Z.mean(),Z.std(),np.corrcoef(Z,O.tm)[0,1]))
lo=np.log(O.own.values); PA=O.path.values; ko=np.array([H2['SWING.noStrike'],H2['SWING.oneStrike'],H2['SWING.twoStrike']]); P0=H2['SWING.pass']; M0=H2['SWING.mistime']; HB=np.digitize(O.z.values,[.6,1.2,1.6,2.2,2.9,3.5,4.]); g3=O.g.values
def pm(q):
    "q: dict of the numbers; H2's by default"
    v=dict(cost=M0['cost'][0],at=M0['at'][0],mid=P0['mid'][0],share=P0['share'][0],sd=P0['sd'][0],wf=P0['wider'],k=ko,kf=np.ones(3),ef=.005,es=.005,cf=0.,cs=0.,p=None,top=9.,pc=(0.,0.),R=np.zeros(8),m1=P0['mid'][1],s1=P0['share'][1],w1=P0['wider'],a1=M0['at'][1],c1=M0['cost'][1],ks=np.ones(3),late=W['late'],own=M0['own'][0]); v.update(q); sd=O.sd.values
    mean=np.where(fa,v['mid']+v['share']*O['mean'].values,v['m1']+v['s1']*O['mean'].values); wi=np.where(fa,v['wf'],v['w1']); SD=np.array([v['sd'],*P0['sd'][1:]])[g3]
    if v['p'] is not None: DD=np.minimum(v['raw'],v['top'])
    S=sd*v['k'][s3]*np.where(fa,v['kf'][s3],v['ks'][s3])*(np.maximum(.5,1+np.where(fa,v['ef'],v['es'])*Z) if v['p'] is None else np.exp(np.array(v['p'])[i]*DD))*(sd/SD)**wi*np.exp((P0['own']-1-wi)*lo)
    u=(O.tm.values-np.where(fa,v['at'],v['a1']))/80; f=np.exp(np.where(fa,v['own'],M0['own'][1])*lo+.131*PA+(np.where(fa,v['cf'],v['cs'])*Z if v['p'] is None else np.array(v['pc'])[i]*DD)); R=O.reach.values*np.exp(v['R'][t]-np.where(fa,v['cost'],v['c1'])*f*u*u); return np.where(abs(O.tm.values)>80,1.,1-(ndtr((R-mean)/S)-ndtr((-R-mean)/S)))
# targets: MLB's rates on our places
def tgt(km,ko_,n):
    "MLB's missed % in n groups, each on our group's places (place x strikes); and our counts"
    N=np.zeros((n,1200)); K=N.copy(); c=M.c.values+400*M.s.values; np.add.at(N,(km,c),1); np.add.at(K,(km,c),M.miss.values); A=np.zeros((n,1200)); np.add.at(A,(ko_,pl),1); A=np.where(N>=5,A,0); return 100*(A*K/np.maximum(N,1)).sum(1)/np.maximum(A.sum(1),1),np.bincount(ko_,minlength=n)
mb=dirb(M); mi=grp(M); mH=np.digitize(M.z.values,[.6,1.2,1.6,2.2,2.9,3.5,4.]); kD=(i*27+s3*9+b); tD,nD=tgt(mi*27+M.s.values*9+mb,kD,54); kH=(t*3+s3)*8+HB; tH,nH=tgt((M.t.values*3+M.s.values)*8+mH,kH,192); kT=t*3+s3; tT,nT=tgt(M.t.values*3+M.s.values,kT,24)
su=np.clip(np.digitize(O.dv.values,DVB)-1,0,9); ms=np.clip(np.digitize(M.dv.values,DVB)-1,0,9); tS=np.array([[M.xm.values[(mi==j)&(ms==k)].mean() for k in range(10)] for j in (0,1)]); pk=((t*3+s3)*6+np.digitize(O.z.values,[1,1.6,2.2,2.9,3.5]))*4+np.digitize(abs(O.in_.values),[.4,.83,1.2]); _,who=np.unique(O.id.values,return_inverse=True); cnt=lambda k:np.maximum(np.bincount(k),1); npk,nwho=cnt(pk),cnt(who)
def speed(p,dv=None):
    x=100*p; x=x-(np.bincount(pk,x)/npk)[pk]; x=x-(np.bincount(who,x)/nwho)[who]; k=i*10+(su if dv is None else np.clip(np.digitize(dv,DVB)-1,0,9)); return (np.bincount(k,x,20)/np.maximum(np.bincount(k,minlength=20),1)).reshape(2,10)
def upslow(q): return float(np.average((dvof(W['sd']*Z-lost(W['late']))-dvof(W['sd']*Z-lost(W['late'],q['ea'],q['bk'])))[~fa]))   # slow pitches' own `up`: their average bat speed stays
def newdv(q):
    if 'late' not in q and 'ea' not in q: return O.dv.values
    bs=O.bs.values-dvof(W['sd']*Z-lost(W['late']))+dvof(W['sd']*Z-lost(q.get('late',W['late']),q.get('ea',W['early']),q.get('bk',W['back']))); x=bs-(np.bincount(pk,bs)/npk)[pk]; return x-(np.bincount(who,x)/nwho)[who]
cO=cells(O).values; cM=cells(M).values; dO=i*9+b; dM=mi*9+mb; IDn=lambda c:np.maximum(np.bincount(c),1); nO=IDn(cO); cat18=lambda x,k,ok:np.bincount(k[ok],x[ok],18)
def price(x,dv,c,n,k):
    "points of misses a harder mph at the same direction, type, place and strikes, by direction (18: fast, slow)"
    ok=(dv>-8)&(dv<5); r=lambda y:y-(np.bincount(c,y)/n)[c]; u=r(dv); y=r(x); N=np.maximum(np.bincount(k[ok],minlength=18),1); u=u-(cat18(u,k,ok)/N)[k]; return cat18(u*y,k,ok)/np.maximum(cat18(u*u,k,ok),1e-9)
tP=price(100*M.miss.values,M.dv.values,cM,IDn(cM),dM); tM=np.array([M.dv.values[dM==k].mean() for k in range(18)]); nP=np.bincount(dO,minlength=18)
def alone(x,dv,j,ii): e=(ii==j)&(dv>-8)&(dv<5); u=dv[e]-dv[e].mean(); return (u*x[e]).sum()/(u*u).sum()
tA=[alone(M.xm.values,M.dv.values,j,mi) for j in (0,1)]
g=lambda p,k,n:100*np.bincount(k,p,n)/np.maximum(np.bincount(k,minlength=n),1)
def un(v):
    v=list(v); q={}; n=v.pop
    q['R']=np.array([n(0) for _ in range(8)])
    if 'd' in case: q['cost']=np.exp(n(0)); q['at']=10*n(0)
    if 'm' in case: q['mid']=n(0); q['share']=n(0)
    if 's' in case: q['sd']=P0['sd'][0]*np.exp(-n(0)/(1+P0['wider']))
    if 'w' in case: q['wf']=n(0)
    if 'k' in case: q['k']=ko*np.exp([n(0) for _ in range(3)])
    if 'K' in case: q['kf']=np.exp(np.array([n(0),n(0),n(0)]))
    if 'e' in case: q['ef']=n(0); q['es']=n(0)
    if 'c' in case: q['cf']=n(0); q['cs']=n(0)
    if 'l' in case: q['late']=n(0)
    if 'a' in case: q['ea']=n(0); q['bk']=100*n(0)
    if 'p' in case: q['p']=[n(0),n(0)]; q['top']=10*n(0)
    if 'P' in case: q['pc']=[n(0),n(0)]
    if 'A' in case: q['ea']=n(0); q['bk']=0.
    if 'u' in case: q['p']=[0.,n(0)]; q['pc']=[n(0),0.]; q['top']=10*n(0)
    q['us']=upslow(q) if 'ea' in q else 0.
    q['raw']=dvof(W['sd']*Z-lost(W['late'],q.get('ea',W['early']),q.get('bk',W['back']),0))+q['us']*(i==1)   # without what reaching and two strikes cost it: MLB's price is read at the same place and strikes
    q['dv']=newdv(q)
    return q
x0=[0.]*8+([np.log(4.4),-.43] if 'd' in case else [])+([.63,1.27] if 'm' in case else [])+([0.] if 's' in case else [])+([.54] if 'w' in case else [])+[0.]*3*(('k' in case)+('K' in case))+([.1,.02] if 'e' in case else [])+([.1,.02] if 'c' in case else [])+([.0998] if 'l' in case else [])+([.08,-.05] if 'a' in case else [])+([.08,.03,.4] if 'p' in case else [])+([.05,.02] if 'P' in case else [])+([.1] if 'A' in case else [])+([.12,.2,.29] if 'u' in case else [])
wq=lambda n:np.sqrt(np.minimum(n/n.sum(),.05)); IN=slice(2,9)
def reads(p,q): return g(p,kD,54),g(p,kH,192),g(p,kT,24),speed(p,q['dv'])
def res(v):
    q=un(v); p=pm(q); D,Hh,T_,S=reads(p,q); P=price(100*p,q['dv'],cO,nO,dO); w9=np.sqrt(nP/np.r_[np.full(9,nP[:9].sum()),np.full(9,nP[9:].sum())]); om=np.bincount(dO,q['dv'],18)/nP; x=np.bincount(pk,100*p)/npk; x=100*p-x[pk]; x=x-(np.bincount(who,x)/nwho)[who]; al=[2*(alone(x,q['dv'],j,i)-tA[j]) for j in (0,1)]; return np.concatenate([4*wq(nD)*(D-tD)*np.r_[np.ones(27),np.full(27,.3)],4*wq(nH)*(Hh-tH),1.5*wq(nT)*(T_-tT),(.5*(S-tS)[:,IN]).ravel(),3*np.asarray(q['R']),3*w9*(P-tP),al,(2*w9*(om-tM))[9:]*('a' in case)])
F=lambda a,f='%.0f':' '.join(f%u for u in a)
def show(n,q):
    q=dict(q); q.setdefault('dv',O.dv.values); q.setdefault('raw',0); p=pm(q); P=price(100*p,q['dv'],cO,nO,dO); om=np.bincount(dO,q['dv'],18)/nP; D,Hh,T_,S=reads(p,q); dv=q['dv']; O2=O.assign(xm=0.); x=100*p; x=x-(np.bincount(pk,x)/npk)[pk]; O2['xm']=x-(np.bincount(who,x)/nwho)[who]; O2['dv']=dv
    a=lambda k:np.bincount(k%27%9+k//27*9,minlength=18); w=nD; al=lambda y:(np.bincount(np.arange(54)//27*9+np.arange(54)%9,y*w,18)/np.bincount(np.arange(54)//27*9+np.arange(54)%9,w,18)); d1,d2=al(D),al(tD); print('-----',n); sh=100*np.bincount(np.arange(54)//27*9+np.arange(54)%9,w,18)[:9]/w[:27].sum()
    print(' fast by direction, ours/MLB',' '.join('%.0f/%.0f'%u for u in zip(d1[:9],d2[:9])),'| worst with 2 %% or more %.1f'%max(abs(d1[:9]-d2[:9])[sh>=2]),'| two strikes',' '.join('%.0f/%.0f'%u for u in zip(D[18:27],tD[18:27]))); print(' slow by direction',' '.join('%.0f/%.0f'%u for u in zip(d1[9:],d2[9:])))
    for j in (0,1): print(' own speed',('fast','slow')[j],'ours',F(S[j],'%+.1f'),'| MLB',F(tS[j],'%+.1f'),'| worst -8 to 8: %.1f | a mph %+.2f'%(abs(S-tS)[j][IN].max(),slope(O2,i==j)))
    print(' a harder mph, same direction: fast ours',F(P[:9],'%+.1f'),'| MLB',F(tP[:9],'%+.1f'),'| slow ours',F(P[9:],'%+.1f'),'| MLB',F(tP[9:],'%+.1f'),'| own mph by direction, slow ours',F(om[9:],'%+.1f'),'MLB',F(tM[9:],'%+.1f'))
    e=Hh-tH
    for j in (0,1,2):
        L=[]
        for G in range(3):
            for r in range(8):
                k=(GR[np.arange(192)//24]==G)&(np.arange(192)//8%3==j)&(np.arange(192)%8==r); N=nH[k].sum()
                if N>150*len(sys.argv[3:]): L.append((G,r,(e[k]*nH[k]).sum()/N))
        print(' heights %d strikes: over 5: %d of %d, worst %.1f |'%(j,sum(abs(l[2])>5 for l in L),len(L),max(abs(l[2]) for l in L)),' '.join(('| ' if q_ and l[0]!=L[q_-1][0] else '')+'%+.0f'%l[2] for q_,l in enumerate(L)))
    n9=lambda y:np.array([np.average(y[k],weights=nT[k]) for G in range(3) for j in range(3) for k in [(GR[np.arange(24)//3]==G)&(np.arange(24)%3==j)]]); print(' types worst %.1f:'%abs(T_-tT).max(),F(T_-tT,'%+.1f'),'| nine cells worst %.1f:'%abs(n9(T_)-n9(tT)).max(),F(n9(T_)-n9(tT),'%+.1f'),'| all %.2f (MLB there %.2f)'%(100*p.mean(),np.average(tT,weights=nT)),'| spread of misses %.2f'%spread(O,p)[0]); return p
if __name__=='__main__':
    show('H2 as it is',{}); r=least_squares(res,x0,diff_step=.01,x_scale=[max(.1,abs(u)*.3) for u in x0],max_nfev=25); q=un(r.x); print('=====',case,'cost %.1f, was %.1f'%(r.cost,(res(x0)**2).sum()/2),{k:np.round(u,4).tolist() for k,u in q.items() if k not in ('dv','raw')}); show(case,q); P=json.loads(json.dumps(P0)); X=json.loads(json.dumps(H2)); e4=lambda y:round(float(y),4)
    if 'u' in case:
        P['mid'][0]=e4(q['mid']); P['share'][0]=e4(q['share']); P['wider']=[e4(q.get('wf',P0['wider'])),P0['wider']]; P['strikes']=[e4(y) for y in ko*q['kf']]; X['SWING.pass']=P; X['SWING.mistime']['cost'][0]=e4(q['cost']); X['SWING.mistime']['at'][0]=round(float(q['at']),2)
        X['SWING.push']=dict(late=e4(q['pc'][0]),wide=e4(q['p'][1]),top=round(float(q['top']),2)); X['SWING.slow.early']=[W['early'],e4(q['ea'])]; X['SWING.slow.back']=[W['back'],e4(q['bk'])]; X['SWING.slow.up']=[W['up'],e4(W['up']+q['us'])]
        for ty,y in zip(T,q['R']): X['TYPE.%s.reach'%ty]=e4(H2['TYPE.%s.reach'%ty]*np.exp(y))
        json.dump(X,open(out.replace('.json','-arm.json'),'w')); print(json.dumps({k:X[k] for k in X if X[k]!=H2.get(k)}))
    json.dump({k:np.asarray(u).tolist() for k,u in q.items() if k not in ('dv','raw')},open(out,'w'))
