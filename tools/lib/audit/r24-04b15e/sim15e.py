# 4b15d's arithmetic (sim15d.py: g7's own swings, one collision, rule8's direction, the lines) with the miss drawn as MLB's: square to the closing path, a middle by type, one spread, cut at the edge; the chance in play one curve of the miss. state.md 511.
#   SCR=../fo RULE=rule8.json python3 sim15e.py show FIT.json|- [key=value ..]   |  fit OUT.json [START.json|-] [key=value ..: held]
import sys,os,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-04b15d',H+'/../r24-04b15c']; from sim15d import *; import sim15d as D15
SB=json.load(open(H+'/../r24arch/out/missz.json')); KE=np.append(-9,np.append(np.arange(-3.5,4),9)); TW=None
def sav(c,t,y=(2025,2026)): o=np.zeros(9); [o.__setitem__(int(np.clip(r['bin']+4,0,8)),o[int(np.clip(r['bin']+4,0,8))]+r['n']) for q in y for r in SB[f'{q}|{c}|{t}']['z']]; return o
SF=np.array([sav(2,t) for t in T]); SO=np.array([sav(4,t) for t in T]); SH=(SF+SO)/(SF+SO).sum(1,keepdims=True); SI_=(SF.sum(0)/(SF+SO).sum(0))
E0=dict(D15.P0); E0.update(json.load(open(H+'/../r24-04b15d/out/fits/r0.json'))); E0.update(c1=.3653,sb=1.7,md=[1.8,.5,.8,.2,.5,-.5,0,-.3],over=0.,ls=[0]*8,lk=1.,b0=.2,bw=1.6,bp4=4.,ct=1.,blur=.2,tie=0.)
def pz(v,p):   # the miss, inches, + under
    t=v['t']; m=np.array(p['md'])[t]-p['c1']*(v['mean']+.68*(t==5)*(v['z']-2.4)-MB(v)[t])-p['tie']*p['asd']*v['za']; a,b=cdf((-v['rad']-v['mean'])/v['sd']),cdf((v['rad']-v['mean'])/v['sd']); q=1-np.clip((cdf((v['raw']-v['mean'])/v['sd'])-a)/np.maximum(b-a,1e-9),0,1); s=p['sb']; R_=p['rr']; A,B=cdf((-R_-m)/s),cdf((R_-m)/s); return np.clip(m+s*inv(A+q*(B-A)),-.9995*R_,.9995*R_)
def MB(v):
    if 'mb' not in v: v['mb']=np.bincount(v['t'],v['mean']+.68*(v['t']==5)*(v['z']-2.4),8)/np.bincount(v['t'],minlength=8)
    return v['mb']
def closing(vb,va,g,p): g,p=np.radians(g),np.radians(p); return np.arctan2(vb*np.sin(g)+va*np.sin(p),vb*np.cos(g)+va*np.cos(p))
def chance(b,p,v): return p['ct']/(1+(abs(b+p['hv']*(v['vb']/.915-88)/10*0-p['b0'])/p['bw'])**p['bp4'])
def play(v,p,R):
    t=v['t']; n=len(t); dep=v['dep']-p['d0']-np.array(p['dz'])[t]*np.clip(v['z']-2.4,-1.2,1.2); b=pz(v,p); at=p['at']+p['per']*(dep-30)+p['hz']*(v['z']-2.55)+p['own']*v['own']+p['asd']*v['za']; dn=DN[t]-1.1*(v['z']-2.4); f0=closing(v['vb'],v['va'],dn,at); h=lambda th:hit(th,v['vb'],v['va'],dn,at,1.25*RIDE[t],E0=.2242,ES=p['ES'],MU=p['fr'])
    L,e,_=h(np.arcsin(b/p['rr'])+f0); L=np.where((b<0)&(L>90),L-360,L); L=np.where((b>0)&(L<-90),L+360,L); _,e0,_=h(f0)
    keep=1-np.minimum(.95,v['sq']*p['lk']*np.exp(np.array(p['ls'])[t])*(1-np.minimum(1,e/e0))*np.where(b<0,1+p['over'],1)); bar=1-np.minimum(.9,v['sq']*p['bl']*(abs(v['bar'])/10)**p['bp']*np.where(v['bar']>0,p['jam'],1)); ev=v['top']*p['tl']*keep*bar*v['loc']+v['nev']; la=np.clip(L,-89,89); u=L-at
    w=np.clip(u,-70,70); bd=p['bper']*(dep-p['bat0'])+p['binn']*v['ins']+.2; B=np.clip(R['B0']+R['B1']*w,.5,2.6); s=(R['s0']+R['sl']*w*w/1000)*(1+R['kk']*np.clip(1-ev/e,0,.7)**2); tz=np.radians(np.clip(R['tilt'][0]-R['tilt'][1]*(v['z']-2.25),15,45)) if 'tilt' in R else 0; s=np.hypot(s,np.radians(R['tilt'][2])/np.cos(tz)**2*w) if 'tilt' in R else s; out=R['A']+(R['gl'] if 'tilt' not in R else -np.tan(tz))*w-R['gq']*w*abs(w)/1000+B*bd+R['inn']*v['ins']+1.94*v['path']+np.hypot(B*p['bsd'],s)*v['zd']
    i=np.digitize(la,LA); lf=np.zeros(n); end=out.copy()
    for j,o in enumerate(BM): k=i==j; lf[k]=np.interp(out[k],o['mid'],o['g'],left=0,right=0); end[k]=out[k]+np.polyval(o['B'],np.clip(out[k],-60,60))*(j<len(BM)-1)
    back=abs(L)>=90; ch=chance(b,p,v); f=np.where(back,0.,lf*ch); el=np.where(abs(L)>90,np.sign(L)*(180-np.minimum(180,abs(L))),la); return dict(la=la,el=el,ev=ev,x=b/2.7,b=b,rel=u,fair=f,back=back,line=1-lf,ch=ch,at=at,pull=end,out=out,bd=bd,dep=dep,t=t,z=v['z'],k=v['k'],kept=ev/e)
def bh(o,w=None,m=None): b=o['b']+o.get('nb',0); w=np.ones(len(b)) if w is None else w; m=slice(None) if m is None else m; return np.histogram(b[m],KE,weights=w[m])[0]
def missrows(o,p):
    o['nb']=p['blur']*np.random.default_rng(8).standard_normal(len(o['b'])); K=np.arange(-4,5); P=lambda n,x:print('  %-14s'%n,' '.join('%5.1f'%y for y in x)); tw=(SF+SO).sum(1); tw=tw/tw.sum(); cnt=np.bincount(o['t'],minlength=8); q=np.array([bh(o,None,o['t']==i)/cnt[i] for i in range(8)]); print('the miss, -3 to 3 in, all balls hit (types weighted by MLB\'s hit balls)'); P('MLB',100*(tw@SH)[1:8]); P('ours',100*(tw@q)[1:8]); ip=np.array([bh(o,o['fair'],o['t']==i)/cnt[i] for i in range(8)]); P('in play, MLB',100*((tw@(SF/(SF+SO).sum(1,keepdims=True)))/(tw@SH))[1:8]); P('in play, ours',100*((tw@ip)/(tw@q))[1:8]); ln=np.array([bh(o,(1-o['line'])*~o['back'],o['t']==i)/cnt[i] for i in range(8)]); P('lines alone',100*((tw@ln)/np.maximum(tw@q,1e-9))[1:8])
    mm=lambda h:((h*K).sum(1),np.sqrt((h*K*K).sum(1)-(h*K).sum(1)**2)); a,b=mm(SH),mm(q); print('  by type, middle MLB/ours, spread MLB/ours:',' '.join('%s %.2f/%.2f %.2f/%.2f'%(t,a[0][i],b[0][i],a[1][i],b[1][i]) for i,t in enumerate(T)))
def solve(v,p,R,s1=True,n=8):   # type middles, and the one spread, onto Savant's
    K=np.arange(-4,5); tw=(SF+SO).sum(1)/(SF+SO).sum(); tm=(SH*K).sum(1); cnt=np.bincount(v['t'],minlength=8); nb=p['blur']*np.random.default_rng(8).standard_normal(len(v['t'])); p['md']=list(p['md'])
    for j in range(n):
        b=pz(v,p)+nb; q=np.array([np.histogram(b[v['t']==i],KE)[0]/cnt[i] for i in range(8)]); m=(q*K).sum(1); p['md']=[float(x+1.5*(a-c)) for x,a,c in zip(p['md'],tm,m)]
        if s1: V=lambda h:(tw*((h*K*K).sum(1)-(h*K).sum(1)**2)).sum()**.5; p['sb']=float(p['sb']*(1+1.5*(V(SH)/V(q)-1)))
    p['md']=[round(x,3) for x in p['md']]; p['sb']=round(p['sb'],4); return p
def bands(o):   # launch of every ball hit, 10 degrees at a time; MLB's from those with a launch
    f=S+'/m/bands15e.pkl'
    if not os.path.exists(f): y=pd.read_pickle(S+'/m/sw.pkl'); y=y[y.whiff!=1]; i=y.launch_angle.notna(); g=y.inplay==1; pd.to_pickle((np.histogram(y.launch_angle[i],LE)[0]/len(y),np.histogram(y.launch_angle[i&g],LE)[0]/g.sum(),1-i.mean()),f)
    a,b,m=pd.read_pickle(f); return a,b,m,np.histogram(np.clip(o['el'],-90,90),LE)[0]/len(o['el']),np.histogram(o['la'],LE,weights=o['fair'])[0]/o['fair'].sum()
def tellhr(o): h,d,g=lines(o); w=o['fair']; la=o['la']; return h,d,100*(w*((la>=20)&(la<40))).sum()/w.sum()
def short(o):
    a,b,m,q,r=bands(o); P=lambda n,x:print('  %-20s'%n,' '.join('%5.1f'%(100*y) for y in x)); print('launch from           ',' '.join('%5d'%x for x in LE[:-1]),'| hit balls with no launch, MLB %.1f %%'%(100*m)); P('all hit, MLB',a); P('all hit, ours',q); P('fair, MLB',b); P('fair, ours',r); h,d,s=tellhr(o); print('fouls, %% of hit: ours %.1f, MLB %.1f'%(100*(1-o['fair'].mean()),100*SO.sum()/(SF+SO).sum())); print('HOMERS TOLD %.2f (4.35), doubles %.2f, balls at 20 to 40 %.1f (25), 50+ of fair %.2f'%(h,d,s,100*(o['fair']*(o['la']>=50)).sum()/o['fair'].sum()))
def cost(o,M):
    c=D15.C.score({**o,'la':np.where(o['fair']>0,o['la'],o['el'])},M)['cost']; a,b=ocurves(o),curves(); return c+HW*((a[0]-b[0])**2).sum()*1e4+EW*((a[2]-b[2])**2*b[0]).sum()+EW*((a[3]-b[3])**2*b[0]).sum()*1e4*.1+QW*(D15.C.score(o,M)['eq'][5:]**2).sum()+PC*1e4*pcurve(o)+LW*(100*(1-o['fair'].mean())-FL)**2+PW2*(100*(o['fair']*(o['la']>=50)).sum()/o['fair'].sum()-F5)**2
LW=float(os.environ.get('LW',0)); FL=float(os.environ.get('FL',53.3)); PW2=float(os.environ.get("PW2",0)); F5=float(os.environ.get("F5",8.25))   # step 5: the level of fouls (all balls not fair, caught ones too), and fair balls at 50+
PC=float(os.environ.get('PC',.6))
def pcurve(o): q,f=bh(o),bh(o,o['fair']); w=(SF+SO).sum(0); w=w/w.sum(); return (w*(f/np.maximum(q,1)-SI_)**2)[1:8].sum()
if __name__=='__main__':
    R=json.load(open(os.environ['RULE'])); c=C.rows(); M=C.mlb(); p=dict(E0); held={k:float(x) for k,_,x in(a.partition('=') for a in sys.argv[3:] if '=' in a)}; st=[a for a in sys.argv[3:] if '=' not in a and a!='-']; src=sys.argv[2] if sys.argv[1]=='show' else (st[0] if st else '-')
    if src!='-': p.update(json.load(open(src)))
    p.update(held)
    if sys.argv[1]=='show':
        v=prep(c)
        if src=='-': solve(v,p,R)
        o=play(v,p,R); missrows(o,p); short(o); print({k:p[k] for k in('md','sb')}); 'all' in os.environ and show(o,M); sys.exit()
    F=[k for k in os.environ.get('F','bl bp tl b0 bw bp4 ct asd over lk').split() if k not in held]; ST=dict(bl=.03,bp=.3,tl=.01,b0=.2,bw=.3,bp4=1,ct=-.05,asd=.8,over=.4,lk=.15,c1=.1,tie=.04); v=prep(c.iloc[:20000]); LS='ls' in os.environ
    def f(y):
        q={**p,**dict(zip(F,y))}
        if not .3<q['bw']<6 or not 1<q['bp4']<20 or not .5<q['ct']<=1.0001 or q['asd']<2 or q['over']<-.5: return 1e9
        return cost(play(v,q,R),M)
    for r in range(3):
        solve(v,p,R,n=5); y,b=C.nm(f,[p[k] for k in F],[ST[k]*(1 if r==0 else .4) for k in F],[90,60,60][r]); p.update({k:round(float(a),4) for k,a in zip(F,y)})
        if LS:
            for _ in range(4): g=C.exgap(play(v,p,R),M); p['ls']=[round(float(np.clip(q+.06*b_,-1.5,1.5)),3) for q,b_ in zip(p['ls'],g)]
    v=prep(c); solve(v,p,R); json.dump(p,open(sys.argv[2],'w'),indent=0); print('cost %.1f'%b,{k:p[k] for k in F+['md','sb','c1','ls']}); o=play(v,p,R); missrows(o,p); short(o); show(o,M)
