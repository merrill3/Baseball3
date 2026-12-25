# The whole rule by arithmetic on g7's own swings: where the bat meets the ball, one collision, the chance of fair; beside MLB by type and height. Needs prep15c.py, offs.py and g7's 901 and 902.
#   SCR=.. python3 sim15c.py fit OUT.json [key=value ..: held there]  |  show IN.json [key=value ..]
import sys,os,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); S=os.environ['SCR']; os.environ['PIT']=S+'/pit'; sys.path[:0]=[H,H+'/../r24-04b19']
from coll import hit; from statistics import NormalDist
T='FF SI FC SL ST CU CH FS'.split(); RIDE=np.array([15.8,8,7.2,1.4,.2,-9.3,5.2,3]); DN=np.array([4.9,5.8,6.1,7.3,7.4,9.2,7.0,7.2]); HB=[1.5,2,2.5,2.9,3.2,3.6]; LB=[-91,-20,0,10,25,40,50,60,91]
_g=np.linspace(-8,8,16001); _c=np.array([NormalDist().cdf(v) for v in _g]); cdf=lambda x:np.interp(x,_g,_c); inv=lambda p:np.interp(p,_c,_g)
MLBD=np.array([1.25,1.70,1.93,2.00,1.64,1.58,1.35,1.50]); OURD=1.1792+np.array([.1728,.5665,.7797,.5112,.1793,1.0833,-.23,-.1789])   # inches a foot: MLB's drift (507f), ours
MID=-np.array([.25,.54,.35,.18,.17,.24,.09,.36])+.25   # ours less MLB's at the middle height, + the bat under the ball, less the four-seamer's (507f's table)
def rows(K=(901,902),n=120000):
    f=S+'/m/rows-%s.pkl'%'-'.join(map(str,K))
    if os.path.exists(f): return pd.read_pickle(f)
    from lib19 import ours,PIT
    d=ours('g7',list(K)); r=lambda e,w:np.concatenate([np.fromfile(f'{PIT}/g7-{s}.{e}','<f4').reshape(-1,w) for s in K]); s9=r('s9',18); s14=r('s14',5); s15=r('s15',20)
    d['rad']=s9[:,11]; d['mean']=s9[:,2]; d['raw1']=s9[:,14]; d['sde']=s14[:,4]*s9[:,8]*s9[:,9]; c=d[(~d.whiff)&(d.isf.notna())].copy(); ok=c.isf.values==0
    P=pd.Series(s15[:,19]).abs(); la=s15[:,11]; ip=c.inplay.values[ok]; a=np.digitize(la,[-20,0,10,25,40,60]); b=np.digitize(P,[30,36,40,43,45,47,50,55,60,70]); G=np.array([[ip[(a==i)&(b==j)].mean() if ((a==i)&(b==j)).sum()>5 else np.nan for j in range(11)] for i in range(7)]); G=pd.DataFrame(G).ffill(axis=1).values; np.save(S+'/m/dir.npy',G)
    c=c.sample(n,random_state=1); c.to_pickle(f); return c
def prep(c):
    g=np.random.default_rng(5); n=len(c); hard=c.x.values/3.8; v=dict(t=c.t.values,z=c.z.values,k=c.k.values,mean=c['mean'].values,sd=c.sde.values,rad=c.rad.values,raw=c.raw1.values,vb=c.v.values*.915,va=c.bat.values,top=c.top.values,sq=c.sq.values,time=np.ones(n),loc=(c.kLoc*c.kDep).values,dep=np.where(np.isfinite(c.dep),c.dep,30),ins=c.insf.values,path=c.path.values,own=np.clip(c.x.values,-16,8))
    v['bar']=11.4479*v['ins']+.0715*c.tm.values+g.normal(0,1,n)*3.9471*np.maximum(.5,1+.6385*hard); v['nev']=g.normal(0,.5,n); v['za']=g.normal(0,1,n); v['zs']=g.normal(0,1,n); v['zl']=g.normal(0,1,n); v['G']=np.load(S+'/m/dir.npy'); return v
P0=dict(c0=.5,c1=.3,s=1.0,drift=0,cu=1,xm=1.,ct=[0]*8,r0=0.,rs=1.,sx=.6,at=9.03,per=.806,hz=1.58,own=.127,asd=6.42,B=2/7,ES=.00091,mu=.6,mo=-.55,fu=.2,fo=.3,w=.06,pw=0.,top=1.,rr=2.7,lk=1.,dz=[2.8,2.9,5.2,6.3,5.2,8.7,3.4,4.3],hs=.15,hv=.1,d0=1.6,bl=.17,bp=1.8075,tl=.985,st=1.51,ls=[0]*8)
BRK=np.array([0,0,1,1,1,1,0,0])
def play(v,p):
    t=v['t']; dep=v['dep']-p['d0']-np.array(p['dz'])[t]*np.clip(v['z']-2.4,-1.2,1.2); mean=v['mean']+p['drift']*((OURD-MLBD)[t]*(v['z']-2.4)-MID[t])+p['cu']*.68*(t==5)*(v['z']-2.4)+np.array(p['ct'])[t]; a,b=cdf((-v['rad']-v['mean'])/v['sd']),cdf((v['rad']-v['mean'])/v['sd']); q=np.clip((cdf((v['raw']-v['mean'])/v['sd'])-a)/np.maximum(b-a,1e-9),0,1); m=-p['c0']+p['c1']*mean; R=p['rr']; xm=p['xm']*R; A,Bb=cdf((-xm-m)/p['s']),cdf((xm-m)/p['s']); D=-(m+p['s']*inv(A+q*(Bb-A)))   # + under
    x=np.clip(D/R,-.99,.99); at=p['at']+p['per']*(dep-30)+p['hz']*(v['z']-2.55)+p['own']*v['own']+p['asd']*v['za']
    L,e,sp=hit(np.arcsin(x),v['vb'],v['va'],DN[t],at,1.25*RIDE[t],E0=.2242,ES=p['ES'],B=p['B']); L=np.where((x<0)&(L>90),L-360,L); L=np.where((x>0)&(L<-90),L+360,L); rel=L-at
    _,e0,_=hit(np.zeros(len(x)),v['vb'],v['va'],DN[t],at,1.25*RIDE[t],E0=.2242,ES=p['ES'],B=p['B']); keep=1-np.minimum(.95,v['sq']*p['lk']*np.exp(np.array(p['ls'])[t])*(1-np.minimum(1,e/e0))); bar=1-np.minimum(.9,v['sq']*p['bl']*(abs(v['bar'])/10)**p['bp']); ev=v['top']*p['tl']*keep*bar*v['time']*v['loc']+v['nev']; la=np.clip(L,-89,89)
    pull=-19.29-1.938*v['path']+(-1.27*(dep-30)-22.75*v['ins'])+np.where(rel+p['r0']<0,p['st'],1.51)*np.clip((rel+p['r0'])*p['rs'],-20.4,20.4)-2.01*(ev-88)/10+32.8*np.minimum(1,abs(x)/p['sx'])*v['zs']; i=np.digitize(la,[-20,0,10,25,40,60]); j=np.digitize(abs(pull),[30,36,40,43,45,47,50,55,60,70]); pd_=v['G'][i,j]
    k=(88/(v['vb']/.9))**p['pw']; X=x+p['hs']*(v['z']-2.55)+p['hv']*(v['vb']/.915-88)/10; f=np.where(x>0,p['fu']+(p['top']-p['fu'])/(1+np.exp((X-p['mu']*k)/p['w'])),p['fo']+(p['top']-p['fo'])/(1+np.exp((p['mo']*k-X)/p['w']))); return dict(la=la,ev=ev,x=x,rel=rel,fair=f*pd_*(abs(L)<90),off=f,at=at,pull=pull,t=t,z=v['z'],k=v['k'])
def table(t,z,la,ev,w,foul_la=None,wf=None):   # cells type x height: shares of launch bins in play, fouls of contact, side fouled
    pass
def cells(t,z): return np.asarray(t)*5+np.clip(np.digitize(z,HB)-1,0,4)
def mlb():
    f=S+'/m/mt.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    d=pd.read_pickle(S+'/m/sw.pkl'); d=d[(d.whiff!=1)&d.plate_z.between(1.5,3.6)&(d.plate_x.abs()<.9)]; c=cells(d.t.map({k:i for i,k in enumerate(T)}).values,d.plate_z.values); ip=(d.inplay==1).values; n=np.bincount(c,minlength=40); la=d.launch_angle.values; ok=ip&np.isfinite(la); h=np.zeros((40,8)); np.add.at(h,(c[ok],np.clip(np.digitize(la[ok],LB)-1,0,7)),1); fo=(~ip)&np.isfinite(la)
    Q=np.array([np.percentile(la[ok&(c==i)],[10,25,50,75,90]) for i in range(40)]); u=np.bincount(c[fo&(la>30)],minlength=40); o=np.bincount(c[fo&(la<0)],minlength=40); e=d.launch_speed.values; oke=ok&np.isfinite(e)
    x=d[oke]; r=dict(n=n,h=h/h.sum(1,keepdims=True),nip=h.sum(1),foul=1-np.bincount(c[ip],minlength=40)/n,side=u/(u+o),Q=Q,slope=[np.polyfit(q.plate_z,q.launch_angle,1)[0] for t in T for q in [x[x.t==t]]],la=[x[x.t==t].launch_angle.mean() for t in T],ev=[x[x.t==t].launch_speed.mean() for t in T],soft=[(x[x.t==t].launch_speed<60).mean() for t in T],hard=[(x[x.t==t].launch_speed>=95).mean() for t in T],pop=[(x[x.t==t].launch_angle>=50).mean() for t in T],all=(x.launch_speed.mean(),(x.launch_speed>=95).mean(),(x.launch_speed<60).mean(),(x.launch_angle>=50).mean(),x.launch_angle.mean()),evq=np.percentile(x.launch_speed,[1,5,10,25,50,75,90,95,99])); pd.to_pickle(r,f); return r
def score(o,M,full=False):
    ok=(o['z']>=1.5)&(o['z']<3.6)&(abs(0*o['z'])<1); c=cells(o['t'],o['z']); w=o['fair']*ok; b=np.clip(np.digitize(o['la'],LB)-1,0,7); h=np.bincount(c*8+b,w,320).reshape(40,8); ip=h.sum(1); n=np.bincount(c,ok*1.,40); f=1-ip/n; g=(1-o['fair'])*ok; u=np.bincount(c,g*(o['la']>30),40); d=np.bincount(c,g*(o['la']<0),40); h=h/ip[:,None]; W=np.minimum(M['nip'],8000)+400; W=W/W.sum()
    r=dict(h=h,foul=f,side=u/(u+d),gap_h=(W[:,None]*abs(h-M['h'])).sum()*100,gap_f=(W*abs(f-M['foul'])).sum()*100,gap_s=(W*abs(u/(u+d)-M['side'])).sum()*100); r['cost']=(W[:,None]*(h-M['h'])**2).sum()*1e4*1.0+(W*(f-M['foul'])**2).sum()*1e4*FW+(W*(r['side']-M['side'])**2).sum()*1e4*SW; av=lambda y:(w*y).sum()/w.sum(); q=wq(o['ev'][ok],w[ok],[1,5,10,25,50,75,90,95,99])-M['evq']; r['eq']=q; mla=np.array([(w*(o['t']==i)*ok*o['la']).sum()/(w*(o['t']==i)*ok).sum() for i in range(8)])-np.array(M['la']); tw=np.bincount(np.arange(40)//5,M['nip']); r['mla']=mla
    r['cost']+=(q*q*np.array([.1,.5,1,1.5,2,2,2,2,2])).sum()*1.0+(tw*mla**2).sum()/tw.sum()*1.5+SL*(tw*np.maximum(0,abs(slope(o)-M['slope'])-1)**2).sum()/tw.sum()+4*(((w*(o['la']>=50)*ok).sum()/(w*ok).sum()-M['all'][3])*100)**2; return r
def exgap(o,M):   # each type's exit speed less the average, ours less MLB's
    w=o['fair']*((o['z']>=1.5)&(o['z']<3.6)); W=np.bincount(o['t'],w,minlength=8); e=np.bincount(o['t'],w*o['ev'],minlength=8)/W-(w*o['ev']).sum()/w.sum(); return e-(np.array(M['ev'])-M['all'][0])
FW=float(os.environ.get('FOUL',.5)); SW=float(os.environ.get('SIDE',.15)); SL=float(os.environ.get('SLOPE',2))
def slope(o):
    w=o['fair']*((o['z']>=1.5)&(o['z']<3.6)); n=lambda v:np.bincount(o['t'],w*v,minlength=8); W=n(1); z,l=n(o['z'])/W,n(o['la'])/W; return (n(o['z']*o['la'])/W-z*l)/(n(o['z']**2)/W-z*z)
def wq(x,w,q): i=np.argsort(x); c=np.cumsum(w[i]); return np.interp(np.array(q)/100*c[-1],c,x[i])
def show(o,M):
    r=score(o,M); w=o['fair']; z=o['z']; inb=(z>=1.5)&(z<3.6); print('gaps: launch shares %.2f, fouls %.2f, side fouled %.2f points; cost %.1f'%(r['gap_h'],r['gap_f'],r['gap_s'],r['cost'])); print('all (inside 1.5 to 3.6 ft): exit %.2f, 95+ %.3f, under 60 %.4f, 50+ %.4f, launch %.2f | MLB %.2f %.3f %.4f %.4f %.2f'%(*(np.average(v[inb],weights=w[inb]) for v in(o['ev'],o['ev']>=95,o['ev']<60,o['la']>=50,o['la'])),*M['all'])); print('exit at 1 5 10 25 50 75 90 95 99:',wq(o['ev'],w*inb,[1,5,10,25,50,75,90,95,99]).round(1),'MLB',M['evq'].round(1)); A=np.average(o['ev'][inb],weights=w[inb])
    print('type  launch a foot (MLB) | mean launch | exit less the average | under 60, % | 95+, % | 50+, % | fouls, %'); mf=[np.average(M['foul'][i*5:i*5+5],weights=M['n'][i*5:i*5+5]) for i in range(8)]
    for i,t in enumerate(T):
        m=inb&(o['t']==i); a=w[m]; X=z[m]-np.average(z[m],weights=a); s=(a*X*o['la'][m]).sum()/(a*X*X).sum(); av=lambda y:np.average(y[m],weights=a); print('%s %5.1f (%4.1f) | %5.1f (%4.1f) | %+5.2f (%+5.2f) | %4.1f (%4.1f) | %4.1f (%4.1f) | %4.1f (%4.1f) | %4.1f (%4.1f)'%(t,s,M['slope'][i],av(o['la']),M['la'][i],av(o['ev'])-A,M['ev'][i]-M['all'][0],100*av(o['ev']<60),100*M['soft'][i],100*av(o['ev']>=95),100*M['hard'][i],100*av(o['la']>=50),100*M['pop'][i],100*(1-a.mean()),100*mf[i]))
    return r
def spread(o,M):
    print('launch at the 10th 25th 50th 75th 90th by type and height, ours / MLB; 50+ %; side fouled under, %; fouls %'); r=score(o,M)
    for i,t in enumerate(T):
        for j in range(5):
            m=(o['t']==i)&(o['z']>=HB[j])&(o['z']<HB[j+1]); q=wq(o['la'][m],o['fair'][m],[10,25,50,75,90]); k=i*5+j; print('%s %.1f'%(t,HB[j]),' '.join('%4.0f'%a for a in q),'/',' '.join('%4.0f'%a for a in M['Q'][k]),'| %4.1f / %4.1f | %3.0f / %3.0f | %3.0f / %3.0f'%(100*r['h'][k][6:].sum(),100*M['h'][k][6:].sum(),100*r['side'][k],100*M['side'][k],100*r['foul'][k],100*M['foul'][k]))
def nm(f,x0,st,it=420):
    n=len(x0); X=[np.array(x0,float)]+[np.array(x0,float)+np.eye(n)[i]*st[i] for i in range(n)]; F=[f(x) for x in X]
    for _ in range(it):
        i=np.argsort(F); X=[X[k] for k in i]; F=[F[k] for k in i]; c=np.mean(X[:-1],0); r=c+(c-X[-1]); fr=f(r)
        if fr<F[0]: e=c+2*(c-X[-1]); fe=f(e); X[-1],F[-1]=(e,fe) if fe<fr else (r,fr)
        elif fr<F[-2]: X[-1],F[-1]=r,fr
        else:
            k=c+.5*(X[-1]-c); fk=f(k)
            if fk<F[-1]: X[-1],F[-1]=k,fk
            else: X=[X[0]]+[X[0]+.5*(x-X[0]) for x in X[1:]]; F=[F[0]]+[f(x) for x in X[1:]]
    i=int(np.argmin(F)); return X[i],F[i]
if __name__=='__main__':
    c=rows(); M=mlb(); p=dict(P0); held={}
    for a in sys.argv[3:]: k,_,b=a.partition('='); held[k]=float(b)
    if sys.argv[1]=='show': p.update(json.load(open(sys.argv[2]))) if os.path.exists(sys.argv[2]) else None; p.update(held); v=prep(c); o=play(v,p); show(o,M); spread(o,M); sys.exit()
    NOCT=held.pop('noct',0); LS=held.pop('byloss',0); p.update(held); F=[k for k in('c0','c1','s','mu','mo','fu','fo','w','hv','hs','xm','bl','bp','tl','st','lk') if k not in held]; st=dict(c0=.2,c1=.1,s=.15,mu=.08,mo=.08,fu=.06,fo=.06,w=.03,pw=.5,asd=1.,hs=.08,xm=-.08,hv=.05,bl=.03,bp=.3,tl=.01,st=-.4,lk=.2); v=prep(c.iloc[:20000]); p.update(json.load(open(os.environ['START']))) if 'START' in os.environ else None; p.update(held); f=lambda x:score(play(v,{**p,**dict(zip(F,x))}),M)['cost'] if min(x[F.index('s')] if 's' in F else 1,x[F.index('w')] if 'w' in F else 1)>.02 else 1e9
    for r_ in range(3):
        x,y=nm(f,[p[k] for k in F],[st[k]*(1 if r_==0 else .5) for k in F],([110,70,70] if 'START' in os.environ else [200,120,160])[r_]); p.update({k:round(float(a),4) for k,a in zip(F,x)})
        if not NOCT:
            for _ in range(3): o=play(v,p); a=score(o,M)['mla']; p['ct']=[round(float(q+.03*b/p['c1']),3) for q,b in zip(p['ct'],a)]
    for _ in range(6*int(LS)): o=play(v,p); g=exgap(o,M); p['ls']=[round(float(np.clip(q+.06*b,-1.5,1.5)),3) for q,b in zip(p['ls'],g)]
    json.dump(p,open(sys.argv[2],'w'),indent=0); print({k:p[k] for k in F+['ct']}); show(play(prep(c),p),M)
