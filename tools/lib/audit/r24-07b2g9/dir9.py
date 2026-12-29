# 7b2g9 part 3: a fair ball's direction on MLB alone, low balls where Savant tracked them; what is left over; the axis led beyond square, fitted on odd game-days, judged on even ones.   python -I -W ignore dir9.py [written]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *; from multiprocessing import Pool
LG=np.arange(-10,41,5.); HOWS=('plane','up'); WR=len(sys.argv)>1 and sys.argv[1]=='written'; NB=26000
def pre(a):   # direction at each lead, per ball, so the fit needn't solve again
    q,kw,how=a; return np.column_stack([solve9(q,q.laj.values,lead=L,how=how,**kw)[0] for L in LG])
def at(G,L): L=np.clip(L,LG[0],LG[-1]); i=np.clip(np.searchsorted(LG,L)-1,0,len(LG)-2); w=(L-LG[i])/(LG[i+1]-LG[i]); r=np.arange(len(G)); return G[r,i]*(1-w)+G[r,i+1]*w
def lead(p,q): return p[0]+p[1]*(q.front.values-30)/10+p[2]*q.ins.values
def world(q,p,mid,s=(9.,55.),seed=3,eh=0.):   # truth: these swings, a lead, the collision, a scatter; then the tracker's errors on the bat
    r=np.random.default_rng(seed); w=q.copy(); di=solve9(w,w.laj.values,lead=lead(p,w))[0]; w['off0']=di+mid+r.normal(size=len(w))*(s[0]+s[1]*np.maximum(w.lost-.08,0)); w=w[(w.off0>w.lo)&(w.off0<w.hi)].reset_index(drop=True); n=len(w); w['aa']+=r.normal(0,3.6,n); w['ad']+=r.normal(0,3.8,n); w['front']+=r.normal(0,3.1,n); w['h']+=r.normal(0,eh,n); return w
if __name__=='__main__':
    D=swings()
    if WR: D['land']=D.written
    F=fair9(D); F=F[F.haa.abs()<12]; F['even']=F.day%2==0; print('fair balls -30 to 50 with a place: %d (%s)'%(len(F),'as written' if WR else 'low balls tracked')); S=[F[F.yr==y].sample(NB,random_state=2).reset_index(drop=True) for y in Y]
    with Pool(4) as P:
        J=[]; f=lambda q,**k:P.apply_async(solve9,(q,q.laj.values),k)
        for q in S: z=np.zeros(len(q)); J.append(dict(level=f(q,ti=z+3),all32=f(q,ti=z+32),own=f(q),haa=f(q,haa=q.haa.values),**{'h%.1f'%c:f(q,ti=np.clip(c*q.h.values,3,75)) for c in (.4,.6,.8,.9,1.1,1.2)}))
        R=[{k:v.get()[0] for k,v in j.items()} for j in J]; G={}
        for h in HOWS: G[h]=P.map(pre,[(q,{},h) for q in S])
        G['plane haa']=P.map(pre,[(q,dict(haa=q.haa.values),'plane') for q in S]); W0=[world(q,(0,0,0),13.) for q in S[1:2]]+[world(q,(8.,0,0),0.) for q in S[1:2]]; GW=P.map(pre,[(w,{},'plane') for w in W0])
    KP=[(abs(r['own']-q.ad.values)<75)&np.all([abs(r[k]-q.ad.values)<90 for k in r],0) for q,r in zip(S,R)]; S=[q[k].reset_index(drop=True) for q,k in zip(S,KP)]; R=[{a:b[k] for a,b in r.items()} for r,k in zip(R,KP)]; G={h:[g[k] for g,k in zip(G[h],KP)] for h in G}
    print('### 627 finding 1 again (one set of balls for all; a middle of ours fitted): r and gain per 1,000 by year')
    B=[fit9(q,lambda p,q=q:np.full(len(q),p[0]),[8.])[1] for q in S]; P0={}
    for k in ('points','level','all32','own','haa'):
        o=[]
        for y,(q,r) in enumerate(zip(S,R)): g=q.ad.values if k=='points' else r[k]; mean=(lambda p,g=g:p[0]+p[1]*g) if k=='points' else (lambda p,g=g:p[0]+g); p,f_=fit9(q,mean,[8.,1.] if k=='points' else [8.]); o.append((np.corrcoef(tmean9(q,mean(p),*np.exp(p[-2:])),q.off0)[0,1],1000*(B[y]-f_),p[0],np.exp(p[-2]),np.exp(p[-1]))); P0[k,y]=(p,f_)
        o=np.array(o); print('  %-34s r %s | gain %s | middle %s | spread %.1f + %.0f lost'%(dict(points='where the bat points, sized',level='a level bat',all32='all hung at 32',own='each swing\'s own hang',haa='  and the pitch\'s own way sideways')[k],T(o[:,0],'%.3f'),T(o[:,1],'%.0f'),T(o[:,2],'%+.1f'),o[:,3].mean(),o[:,4].mean()))
    c=np.array([.4,.6,.8,.9,1.,1.1,1.2]); o=[]
    for y,(q,r) in enumerate(zip(S,R)): g=[fit9(q,lambda p,g=r['own' if x==1 else 'h%.1f'%x]:p[0]+g,[8.])[1] for x in c]; pf=np.polyfit(c[1:],g[1:],2); o.append(-pf[1]/2/pf[0])
    print('  hang asked, of Savant\'s:',T(o,'%.2f'))
    print('### what is left over (MLB less the hung bat with its middle), degrees to the pull side, by fifths: three years together (error); its slope by year')
    E=[]
    for y,(q,r) in enumerate(zip(S,R)): p=P0['own',y][0]; q['e']=q.off0-tmean9(q,p[0]+r['own'],*np.exp(p[-2:])); q['tt']=np.tan(q.aa*RAD)*np.tan(q.h*RAD)
    A=pd.concat(S,ignore_index=True)
    for n,cname in (('tan(climb) x tan(hang)','tt'),('how far in front','front'),('inside','ins'),('where the bat points','ad'),('height','z'),('pitch\'s way sideways','haa')):
        k=np.digitize(A[cname],A[cname].quantile([.2,.4,.6,.8]).values); m=[[A.e[(k==i)&(A.yr==y)].mean() for y in Y] for i in range(5)]; e=[max(se3(m[i]),A.e[k==i].std()/np.sqrt((k==i).sum())) for i in range(5)]; print('  %-24s at %s: %s (%s)'%(n,T(A.groupby(k)[cname].mean(),'%.2f'),T([np.mean(x) for x in m],'%+.1f'),T(e)),'| last less first, by year',T(np.array(m[4])-np.array(m[0]),'%+.1f'))
    print('  kind (4s si cu sl cb ch)',T([A.e[A.kind==k].mean() for k in KN],'%+.1f'),'| hand (left right)',T([A.e[A.R==h].mean() for h in (False,True)],'%+.1f'),'| turn to -30 -12 5 20 35',T(A.groupby(np.digitize(A.la-A.aa,[-30,-12,5,20,35])).e.mean(),'%+.1f'))
    X=np.column_stack([np.ones(len(A)),(A.tt-A.tt.mean())/A.tt.std(),(A.front-30)/10,A.ins,A.ad/10]); b=np.linalg.lstsq(X,A.e,rcond=None)[0]; by=np.array([np.linalg.lstsq(X[A.yr==y],A.e[A.yr==y],rcond=None)[0] for y in Y]); print('  all at once: a spread of tan x tan %+.2f, 10 in in front %+.2f, a foot inside %+.2f, 10 degrees of pointing %+.2f (errors %s)'%(*b[1:],T([se3(by[:,i]) for i in range(1,5)],'%.2f')))
    print('### the axis led beyond square: lead = a + b x (front less 30)/10 + c x feet inside; fitted on odd game-days, gain per 1,000 on even ones against the hung bat with its own middle'); OUT={}
    def forms(q,g,tag,odd):
        o=q[odd].reset_index(drop=True); e=q[~odd].reset_index(drop=True); go,ge=g[odd],g[~odd]; k0=int(np.argmin(abs(LG))); base,_=fit9(o,lambda p:p[0]+go[:,k0],[8.]); nb=nll9(e,base[0]+ge[:,k0],*np.exp(base[-2:])).mean(); r=[]
        for n,m,p0 in (('no lead, no middle',lambda p,q,g:g[:,k0]+0*p[0],[0.]),('a, no middle',lambda p,q,g:at(g,np.full(len(q),p[0])),[8.]),('a b c, no middle',lambda p,q,g:at(g,lead(p,q)),[8.,0.,0.]),('a b c and a middle',lambda p,q,g:at(g,lead(p,q))+p[3],[4.,0.,0.,6.])):
            p,_=fit9(o,lambda z:m(z,o,go),p0); v=nll9(e,m(p,e,ge),*np.exp(p[-2:])); mm=tmean9(e,m(p,e,ge),*np.exp(p[-2:])); L=lead(np.r_[p[:-2],0,0][:3] if n[0]=='a' else (0,0,0),e); r.append((n,1000*(nb-v.mean()),p[:-2],np.corrcoef(mm,e.off0)[0,1],np.quantile(L,[.05,.5,.95])))
        return base[0],r
    for h in G:
        res=[forms(q,g,h,~q.even.values) for q,g in zip(S,G[h])]; print('  turned %s; middle alone %s'%(dict(plane='in the swing\'s plane',up='round the vertical').get(h,'in the plane, the pitch\'s own way sideways in'),T([x[0] for x in res],'%+.1f')))
        for i in range(4): z=[x[1][i] for x in res]; print('     %-20s gain %s | r %s | words %s | lead 5 50 95: %s'%(z[0][0],T([x[1] for x in z],'%+.0f'),T([x[3] for x in z],'%.3f'),' / '.join(T(x[2],'%+.2f') for x in z),T(np.mean([x[4] for x in z],0),'%+.1f'))); OUT[h,z[0][0]]=np.mean([x[2] for x in z],0).tolist()
    for l,w,g in zip(('no lead, a middle of 13','a lead of 8, no middle'),W0,GW): k=abs(g[:,int(np.argmin(abs(LG)))]-w.ad.values)<75; b_,r=forms(w[k].reset_index(drop=True),g[k],l,~w.even.values[k]); print('  made-up world, %s, the tracker\'s errors on: middle alone %+.1f'%(l,b_),' ; '.join('%s: %+.0f, %s'%(x[0],x[1],T(x[2],'%+.2f')) for x in r))
    if not WR: json.dump({'%s|%s'%k:v for k,v in OUT.items()},open(H9+'/out/lead.json','w'))
