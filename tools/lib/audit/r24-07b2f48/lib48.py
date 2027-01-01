# 7b2f48 (717): shared. One frame for MLB and one for each arm; every row of plan.md as (counted, out of, weight) on it. Counts only.
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/../r24-07b2f38b'); sys.path.insert(0,H_+'/../r24-07b2f40')
from lib40 import *; from lib38b import mlb38,NQ,GONE
H_=os.path.dirname(os.path.abspath(__file__))
MEN=((3,'first'),(4,'second'),(5,'third'),(6,'short')); MP=MEN+((1,'pitcher'),)
def M48():
    p=W+'f48-MLB.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb40().copy(); c=mlb38(); assert len(c)==len(m) and (c.ev==m.ev).all(); m[['ch','thrw','kind','cls','far']]=c[['ch','thrw','kind','cls','far']]; L=[]
    Q={(y,int(r['player_id'])):float(r['sprint_speed']) for y in Y for r in csv.DictReader(open(W+'sprint-%d.csv'%y,encoding='utf-8-sig')) if r['sprint_speed']}
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_year batter game_pk at_bat_number'.split()); s=d.des.fillna('').str.lower(); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.contains('bunt')&(d.home_team!='COL')]
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev8=d.launch_speed,bs=[Q.get(k,np.nan) for k in zip(d.game_year,d.batter)])))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev8==m.ev).all(); m=m.join(x)
    h=hisM(); m['k5']=-1; m.loc[h.index[~h.index.duplicated()],'k5']=h.k; m['wb']=1.; f=FD(m); m['fd']=m.index.isin(f.index); rc=CUTS(F1(m)); m['rt']=th(m,rc); m.attrs={}
    st=(m.end==3)&m.turn&(m.men==2); m['gone']=m.went&~st; m['o2']=m.out2&m.gone; m['fl']=m.gone&(m.e=='fielders_choice'); m['fp']=m.fl&(m.cls>0)&m.far; fe=m.e=='field_error'
    for p_,_n in MP: m['G%d'%p_]=(m.end==p_)&fe&(m.ch==p_)&~m.thrw.astype(bool); m['T%d'%p_]=(m.end==p_)&fe&(m.ch==p_)&m.thrw.astype(bool); m['K%d'%p_]=(m.ch==p_)&m.kind.isin([1,2])
    open(W+'cuts48.json','w').write(json.dumps(list(rc))); m.to_pickle(p); return m
def O48(arm):
    p=W+'f48-%s.pkl'%arm
    if os.path.exists(p): return pd.read_pickle(p)
    o=our40(arm).copy(); q=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.q'%(arm,s),'f4').reshape(-1,10) for s in SE]).astype(float); z=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.z'%(arm,s),'f4') for s in SE]); assert len(q)==len(o)==len(z)
    for i,n in enumerate(NQ): o[n]=q[:,i]
    u=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.p'%(arm,s),'f4').reshape(-1,20) for s in SE]); assert len(u)==len(o) and (np.abs(u[:,0]-o.ev)<1e-4).all(); o['tb1']=u[:,10]
    o['bs']=z; rc=json.load(open(W+'cuts48.json')); h=hisO(o); o['k5']=-1; o.loc[h.index,'k5']=h.k; f=FD(o); o['fd']=o.index.isin(f.index); o['rt']=th(o[[c for c in o if c!='r1']],rc)
    o['gone']=o.went; o['o2']=o.out2&o.went; o['fl']=o.went&(o.qo==0); o['fp']=o.fl&(o.e0>=3)
    for p_,_n in MP: e=(o.qm==p_)&(o.qE==1); t=(o.tb1>0)&(o.el!=1); o['G%d'%p_]=e&~t; o['T%d'%p_]=e&t; o['K%d'%p_]=(o.qe==p_)&(o.qE!=1)
    o.to_pickle(p); return o
ST=((-99,-27),(-27,-9),(-9,9),(9,27),(27,99)); LA=((-99,-10),(-10,0),(0,10)); SB=((0,26),(26,27),(27,28),(28,99)); ln_=('under -10','-10 to 0','0 up'); K5=('himself, one out','feed, one out','second first, one','second first, two','himself then second')
def rows(d):   # name, group, scale, counted, out of (0/1 arrays), by the bat or not
    R=[]; v=lambda s:np.asarray(s,bool); al=np.ones(len(d),bool); add=lambda g,n,k,x,q,w=False:R.append((g,n,k,v(x)&v(q),v(q),w)); ex=lambda q:[v(q)&v((d.ev>=a)&(d.ev<b)) for a,b in EV]
    for i,(a,b) in enumerate(EV):
        for j,(s,t) in enumerate(LA): add('A','hits, %s mph, %s'%(en[i],ln_[j]),1000,d.hit,(d.ev>=a)&(d.ev<b)&(d.la>=s)&(d.la<t),True)
    for a,b in ST: add('A','hits, %d to %d degrees'%(a,b),1000,d.hit&(d.g>=a)&(d.g<b),al,True)
    for a,b in SB: add('A','infield hits, sprint %d to %d'%(a,b),100,d.hit&d.end.between(1,6),(d.bs>=a)&(d.bs<b),True)
    for p,n in MP: add('B','hits, '+n,1000,d.hit&(d.end==p),al,True)
    F=d.fd; f4=F&d.end.between(3,6); g4=f4&d.gone
    for p,n in MEN: add('C','gone, '+n,100,d.gone,F&(d.end==p))
    for i,q in enumerate(ex(f4)): add('C','gone, the four, '+en[i],100,d.gone,q)
    for i,n in enumerate(('slow','middle','fast')): add('C','gone, the four, %s runner'%n,100,d.gone,f4&(d.rt==i))
    for p,n in MEN: add('C','out at second of gone, '+n,100,d.o2,g4&(d.end==p))
    add('C','failed of gone, the four',100,d.fl,g4); add('C','runner past second of failed',100,d.fp,g4&d.fl)
    for p,n in MEN: add('D','double plays, '+n,100,d.turn,F&(d.end==p))
    add('D','double plays, the four',100,d.turn,f4)
    for i,q in enumerate(ex(f4)): add('D','double plays, the four, '+en[i],100,d.turn,q)
    for p,n in ((4,'second'),(6,'short')): add('D','himself of gone, '+n,100,d.self,g4&(d.end==p))
    for i,n in enumerate(K5): add('D','first: '+n,100,d.k5==i,d.k5>=0)
    P=F&(d.end==1); C=F&(d.end==2)
    add('E','pitcher gone',100,d.gone,P); add('E','pitcher, out at second of gone',100,d.o2,P&d.gone); add('E','pitcher, turned of outs at second',100,d.turn,P&d.o2); add('E','pitcher, double plays',100,d.turn,P); add('E','catcher gone',100,d.gone,C); add('E','catcher, double plays',100,d.turn,C)
    for c,t in (('G','own glove'),('T','throw'),('K','words, kinds ours makes')):
        for p,n in MP: R.append(('F','%s, %s'%(t,n),100,v(d['%s%d'%(c,p)]),v(d.end==p),False))
    return R
def table(d):   # level, error, sampling, units; then each ball's pull on each row (for the correlation), a column a row
    R=rows(d); ys=d.y.values; U=sorted(set(ys)); w=d.wb.values; n=len(R); lv=np.zeros(n); er=np.zeros(n); sm=np.zeros(n); yv=np.zeros((n,len(U))); ys_=np.zeros((n,len(U))); nn=np.zeros(n); I=np.zeros((len(d),n),'f4')
    for i,(g,nm_,k,x,q,bw) in enumerate(R):
        ww=w if bw else np.ones(len(d)); N=(ww*q).sum(); p=(ww*x).sum()/N; ne=N*N/(ww**2*q).sum(); v=[]
        for j,y in enumerate(U): a=ys==y; Nj=(ww*q*a).sum(); pj=(ww*x*a).sum()/Nj; v.append(pj); nj=Nj**2/(ww**2*q*a).sum(); ys_[i,j]=k*np.sqrt(max(pj*(1-pj),1e-4)/nj)
        lv[i]=k*p; sm[i]=k*np.sqrt(max(p*(1-p),1e-4)/ne); er[i]=k*se(p,ne,v); yv[i]=k*np.array(v); nn[i]=q.sum(); I[:,i]=k*ww*(x*1.-p*q)/N
    return dict(g=np.array([r[0] for r in R]),n=[r[1] for r in R],lv=lv,er=er,sm=sm,yv=yv,ys=ys_,N=nn,cov=(I.T.astype(float)@I))
def T48(a):
    p=W+'t48-%s.pkl'%a
    if os.path.exists(p): return pd.read_pickle(p)
    t=table(M48() if a=='MLB' else O48(a)); pd.to_pickle(t,p); return t
