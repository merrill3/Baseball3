# The whole rule by arithmetic on g7's own swings (sim15c.py's rows and collision): where the bat meets the ball, the collision with friction, the bat's direction from depth, one direction rule, and a foul only when a ball goes back or crosses a line.
#   SCR=.. RULE=leave.json python3 sim15d.py fit OUT.json [key=value ..: held]  |  show IN.json [key=value ..]     needs bendmap.py, unbend.py
import sys,os,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-04b15c']; import sim15c as C; from coll import hit
S=os.environ['SCR']; cdf,inv,DN,RIDE,T,wq=C.cdf,C.inv,C.DN,C.RIDE,C.T,C.wq; BM=pd.read_pickle(S+'/m/bend.pkl'); LA=[m['b'] for m in BM][:-1]; Q=[10,25,50,75,90]; LBD=[-91,-40,-20,-10,0,10,25,40,60]
P0={**C.P0,**dict(sk=0,bow=0,bowat=30,over=0,mu=.6,fu=.2,w=.15,hv=.1,ES=.00091,fr=.3,xb=1.,per=.806,bper=1.15,bat0=28.8,bsd=6.0,binn=3.1,c0=.96,c1=.48,s=1.2,bl=.17,bp=1.57,tl=.995,ch=0,jam=1.35)}
def d0p(p): f=json.load(open(H+'/../r24-04b15c/arms/d0.json')); h=f['SWING.hit']; B=f['SWING.near']['by']; p.update({k:h[k] for k in('c0','c1','s')}); p['ct']=[B['aim'][t] for t in T]; p['ls']=[B['loss'][t] for t in T]; return p
def prep(c): v=C.prep(c); g=np.random.default_rng(9); v['zd']=g.normal(0,1,len(c)); v['u1']=g.random(len(c)); tm=c.tm.values; v['bar']=v['bar']-.0715*tm+.0715*np.where(tm<0,-np.maximum(0,-tm-22.6),tm); return v
def play(v,p,R):
    t=v['t']; n=len(t); dep=v['dep']-p['d0']-np.array(p['dz'])[t]*np.clip(v['z']-2.4,-1.2,1.2); mean=v['mean']+p['cu']*.68*(t==5)*(v['z']-2.4)+np.array(p['ct'])[t]; a,b=cdf((-v['rad']-v['mean'])/v['sd']),cdf((v['rad']-v['mean'])/v['sd']); q=np.clip((cdf((v['raw']-v['mean'])/v['sd'])-a)/np.maximum(b-a,1e-9),0,1); m=-p['c0']+p['c1']*mean+p['bow']*(np.clip(dep-p['bowat'],0,34)**2-330)/100; xm=p['rr']; A,Bb=cdf((-xm-m)/p['s']),cdf((xm-m)/p['s']); zz=inv(A+q*(Bb-A)); x=np.clip(-(m+p['s']*zz*np.where(zz>0,1+p['sk'],1))/xm,-.999,.999)
    at=p['at']+p['per']*(dep-30)+p['hz']*(v['z']-2.55)+p['own']*v['own']+p['asd']*v['za']; h=lambda X:hit(np.arcsin(X),v['vb'],v['va'],DN[t],at,1.25*RIDE[t],E0=.2242,ES=p['ES'],MU=p['fr']); L,e,_=h(x); L=np.where((x<0)&(L>90),L-360,L); L=np.where((x>0)&(L<-90),L+360,L); _,e0,_=h(np.zeros(n))
    keep=1-np.minimum(.95,v['sq']*p['lk']*np.exp(np.array(p['ls'])[t])*(1-np.minimum(1,e/e0))*np.where(x<0,1+p['over'],1)); bar=1-np.minimum(.9,v['sq']*p['bl']*(abs(v['bar'])/10)**p['bp']*np.where(v['bar']>0,p['jam'],1)); ev=v['top']*p['tl']*keep*bar*v['loc']+v['nev']; la=np.clip(L,-89,89); u=L-at
    w=np.clip(u,-70,70); bd=p['bper']*(dep-p['bat0'])+p['binn']*v['ins']+.2; B=np.clip(R['B0']+R['B1']*w,.5,2.6); s=(R['s0']+R['sl']*w*w/1000)*(1+R['kk']*np.clip(1-ev/e,0,.7)**2); out=R['A']+R['gl']*w-R['gq']*w*abs(w)/1000+B*bd+R['inn']*v['ins']+1.94*v['path']+np.hypot(B*p['bsd'],s)*v['zd']
    i=np.digitize(la,LA); lf=np.zeros(n); end=out.copy()
    for j,o in enumerate(BM): k=i==j; lf[k]=np.interp(out[k],o['mid'],o['g'],left=0,right=0); end[k]=out[k]+np.polyval(o['B'],np.clip(out[k],-60,60))*(j<len(BM)-1)
    back=(abs(L)>=90)|(x>p['xb']); X_=x+p['hv']*(v['vb']/.915-88)/10; ch=p['fu']+(1-p['fu'])/(1+np.exp((X_-p['mu'])/p['w'])); f=np.where(back,0.,lf*ch); el=np.where(abs(L)>90,np.sign(L)*(180-abs(L)),la); return dict(la=la,el=el,ev=ev,x=x,rel=u,fair=f,back=back,line=1-lf,ch=ch,at=at,pull=end,out=out,bd=bd,dep=dep,t=t,z=v['z'],k=v['k'],kept=ev/e)
def mdir():
    f=S+'/m/mdir.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    d=pd.read_pickle(S+'/m/dir15d.pkl'); a=d[d.fair]; la=a.launch_angle.values; r=dict(Q=np.array([np.percentile(a.pull[(la>=u)&(la<v)],Q) for u,v in zip(LBD,LBD[1:])]),n=np.histogram(la,LBD)[0]); h=a[(a.launch_speed>=95)&(la>=20)&(la<40)]; r['p15']=100*(h.pull>=15).mean(); r['o15']=100*(h.pull<=-15).mean(); g=a[(la<10)]; r['gb']=np.array([np.percentile(g.pull[(g.launch_speed>=u)&(g.launch_speed<v)],Q) for u,v in((0,60),(60,75),(75,85),(85,95),(95,130))]); y=pd.read_pickle(S+'/m/sw.pkl'); y=y[(y.foul==1)&y.launch_angle.notna()]; r['fe']=np.histogram(y.launch_angle,[-90,-30,0,15,30,45,60,91])[0]/len(y); r['bd']=[(d.a[d.t==t].std(),d.a[d.t==t].mean()) for t in T]; pd.to_pickle(r,f); return r
def table():   # chance of a homer, a double, any hit by exit speed, launch and direction, from our own balls (the fielders as they are)
    f=S+'/m/hits.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    b=np.concatenate([np.fromfile(f'{S}/pit/{a}.bip','<f4').reshape(-1,17) for a in('d0-901','d0-902','g7-901','g7-902')]); c=b[:,5].astype(int)-7; k=ix(b[:,0],b[:,1],b[:,3]); N=np.bincount(k,minlength=60000); r=[np.bincount(k,m,60000) for m in(c==4,c==2,(c>=1)&(c<4))]; pd.to_pickle((N,r),f); return N,r
def ix(ev,la,p): return (np.clip((ev-50)//4,0,17).astype(int)*37+np.clip((la+20)//3,0,36).astype(int))*21+np.clip((p+52.5)//5,0,20).astype(int)
def lines(o):   # homers, doubles, hits on grounders for each 100 balls in play
    N,r=table(); k=ix(o['ev'],o['la'],o['pull']); w=o['fair']; g=o['la']<10; at=lambda R,m:(w*m*np.where(N[k]>0,R[k]/np.maximum(N[k],1),0)).sum()/(w*m).sum(); return 100*at(r[0],1),100*at(r[1],1),at(r[2],g)
def dgap(o):
    D=mdir(); la=o['la']; q=np.array([wq(o['pull'][m],o['fair'][m]+1e-9,Q) for a,b in zip(LBD,LBD[1:]) for m in[(la>=a)&(la<b)]]); h=(o['ev']>=95)&(la>=20)&(la<40); p=lambda m:100*(o['fair']*h*m).sum()/(o['fair']*h).sum(); return q,abs(q-D['Q']).mean(),p(o['pull']>=15),p(o['pull']<=-15)
def fe(o): w=1-o['fair']; h=np.histogram(o['el'],[-90,-30,0,15,30,45,60,91],weights=w)[0]; return h/h.sum()
def curves():   # MLB, whole: launch of balls in play, the share of hit balls in play, exit speed and 95+ by launch, 10 degrees at a time (fouls without a launch counted in by 1.136)
    f=S+'/m/curves.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    y=pd.read_pickle(S+'/m/sw.pkl'); y=y[y.launch_angle.notna()&y.launch_speed.notna()&(y.whiff!=1)]; i=y.inplay.values==1; k=np.digitize(y.launch_angle,LE)-1; n=np.bincount(k[i],minlength=12); u=np.bincount(k[~i],minlength=12); e=np.bincount(k[i],y.launch_speed[i],12)/n; h=np.bincount(k[i],y.launch_speed[i]>=95,12)/n; pd.to_pickle((n/n.sum(),n/(n+1.136*u),e,h),f); return n/n.sum(),n/(n+1.136*u),e,h
LE=[-91,-40,-20,-10,0,10,20,30,40,50,60,70,91]
def ocurves(o):
    w=o['fair']; k=np.digitize(o['la'],LE)-1; ke=np.digitize(np.clip(o['el'],-90,90),LE)-1; n=np.bincount(k,w,12); u=np.bincount(ke,1-w,12); return n/n.sum(),n/(n+u),np.bincount(k,w*o['ev'],12)/n,np.bincount(k,w*(o['ev']>=95),12)/n
DE=[0,18,22,26,30,34,38,42,70]
def dcurve():
    f=S+'/m/dcurve.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    d=pd.read_pickle(S+'/m/dir15d.pkl'); d=d[d.fair&d.front.between(0,69)]; k=np.digitize(d.front,DE)-1; n=np.bincount(k,minlength=8); r=(n/n.sum(),np.bincount(k,d.launch_angle,8)/n); pd.to_pickle(r,f); return r
UE=[16,22,26,30,34,38,44]
def ucurve():   # launch less the bat's angle by depth, every ball hit
    f=S+'/m/ucurve.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    d=pd.read_pickle(S+'/m/dir15d.pkl'); d=d[np.isfinite(d.front)]; k=np.digitize(d.front,UE); n=np.bincount(k,minlength=8); r=(n/n.sum(),np.bincount(k,d.u,8)/n); pd.to_pickle(r,f); return r
def oucurve(o): k=np.digitize(o['dep'],UE); return np.bincount(k,o['el']-o['at'],8)/np.bincount(k,minlength=8)
def odcurve(o): k=np.clip(np.digitize(o['dep'],DE)-1,0,7); n=np.bincount(k,o['fair'],8); return n/n.sum(),np.bincount(k,o['fair']*o['la'],8)/n
def ccost(o): a,b=ocurves(o),curves(); return UW*(ucurve()[0]*(oucurve(o)-ucurve()[1])**2).sum()+DW*(dcurve()[0]*(odcurve(o)[1]-dcurve()[1])**2).sum()+HW*((a[0]-b[0])**2).sum()*1e4+PW*(((a[1]-b[1])**2)[:8]*b[0][:8]).sum()*1e4+EW*((a[2]-b[2])**2*b[0]).sum()+EW*((a[3]-b[3])**2*b[0]).sum()*1e4*.1
UW,HW,PW,EW,DW,QW=(float(os.environ.get(k,d)) for k,d in(('UW',3),('HW',4),('PW',.5),('EW',8),('DW',3),('QW',10)))
def show(o,M):
    C.show({**o,'la':np.where(o['fair']>0,o['la'],o['el'])},M); q,g,a,b=dgap(o); D=mdir(); w=o['fair']; z='/'.join; print('direction of fair balls by launch, gap %.2f:'%g,' | '.join(z('%.0f'%v for v in x)+' '+z('%.0f'%v for v in y) for x,y in zip(D['Q'],q))); print('95+ at 20 to 40, pulled 15+ %.1f (MLB %.1f), other %.1f (%.1f)'%(a,D['p15'],b,D['o15'])); g=o['la']<10
    print('grounders by exit speed:',' | '.join(z('%.0f'%v for v in x)+' '+z('%.0f'%v for v in wq(o['pull'][m],w[m]+1e-9,Q)) for x,(u,v) in zip(D['gb'],((0,60),(60,75),(75,85),(85,95),(95,130))) for m in[g&(o['ev']>=u)&(o['ev']<v)])); print('fouls by height off the ground -90 -30 0 15 30 45 60 90: MLB',(100*D['fe']).round(1),'ours',(100*fe(o)).round(1),'| gone back, % of balls hit',round(100*o['back'].mean(),1),'| past a line',round(100*(o['line']*~o['back']).mean(),1)); print('bat direction, spread and mean by type, MLB then ours',' '.join('%s %.1f %.1f / %.1f %.1f'%(t,*D['bd'][i],np.hypot(o['bd'][o['t']==i].std(),6.0),o['bd'][o['t']==i].mean()) for i,t in enumerate(T))); a,b=curves(),ocurves(o); [print('  %-26s'%n,' '.join('%5.1f'%(x*q) for x in a[i]),'\n  %-26s'%'   ours',' '.join('%5.1f'%(x*q) for x in b[i])) for i,(n,q) in enumerate((('in play at -91-40-20-10..70',100),('in play, % of hit',100),('exit speed',1),('95+, %',100)))]; print('  launch by depth 0-18-22-..42  ',' '.join('%5.1f'%x for x in dcurve()[1]),'\n     ours                        ',' '.join('%5.1f'%x for x in odcurve(o)[1])); print('  launch less bat by depth      ',' '.join('%5.1f'%x for x in ucurve()[1]),'\n     ours                        ',' '.join('%5.1f'%x for x in oucurve(o))); print('gone by the chance',round(100*(1-o['ch'])[abs(o['rel'])<900].mean(),1)); print('for 100 balls in play: homers %.2f, doubles %.2f; hits on grounders %.4f'%lines(o),'| balls in play, % of hit',round(100*w.mean(),2))
if __name__=='__main__':
    R=json.load(open(os.environ['RULE'])); c=C.rows(); M=C.mlb(); p=d0p(dict(P0)); held={}
    for a in sys.argv[3:]: k,_,b=a.partition('='); held[k]=float(b)
    if sys.argv[1]=='show':
        if os.path.exists(sys.argv[2]): p.update(json.load(open(sys.argv[2])))
        p.update(held); o=play(prep(c),p,R); show(o,M); 'spread' in os.environ and C.spread(o,M); sys.exit()
    FE=float(os.environ.get('FE',.3)); p.update(json.load(open(os.environ['START']))) if 'START' in os.environ else 0; p.update(held); F=[k for k in('c0','c1','s','bl','bp','tl','xb','mu','fu','w','hv','asd','lk','bow','over','bowat','sk') if k not in held]; st=dict(c0=.2,c1=.1,s=.2,bl=.03,bp=.3,tl=.01,xb=-.06,mu=.1,fu=.08,w=.04,hv=.05,asd=-.8,lk=.15,bow=.03,over=.4,bowat=3,sk=.3); v=prep(c.iloc[:20000]); X=mdir()['fe']
    def f(y):
        q={**p,**dict(zip(F,y))}
        if q['s']<.2 or not .4<q['xb']<=1.0001 or q['w']<.03 or q['asd']<2 or not 0<=q['fu']<1: return 1e9
        o=play(v,q,R); return C.score({**o,'la':np.where(o['fair']>0,o['la'],o['el'])},M)['cost']+FE*1e4*((fe(o)-X)**2).sum()+ccost(o)+QW*(C.score(o,M)['eq'][5:]**2).sum()
    for r in range(3):
        y,b=C.nm(f,[p[k] for k in F],[st[k]*(1 if r==0 else .5) for k in F],[110,70,70][r]); p.update({k:round(float(a),4) for k,a in zip(F,y)})
        for _ in range(3): o=play(v,p,R); a=C.score(o,M)['mla']; p['ct']=[round(float(q+.03*b_/p['c1']),3) for q,b_ in zip(p['ct'],a)]
        for _ in range(4): o=play(v,p,R); g=C.exgap(o,M); p['ls']=[round(float(np.clip(q+.06*b_,-1.5,1.5)),3) for q,b_ in zip(p['ls'],g)]
    json.dump(p,open(sys.argv[2],'w'),indent=0); print('cost %.1f'%b,{k:p[k] for k in F+['ct','ls']}); show(play(prep(c),p,R),M)
