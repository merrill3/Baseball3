# The contact rule by arithmetic on h2's own swings (.s9 .s12 .s14 .s16), with the place along the bat (SWING.along) in; beside MLB's fair balls by pitch kind and depth.
#   SCR=.. python3 sim23.py old | show FIT.json|- [key=value ..] | fit OUT.json START.json|- [key=value ..: held]        needs sw23.pkl, tables.py's bend.pkl and hits.pkl for the arm, out/missz.json
import sys,os,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); S=os.environ['SCR']; sys.path[:0]=[H+'/../r24-04b15c']; from coll import hit; from scipy.special import ndtr as cdf, ndtri as inv
T='FF SI FC SL ST CU CH FS'.split(); KI=np.array([0,0,0,1,1,1,2,2]); KN=['fast','breaking','slow']; RIDE=np.array([15.8,8,7.2,1.4,.2,-9.3,5.2,3]); DN=np.array([4.9,5.8,6.1,7.3,7.4,9.2,7.0,7.2])
DM=dict(tm=[-76,-29,-23,-19,-15,-12,-10,-7,-5,-3,-1,2,4,6,9,12,15,19,24,31,78],depth=[71.59,43.08,40.09,38.12,36.58,35.25,34.04,32.95,31.92,30.92,29.94,28.96,27.98,26.97,25.92,24.77,23.51,22.05,20.2,17.43,-5])
BM=pd.read_pickle(S+'/fo/m/bend.pkl'); LA=[m['b'] for m in BM][:-1]; ARM=json.load(open(H+'/../r24-04jb4/arms/h2.json')); HH=ARM['SWING.hit']; ND=ARM['SWING.near']['by']; PO=[0,.2,.4,.6,.8,.9,1]; QL=[10,25,50,75,90]
SB=json.load(open(H+'/../r24arch/out/missz.json')); KE=np.append(-9,np.append(np.arange(-3.5,4),9)); K9=np.arange(-4,5)
def sav(c,t): o=np.zeros(9); [o.__setitem__(int(np.clip(r['bin']+4,0,8)),o[int(np.clip(r['bin']+4,0,8))]+r['n']) for q in(2025,2026) for r in SB[f'{q}|{c}|{t}']['z']]; return o
SF=np.array([sav(2,t) for t in T]); SO=np.array([sav(4,t) for t in T]); SH=(SF+SO)/(SF+SO).sum(1,keepdims=True) if 0 else (SF+SO)/(SF+SO).sum(1)[:,None]
def rows(arm='h2',seeds=(901,902)):
    L=[]
    for s in seeds:
        p=f'{S}/pit16/{arm}-{s}'; a=np.fromfile(p+'.s9','<f4').reshape(-1,18); w=np.fromfile(p+'.s12','<f4').reshape(-1,24); q=np.fromfile(p+'.s14','<f4').reshape(-1,5); c=np.fromfile(p+'.s16','<f4').reshape(-1,8); i=c[:,0].astype(int); a,w,q=a[i],w[i],q[i]
        L.append(pd.DataFrame(dict(t=a[:,0].astype(int),k=a[:,1].astype(int),mean=a[:,2],raw=a[:,14],rad=a[:,11],sd=q[:,4]*a[:,8]*a[:,9],vb=a[:,13]*.915,z=a[:,17],bat=w[:,2],top=w[:,3],sq=w[:,5],ins=w[:,6],nbar=w[:,7],tm=w[:,8],kOff=w[:,10],kBar=w[:,11],kT=w[:,12],kL=w[:,13]*w[:,14],nev=w[:,15],ev0=w[:,16],path=w[:,19],foul=c[:,1],xh=c[:,2],la0=c[:,3],at=c[:,4],dh=c[:,6],hard=a[:,8]),dtype=float))
    d=pd.concat(L,ignore_index=True); d['t']=d.t.astype(int); d['dep']=np.interp(d.tm,DM['tm'],DM['depth']); return d
def prep(d,seed=7):
    v={k:d[k].values for k in d}; n=len(d); g=np.random.default_rng(seed); v['za'],v['zd'],v['zv']=g.normal(0,1,n),g.normal(0,1,n),g.normal(0,1,n); v['vb'],v['bat']=v['vb'],v['bat']; v['aim0']=np.array([ND['aim'][t] for t in T])[v['t']]; v['dn']=DN[v['t']]-1.1*(v['z']-2.4); v['sp']=1.25*RIDE[v['t']]
    b=v['xh']*2.7; m0=HH['c1']*(v['mean']+v['aim0']); s=HH['s']; zz=(-b-m0)/s; A,B=cdf((-2.7-m0)/s),cdf((2.7-m0)/s); v['q']=np.clip((cdf(zz)-A)/(B-A),1e-6,1-1e-6); v['mb']=(np.bincount(v['t'],v['mean'],8)/np.bincount(v['t'],minlength=8))[v['t']]; v['top']=v['top']/HH['top']
    p,q_=np.radians(v['dn']),np.radians(v['at']); v['f0']=np.arctan2(v['vb']*np.sin(p)+v['bat']*np.sin(q_),v['vb']*np.cos(p)+v['bat']*np.cos(q_)); v['e0']=hit(v['f0'],v['vb'],v['bat'],v['dn'],v['at'],v['sp'],E0=.2242,ES=.00091,MU=.3)[1]; return v
P0=dict(md=[-(HH['c1']*ND['aim'][t]) for t in T],c1=HH['c1'],s=HH['s'],top=HH['top'],off=HH['off'],lose=HH['edge']['lose'],eo=HH['edge']['over'],ep=HH['edge']['pow'],em=HH['edge']['most'],b0=HH['keep'][0],bw=HH['keep'][1],bp=HH['keep'][2],
 at=36.3,per=.753,foot=9.71,up=.63,sd=4.5,hp=.081,hf=36.4,hw=1.82,es=.237,ea=48.66,ew=3.0,sf=43,sh=0.,wd=0.,rise=0.,atk=0.,A=ARM['SWING.dir']['A'],dper=1.15,dsd=6.07,wide=4.32,soft=12.3,foot2=3.1,inn=7.7,evn=.5,old=0,hard=0.,q=0.,dk=1.,mw=.12,sk=1.,tn=0.,to=12.,gv=0.,gs=0.,tz=33.2,di=0.,dz=1.,bs=6.,fall=0.,ff=44.)
def play(v,p):
    t=v['t']; n=len(t); dep=30+(v['dep']-30)*p['dk']*(86*.915/v['vb'])**p['q']+(p['di']*v['ins'] if not p['old'] else 0); mv=dep-v['dep']; dep=dep-(np.array(HH['deep'])[t]*p['dz']*np.clip(v['z']-2.4,-1.2,1.2) if not p['old'] else 0); mv=mv-(p['dz']-1)*np.array(HH['deep'])[t]*np.clip(v['z']-2.4,-1.2,1.2) if not p['old'] else mv; a=p['at']+p['per']*(dep-30)-p['foot']*v['ins']-p['up']*(v['z']-2.4)+p['sd']*v['za']*np.maximum(.5,1+p['hard']*(v['hard']-1)/.005/3.8); f=1/(1+np.exp(-(a-p['ea'])/p['ew'])) if not p['old'] else 0*a; at=v['at']+p['atk']*(dep-30)+HH['per']*mv
    m=np.array(p['md'])[t]-p['c1']*v['mean']+p['rise']*np.clip(dep-30,-20,20)-p['sh']*f-p['fall']*np.maximum(0,dep-p['ff']); s=p['s']*(1+p['wd']*f); A,B=cdf((-2.7+m)/s),cdf((2.7+m)/s); b=np.clip(m-s*inv(A+v['q']*(B-A)),-2.699,2.699)
    L,e,_=hit(np.arcsin(b/2.7)+v['f0'],v['vb'],v['bat'],v['dn'],at,v['sp'],E0=.2242,ES=.00091,MU=.3); L=np.where((b<0)&(L>90),L-360,L); L=np.where((b>0)&(L<-90),L+360,L); sq=v['sq']
    k=(1-np.minimum(.95,sq*p['off']*np.maximum(0,1-e/v['e0'])**p['lose']))*np.where(b<0,1-np.minimum(p['em'],sq*p['eo']*np.maximum(-b,0)**p['ep']),1)
    if p['old']: bar=v['kBar']*v['kT']*v['kL']
    else: bar=1-np.minimum(.9,sq*(p['hp']*(np.maximum(0,p['hf']-a)/10)**p['hw']+p['es']*f))
    ev=v['top']*p['top']*k*bar+(v['nev'] if p['old'] else p['evn']*v['zv']); la=np.clip(L,-89,89); u=np.clip(L-at,-70,70); kept=np.clip(1-ev/e,0,.7); tz=np.radians(np.clip(p['tz']-7*(v['z']-2.25),15,45)); dh=v['dh']+mv
    out=p['A']-np.tan(tz)*u+1.3*(p['dper']*(dh-28.8)+p['foot2']*v['ins']+.2)+p['inn']*v['ins']+1.94*v['path']
    out=(0 if p['old'] else 1)*(-f*(out-p['to'])*p['gv']+p['tn']*v['za']*(1-f*p['gv']))+out+np.sqrt((1.3*p['bs']*(1-f*p['gv']))**2+(p['gs']*f)**2+((p['dsd']+p['wide']*u*u/1000)*(1+p['soft']*kept*kept))**2+(np.radians(5.5)/np.cos(tz)**2*u)**2)*v['zd']
    i=np.digitize(la,LA); lf=np.zeros(n); end=out.copy()
    for j,o in enumerate(BM): z=i==j; lf[z]=np.interp(out[z],o['mid'],o['g'],left=0,right=0); end[z]=out[z]+np.polyval(o['B'],np.clip(out[z],-60,60))
    back=abs(L)>=90; ch=1/(1+np.abs((b-p['b0'])/p['bw'])**p['bp']); return dict(la=la,ev=ev,fair=np.where(back,0,lf*ch),pull=end,b=b,a=a,t=t,L=L,ch=ch,dep=dep,at=at,bd=1.3*(p['dper']*(dh-28.8)+p['foot2']*v['ins']+.2))
def wq(x,w,q): i=np.argsort(x); c=np.cumsum(w[i]); return np.interp(np.array(q)/100*c[-1],c,x[i])
E8=[-91,-10,0,10,20,30,40,50,91]; UE=[-91,-40,-25,-10,0,8,16,25,35,50,60,70,91]
def read(dep,t,la,ev,pull,w):
    r={}; k=KI[t]; W=w.sum(); av=lambda x,m=None:(w*x).sum()/W if m is None else (w[m]*x[m]).sum()/w[m].sum(); D=[]
    for j in range(3):
        m=np.flatnonzero(k==j); m=m[np.argsort(dep[m])]; c=np.cumsum(w[m]); c=c/c[-1]
        for a,b in zip(PO,PO[1:]): g=m[(c>a)&(c<=b)]; D.append([*wq(ev[g],w[g],[10,50,90]),wq(la[g],w[g],[50])[0],100*av(la<-10,g),100*av(la>=50,g),100*av(pull>15,g)])
    r['D']=np.array(D); r['L']=100*np.histogram(la,E8,weights=w)[0]/W; r['ty']=np.array([[av(ev,t==i),av(la,t==i)] for i in range(8)]); r['EL']=np.array([wq(ev[m],w[m],QL) for a,b in zip(UE,UE[1:]) for m in[(la>=a)&(la<b)]]); r['Lk']=np.array([100*np.histogram(la[k==j],E8,weights=w[k==j])[0]/w[k==j].sum() for j in range(3)]); r['dir']=np.array([wq(pull[m],w[m],QL) for a,b in zip(LBD,LBD[1:]) for m in[(la>=a)&(la<b)]]); r['ev']=av(ev); r['eq']=wq(ev,w,[5,10,25,50,75,90,95]); return r
LBD=[-91,-40,-20,-10,0,10,25,40,60]; ixx=lambda e,l,p:(np.clip((e-40)//4,0,19).astype(int)*36+np.clip((l+18)//3,0,35).astype(int))*18+np.clip((p+45)//5,0,17).astype(int)
def mlb():
    f=S+'/m/mlb23.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    d=pd.read_pickle(S+'/m/sw23.pkl'); d=d[(d.inplay==1)&d.launch_speed.notna()&d.launch_angle.notna()&(d.pull.abs()<45)]; g=d[d.front.notna()]; ti={k:i for i,k in enumerate(T)}; a=lambda q,c:q[c].values.astype(float)
    r=read(a(g,'front'),g.t.map(ti).values,a(g,'launch_angle'),a(g,'launch_speed'),a(g,'pull'),np.ones(len(g))); z=read(a(d.fillna({'front':30}),'front'),d.t.map(ti).values,a(d,'launch_angle'),a(d,'launch_speed'),a(d,'pull'),np.ones(len(d)))
    for k in('L','ty','EL','Lk','dir','ev','eq'): r[k]=z[k]
    b=pd.read_pickle(S+'/m/bip.pkl'); b=b[~b.bunt&(b.home_team!='COL')&b.launch_speed.notna()&b.launch_angle.notna()&(b.pull.abs()<=45)]; k=ixx(b.launch_speed.values,b.launch_angle.values,b.pull.values); N=np.bincount(k,minlength=12960).astype(float); from scipy.ndimage import gaussian_filter as G; sh=lambda x:x.reshape(20,36,18); r['hit']=[]
    for e in('single','double','triple','home_run'): n=np.bincount(k,b.events.eq(e).values*1.,12960); s=G(sh(n),.7)/np.maximum(G(sh(N),.7),1e-6); r['hit'].append((n+5*s.ravel())/(N+5))
    r['mix']=[100*h[k].mean() for h in r['hit']]; pd.to_pickle(r,f); return r
def ours(o,dep): m=(o['fair']>0)&(abs(o['pull'])<45); return read(dep[m],o['t'][m],o['la'][m],o['ev'][m],o['pull'][m],o['fair'][m])
def hits(o,M): m=(o['fair']>0)&(abs(o['pull'])<45); k=ixx(o['ev'][m],o['la'][m],o['pull'][m]); w=o['fair'][m]; return [100*(w*h[k]).sum()/w.sum() for h in M['hit']]
def dq(o): return np.array([wq(o['dep'][m],o['fair'][m]+1e-12,DQ) for i in range(8) for m in[o['t']==i]])
DQ=[5,10,25,50,75,90,95]
def mdq():
    d=pd.read_pickle(S+'/m/sw23.pkl'); d=d[(d.inplay==1)&d.front.notna()&(d.pull.abs()<45)]; return np.array([np.percentile(d.front[d.t==t],DQ) for t in T])
def steps(o,blur=.5): b=o['b']+blur*np.random.default_rng(8).standard_normal(len(o['b'])); return np.array([np.histogram(b[o['t']==i],KE)[0]/(o['t']==i).sum() for i in range(8)])
MT=np.zeros(8)
def solve(v,p,n=5):
    global MT; MT=mlb()['ty'][:,1] if not MT.any() else MT
    p=dict(p); p['md']=list(p['md']); tw=(SF+SO).sum(1); tw=tw/tw.sum(); mm=lambda h:((h*K9).sum(1),(h*K9*K9).sum(1)-(h*K9).sum(1)**2)
    p.setdefault('mt',[0]*8)
    for _ in range(n): o=play(v,p); q=mm(steps(o)); z=mm(SH); u=(o['fair']>0)&(abs(o['pull'])<45); g=np.bincount(o['t'][u],(o['fair']*o['la'])[u],8)/np.bincount(o['t'][u],o['fair'][u],8)-MT; p['mt']=[round(float(np.clip(x-.012*y,-p['mw'],p['mw'])),4) for x,y in zip(p['mt'],g)]; z=(z[0]+np.array(p['mt']),z[1]*p['sk']**2); p['md']=[round(float(x+1.4*(a-c)),4) for x,a,c in zip(p['md'],z[0],q[0])]; p['s']=round(float(p['s']*(1+1.4*((tw*z[1]).sum()**.5/(tw*q[1]).sum()**.5-1))),4)
    return p
def tell(o,v,M,p):
    r=ours(o,o['dep']); P=lambda x,f='%5.1f':' '.join(f%y for y in x); print('kind, depth | exit 10 50 90 MLB / ours | launch median | under -10 % | 50+ % | pulled 15+ %')
    G=np.array([4,2,4,3,99,99,5]); bad=0
    for i in range(18): a,b=M['D'][i],r['D'][i]; x=abs(a-b)>G; bad+=x.sum(); print('%-8s %d |'%(KN[i//6],i%6+1),P(a[:3],'%3.0f'),'/',P(b[:3],'%3.0f'),'| %3.0f %3.0f | %3.0f %3.0f | %3.0f %3.0f | %3.0f %3.0f'%(a[3],b[3],a[4],b[4],a[5],b[5],a[6],b[6]),' '.join(n for n,y in zip(['ev10','ev50','ev90','launch','','','pull'],x) if y))
    print('depth gates out:',bad); print('launch bands MLB',P(M['L']),'\n            ours',P(r['L']),'most off %.1f'%abs(M['L']-r['L']).max()); print('type exit speed off',P(r['ty'][:,0]-M['ty'][:,0]),'| launch off',P(r['ty'][:,1]-M['ty'][:,1]),'| all %.1f / %.1f'%(M['ev'],r['ev'])); print('exit 5 10 25 50 75 90 95:',P(M['eq']),'/',P(r['eq'])); print('exit by launch (10 25 50 75 90), ours less MLB:',' | '.join('%d: '%a+P(y,'%+.0f') for a,y in zip(UE,r['EL']-M['EL']))); print('direction by launch, gap %.2f'%abs(r['dir']-M['dir']).mean(),'| by launch, middle off',P(r['dir'][:,2]-M['dir'][:,2],'%+.1f'))
    q=steps(o); print('miss by inch, most off %.1f; middle by type off'%(100*abs(((SF+SO).sum(1)/(SF+SO).sum())@(q-SH)).max()),P(((q-SH)*K9).sum(1),'%+.2f'),'spread off',P(np.sqrt((q*K9*K9).sum(1)-(q*K9).sum(1)**2)-np.sqrt((SH*K9*K9).sum(1)-(SH*K9).sum(1)**2),'%+.2f')); h=hits(o,M); print('MLB hitters on our balls: singles doubles triples homers',P(h,'%.2f'),'all %.2f | MLB'%sum(h),P(M['mix'],'%.2f'),'%.2f'%sum(M['mix'])); e=dq(o)-mdq(); print('depth by type at 5 10 25 50 75 90 95, ours less MLB:',' | '.join(t+' '+P(x,'%+.0f') for t,x in zip(T,e))); print('fouls, %% of balls hit %.2f'%(100*(1-o['fair'].mean())),'| 50+ all told %.1f'%(100*(o['la']>=50).mean()))
if __name__=='__main__':
    M=mlb(); d=rows(); v=prep(d); held={k:float(x) for k,_,x in(a.partition('=') for a in sys.argv[2:] if '=' in a)}; c=sys.argv[1]
    if c=='old': p=dict(P0,old=1); o=play(v,p); ok=v['foul']==0; print('sim beside the game: launch off (middle, spread)',np.round([np.median((o['L']-v['la0'])),(o['L']-v['la0']).std()],2),'exit',np.round([np.median((o['ev']-v['ev0'])[ok]),(o['ev']-v['ev0'])[ok].std()],2),'fouls told %.2f, by chance and tips alone %.2f, played (past the lines not counted) %.2f'%(100*(1-o['fair'].mean()),100*(1-np.where(abs(o['L'])>=90,0,o['ch']).mean()),100*v['foul'].mean())); tell(o,v,M,p)
    if c=='show':
        p=dict(P0); p.update(json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}); p.update(held); p=solve(v,p) if 'nosolve' not in sys.argv else p; print({k:p[k] for k in('md','s')}); tell(play(v,p),v,M,p)
    if c=='fit':
        from scipy.optimize import least_squares; import time; t0=time.time(); FOUL=float(os.environ.get('FOUL',52.5)); F=os.environ.get('F','top off lose eo ep b0 bw bp c1 sd hp hf es ea ew sf sh wd rise fall q di dz A dper dsd soft').split(); F=[k for k in F if k not in held]; MD=mdq(); HT_=np.array(M['mix'])+np.array(json.loads(os.environ.get('OFF','[0,0,0,0]')))  # OFF: what the arithmetic tells more or less than balls.py reads on the played arm
        ST=dict(dk=.03,sk=.02,tn=.8,to=2.,gv=.1,gs=2.,foot2=.5,inn=1.,tz=2.,top=.01,off=.06,lose=.06,eo=.01,ep=.15,em=.03,b0=.08,bw=.08,bp=.3,c1=.05,sd=.4,hp=.01,hf=1,hw=.1,es=.02,ea=.8,ew=.4,sf=1.,sh=.05,wd=.04,rise=.004,atk=.05,A=1.,dper=.08,dsd=.6,wide=.4,soft=1.5,evn=.5,at=.6,q=.4,di=.6,dz=.15,bs=.6,fall=.01,ff=.8); LO=dict(dk=.6,sk=.95,tn=0,gv=0,gs=0,di=0,dz=.3,bs=2,fall=0,ff=38,off=.1,lose=.3,eo=0,ep=.3,em=.05,bw=.5,bp=1.5,sd=3.,hp=.02,hf=28,hw=1,es=.1,ea=42,ew=1,sf=36,sh=0,wd=0,rise=-.02,dsd=2,wide=0,soft=0,evn=0,c1=.2,atk=-.6); HI=dict(dk=1.3,sk=1.03,gv=1,di=7,dz=1.6,fall=.2,ff=50,off=1.6,lose=2,eo=.5,ep=4,em=.6,bw=4,bp=12,sd=6,hp=.2,hf=42,hw=3,es=.4,ea=54,ew=5,sf=48,sh=1.5,wd=1,rise=.06,dsd=14,wide=12,soft=30,evn=5,c1=1.2,top=1.1,atk=.6)
        p=dict(P0); p.update(json.load(open(sys.argv[3])) if os.path.exists(sys.argv[3]) else dict(sh=.05,wd=.02,rise=.01)); p.update(held); sub=np.random.default_rng(3).permutation(len(d))[:int(os.environ.get('N',36000))]; vs=prep(d.iloc[sub].reset_index(drop=True)); WD=np.array([1/4,1/2,1/4,1/3,1/3,1/2.5,1/5])*np.repeat([[.8],[.8],[.8],[.8],[.7],[.7]],3,1).T.reshape(-1)[:18,None]; W0=json.loads(os.environ.get('WT','{}'))
        BK={}
        def res(y,q):
            q={**q,**{k:q[k]+ST[k]*z for k,z in zip(F,y)}}; o=play(vs,q); r=ours(o,o['dep']); h=hits(o,M); st=((SF+SO).sum(1)/(SF+SO).sum())@(steps(o)-SH); w=lambda k,x:BK.__setitem__(k,(z:=float(W0.get(k,1))*np.ravel(x))@z) or z
            return np.concatenate([w('D',(r['D']-M['D'])*WD),w('L',(r['L']-M['L'])/.4),w('ty',(r['ty']-M['ty'])/np.array([.8,1.2])),w('EL',(r['EL']-M['EL'])/2.5*np.array([.6,.9,1.2,1,.8])),w('eq',(r['eq']-M['eq'])/.8),w('dir',(r['dir']-M['dir'])/4),w('dq',(dq(o)-MD)/5),w('st',st*100/.8),w('foul',[(100*(1-o['fair'].mean())-FOUL)/.4]),w('hit',(np.array(h)-HT_)/[.4,.15,.1,.1]),.05*np.array(y)])
        for R_ in range(int(os.environ.get('R',4))):
            p=solve(vs,p,4); lo=[(LO.get(k,-1e9)-p[k])/ST[k]-1e-6 for k in F]; hi=[(HI.get(k,1e9)-p[k])/ST[k]+1e-6 for k in F]; f=least_squares(res,np.zeros(len(F)),args=(p,),bounds=(lo,hi),diff_step=None,max_nfev=6,method='trf',jac=lambda y,q:np.column_stack([(res(y+.5*e,q)-res(y-.5*e,q)) for e in np.eye(len(F))])); p.update({k:round(float(p[k]+ST[k]*z),4) for k,z in zip(F,f.x)}); print('round',R_,'cost %.1f'%(2*f.cost),'%.0f s'%(time.time()-t0),flush=True)
        res(np.zeros(len(F)),p); print('cost by block',{k:round(float(x),1) for k,x in BK.items()}); p=solve(v,p,5); json.dump(p,open(sys.argv[2],'w'),indent=0); print({k:p[k] for k in F+['md','s']}); tell(play(v,p),v,M,p)
