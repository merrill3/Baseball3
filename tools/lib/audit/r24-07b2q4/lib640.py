# 7b2q5: the reader of seconds to spare at the next base, for a man not forced. ours(arm) with MLB's noise put in, mlbn() MLB's plays, learn/read F, fit() the three curves at once (plan640.md).
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np,pandas as pd,lib639,glob,json; from math import erf
C='play outs occ i pos x y T0 ev la sp L v vb F F8 seen go choice m1 s0 carry judge dive near end code park'.split(); D='/root/w/n640'; ARMS=('hbfw','near','nearD','nearR'); SEEDS=(631,632,633,634); PARKS=[]; BLUR=None
def blur():
    """how far the written place is off, feet each way, on MLB's infielders whose cell is known (the cell's own 4.3 ft taken out)"""
    global BLUR
    if BLUR is None: l=pd.read_pickle('/root/w/lowc640.pkl'); l=l[(l.how==1)&(l.hit==0)]; q=[(l[a]-l[b]) for a,b in (('wx','cx'),('wy','cy'))]; BLUR=[max(0,((np.percentile(z,84)-np.percentile(z,16))/2)**2-4.33**2)**.5 for z in q]
    return BLUR
def parks():
    if not PARKS:
        import subprocess; t=subprocess.run(['node','-e',"const {loadCore}=require('/root/w/c639/tools/lib/load.js');const B=loadCore();console.log(JSON.stringify(B.teams.list.map((t,i)=>[i,t.park.name||t.park])))"],capture_output=True,text=True).stdout; PARKS.extend(i for i,n in json.loads(t) if n in lib639.OUTP); assert len(PARKS)==2,t[:300]
    return PARKS
def ours(a,seeds=SEEDS,noise=True):
    o=[]
    for s in seeds: d=pd.DataFrame(np.fromfile('%s/%s-%d.nf'%(D,a,s),'f4').reshape(-1,28).astype('f8'),columns=C); d['y']=s; d['arm']=a; o.append(d)
    d=pd.concat(o,ignore_index=True); d=d[(d.la<9.5)&(d.code!=4)&~d.park.isin(parks())].reset_index(drop=True); r=np.random.default_rng(11); g=d.pos.between(3,6).values; n=len(d); b=blur()
    j=lambda:r.uniform(-7.5,7.5,n)
    d['wx']=np.where(g,np.round(d.x/15)*15+j(),d.x+r.normal(0,b[0],n)); d['wy']=np.where(g,np.round((d.y-.5)/15)*15+.5+j(),d.y+r.normal(0,b[1],n)); d['rv']=d.v+r.normal(0,.6,n); d['rb']=d.vb+r.normal(0,.6,n); d['rl']=np.round(d.la); d['b']=d.L
    d['thrown']=(d.choice==d.i+2); d['out']=d.thrown&(d.end==0); d['k']=np.where(d.out,3,np.where(d.thrown,2,np.where(d.go==1,1,0))); d['diff']=np.nan; return d
def mlbn():
    q=lib639.mlb(); q=q[(q.outs<2)&(q.d!='error')].copy(); q['ab']=q.game_pk*1000+q.at_bat_number; l=pd.read_pickle('/root/w/lowc640.pkl').drop_duplicates('ab').set_index('ab'); r=np.random.default_rng(12); n=len(q)
    how=q.ab.map(l.how).fillna(0).values; wx,wy=(q.hc_x-126)*2.375,(205-q.hc_y)*2.375; k=how>0; q['how']=how; q['wx']=np.where(k,q.ab.map(l.cx)+r.uniform(-7.5,7.5,n),wx); q['wy']=np.where(k,q.ab.map(l.cy)+r.uniform(-7.5,7.5,n),wy)
    V=pd.concat([pd.read_csv(f,encoding='utf-8-sig').assign(y=int(f[-8:-4])) for f in sorted(glob.glob('/root/w/sprint-*.csv'))]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).sprint_speed; sp=lambda c:V.reindex(pd.MultiIndex.from_arrays([q[c],q.y])).values
    q['rb']=sp('batter'); q['v2_']=sp('on_2b'); q['v3_']=sp('on_3b'); q['rl']=q.la; q['b']=(q.stand=='L')*1.; q['pos']=q.pos.astype(int)
    s=pd.read_pickle('/root/w/s639.pkl')[['game_pk','at_bat_number','at']]; q=q.merge(s,on=['game_pk','at_bat_number'],how='left'); o=[]
    for i,nx in ((1,3),(2,4)):
        d=q[((q.occ>>i)&1)==1].copy(); c='r%d'%(i+1); d['i']=i; d['rv']=d['v%d_'%(i+1)]; go=d[c].isin(['up','out','over']); out=d[c]=='out'; ch=(d.events=='fielders_choice')&(d[c]=='up')
        if i==1: ch&=(d.occ==2)   # with a man on third as well the words don't say at whom
        d['k']=np.where(out,3,np.where(ch,2,np.where(go,1,0))); d=d[d[c]!='oth']; o.append(d)
    return pd.concat(o,ignore_index=True)
def feat(d,i):
    r=np.hypot(d.wx,d.wy)/50-2; a=np.arctan2(d.wx,d.wy)*2; e=(d.ev.clip(40,110)-85)/15; l=(d.rl.clip(-60,10)+15)/20; F=[r,a,e,l]
    X=[np.ones(len(d))]+F+[F[p]*F[q] for p in range(4) for q in range(p,4)]+[r**3,a**3,r*r*a,r*a*a,(e<-1)*(e+1),d.b,d.b*r,d.b*a,(d.rv.fillna(27.)-27)/2,(d.rb.fillna(27.)-27)/2]
    for bx,by in ((63.6,63.6),(0,127.3),(-63.6,63.6),(0,0)): q=np.hypot(d.wx-bx,d.wy-by); X+=[q/50,np.minimum(q,25)/25]
    return np.nan_to_num(np.column_stack([np.asarray(x,float) for x in X]))
def learn(d,ridge=1.):
    M={}
    for i in (1,2):
        for p in range(1,7):
            x=d[(d.i==i)&(d.pos==p)]
            if len(x)>60: A=feat(x,i); M[i,p]=np.linalg.solve(A.T@A+ridge*np.eye(A.shape[1]),A.T@x.F.values)
    return M
def read(d,M):
    f=np.full(len(d),np.nan)
    for (i,p),b in M.items(): m=((d.i==i)&(d.pos==p)).values; f[m]=feat(d[m],i)@b
    d=d.copy(); d['f']=f; return d
def all_ours():
    """every arm, read by a reader learned on the other two seasons; M learned on all"""
    H=pd.concat([ours(a) for a in ARMS],ignore_index=True); o=H.y%2; return pd.concat([read(H[o==0],learn(H[o==1])),read(H[o==1],learn(H[o==0]))]).sort_index(),learn(H)
_e=np.vectorize(erf); 
def Ph(z):   # normal, fast
    t=1/(1+.2316419*np.abs(z)); p=1-.3989423*np.exp(-z*z/2)*t*(.31938153+t*(-.356563782+t*(1.781477937+t*(-1.821255978+t*1.330274429)))); return np.where(z>=0,p,1-p)
GR={1:0,2:0,3:1,4:2,5:3,6:2}; N='start ask sd never width top d j'.split()
SC=np.array([.1,.1,.1,.1,.03,.05,.1,.1]); START=np.array([.1,.3,.2,.2,.1,.95,0.,.2]); LO=np.array([-1.5,-1.5,.01,0,.01,.3,-3,.02]); HI=np.array([1.5,3,1.5,.99,.8,1,3,3.])
def probs(t,o,seen=None):
    F=o.F.values; s=o.seen.values; g=Ph((-s+t[0]-t[6])/t[7]); z=F-t[0]; th=(1-t[3])*Ph((z-t[1])/t[2]); u=t[5]/(1+np.exp(-np.clip(z/t[4],-40,40))); return np.column_stack([1-g,g*(1-th),g*th*(1-u),g*th*u])
def cells(d,edges): return d.pos.map(GR).values*20+np.digitize(d.f.values,edges)
def nm(f,x0,step,it=700):
    n=len(x0); S=[x0]+[x0+step*np.eye(n)[k] for k in range(n)]; V=[f(x) for x in S]
    for _ in range(it):
        o=np.argsort(V); S=[S[k] for k in o]; V=[V[k] for k in o]
        if V[-1]-V[0]<1e-3: break
        c=np.mean(S[:-1],axis=0); r=c+(c-S[-1]); fr=f(r)
        if fr<V[0]: e=c+2*(c-S[-1]); fe=f(e); S[-1],V[-1]=(e,fe) if fe<fr else (r,fr)
        elif fr<V[-2]: S[-1],V[-1]=r,fr
        else:
            k=c+.5*((r if fr<V[-1] else S[-1])-c); fk=f(k)
            if fk<min(fr,V[-1]): S[-1],V[-1]=k,fk
            else: S=[S[0]]+[S[0]+.5*(x-S[0]) for x in S[1:]]; V=[V[0]]+[f(x) for x in S[1:]]
    k=int(np.argmin(V)); return S[k],V[k]
def fit(m,o,fix={},edges=None,err=True,x0=None):
    """m: plays with f and k; o: our plays (f, true F, seen). fix: {name: value}. Returns sizes, errors, misfit and its cells"""
    m=m[m.f.notna()]; o=o[o.f.notna()]
    if edges is None: edges=np.unique(np.quantile(m.f,np.arange(.1,1,.1)))
    cm,co=cells(m,edges),cells(o,edges); U=[u for u in np.unique(cm) if (co==u).sum()>=15]; o=o[np.isin(co,U)]; co=np.searchsorted(U,co[np.isin(co,U)]); keep=np.isin(cm,U); kk=m.k.values[keep].astype(int); cm=np.searchsorted(U,cm[keep]); n=np.zeros((len(U),4)); np.add.at(n,(cm,kk),1); cnt=np.bincount(co,minlength=len(U))[:,None]
    fr=[k for k in range(8) if N[k] not in fix]; base=(START if x0 is None else x0).copy(); 
    for k,v in fix.items(): base[N.index(k)]=v
    A=pd.DataFrame(dict(F=o.F.values,seen=o.seen.values))
    def P(t): p=probs(t,A); q=np.column_stack([np.bincount(co,weights=p[:,c],minlength=len(U)) for c in range(4)])/cnt; return np.clip(q,1e-4,1)
    def L(x):
        t=base.copy(); t[fr]=x; pen=1e4*np.sum(np.maximum(0,LO-t)+np.maximum(0,t-HI)); return -(n*np.log(P(np.clip(t,LO,HI)))).sum()+pen
    best=min((nm(L,base[fr]+z,SC[fr]*s) for z,s in ((0,1),(np.where(np.array(fr)==0,.2,0),1.5),(np.where(np.array(fr)==1,.3,0),-1))),key=lambda q:q[1]); x,v=nm(L,best[0],SC[fr]*.4); t=base.copy(); t[fr]=x; e=np.full(8,np.nan)
    if err:
        h=SC[fr]*.15; K=len(fr); H=np.zeros((K,K)); I=np.eye(K); free=[k for k in range(K) if LO[fr[k]]+h[k]<x[k]<HI[fr[k]]-h[k]]
        for a in free:
            for b in free: H[a,b]=(L(x+h*I[a]+h*I[b])-L(x+h*I[a]-h*I[b])-L(x-h*I[a]+h*I[b])+L(x-h*I[a]-h*I[b]))/(4*h[a]*h[b])
        W=H[np.ix_(free,free)]; w,Q=np.linalg.eigh(W); V=(Q/np.maximum(w,1e-2))@Q.T; 
        for a,s in zip(free,np.sqrt(np.maximum(np.diag(V),0))): e[fr[a]]=s
    q=P(t); sat=n/np.maximum(n.sum(1,keepdims=True),1); mis=2*(n*np.log(np.maximum(sat,1e-9)/q)).sum(); return dict(t=t,e=e,mis=mis,df=int(3*len(U)-len(fr)),n=n,q=q,U=U,edges=edges)
def say(l,r): print('  %-40s '%l+'  '.join('%s %.2f (%s)'%(a,b,'%.2f'%c if c==c else '-') for a,b,c in zip(N,r['t'],r['e']))+' | misfit %.0f of %d, plays %d'%(r['mis'],r['df'],r['n'].sum()),flush=True)
def draw(o,t,r):
    p=probs(np.asarray(t,float),o).cumsum(1); return (r.random(len(o))[:,None]>p[:,:3]).sum(1)
