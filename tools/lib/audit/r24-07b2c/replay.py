# 7b2c: a rule told on the game's own balls: every ball our bats touched is hit again under a new collision, with its own swing, place and quantile.   from replay import *
from lib import *; from scipy.special import ndtr,ndtri; sys.path.insert(0,HERE+'/../r24arch'); import hardtest as HT
import json
E_=json.load(open(HERE+'/../r24-07b2b/arms/e.json')); S=E_['SWING.steer']; KEEP=E_['SWING.hit.keep']; BROAD=E_['SWING.hit.broad']
soft=lambda x:3*np.logaddexp(0,x/3)
def inside(ad,ins,u,la,L,lost):   # 7b2a's rule: the share inside the lines, where fielded (7b2b's paper.py)
    q=u*u/1600; mid=S['A']+S['bat']*ad+S['inside']*ins-S['topped']*u-(S['under']-S['topped'])*soft(u); sd=np.exp(S['sd']+S['lost']*lost+S['turned']*q/(1+q)); st=S['stray']; w=1/(1+np.exp(-(st['at']+st['turned']*np.clip(-u,0,40)/20+st['lost']*lost)))
    air=1/(1+np.exp((10-la)/2)); sh=np.where(L,.5,-.5)*((1-air)*S['left'][0]+air*S['left'][1]); F=S['field']; g,a=np.array(S['ground']),np.array(S['air']); n=len(F)-1
    def back(p):
        p=p-sh; k=lambda i:(1-air)*g[i]+air*a[i]; i=np.clip(((p+45)//9).astype(int),0,n-1); y=k(i)+(p-(-45+9*i))/9*(k(i+1)-k(i)); return np.where(p<-45,k(0)+p+45,np.where(p>45,k(n)+p-45,y))
    return (1-w)*(ndtr((back(45.)-mid)/sd)-ndtr((back(-45.)-mid)/sd))+w*(ndtr((45-st['mid'])/st['sd'])-ndtr((-45-st['mid'])/st['sd']))
from scipy.special import gammaincinv
GQ=lambda k,u:gammaincinv(k,u)/k   # a gamma's quantile, its mean 1
CA=lambda la:np.interp(la,[10,30,45,55,70],[.0,.04,.16,.22,.52])
# today's numbers; off lose: the share of the collision's loss that is felt; over pow most: topped balls' own; tie: places along the bat follow |x| (see bar); up: degrees the bat truly climbs over what is read
P0=dict(**G0,off=.798,lose=.7465,over=.1222,pow=2.595,most=.3415,top=1.0275,wide=1.,shift=0.,up=0.,keep=KEEP,hs=.1174,hf=37.6641,hp=1.82,el=.3844,ea=46.56,ew=2.9868,tieO=0.,tieU=0.,tiep=2.,sprO=0.,sprU=0.,sprp=2.,gam=1.,noise=.55)
def play(d,seed=5,**k):
    P={**P0,**k}; n=len(d); r=np.random.default_rng(seed)
    m,s=d.pm.values-P['shift'],d.ps.values*P['wide']; a,b=ndtr((-2.7-m)/s),ndtr((2.7-m)/s); v=m+s*ndtri(np.clip(a+d.pq.values*(b-a),1e-9,1-1e-9)); t=np.clip((np.abs(v)-1)/1.7,0,1); k0=d.pk.values
    x=-np.where(np.abs(v)>1,np.sign(v)*(1+1.7*k0*t/(1+(k0-1)*t)),v).clip(-2.69865,2.69865); X=np.abs(x)
    vb=.915*d.release_speed.values; va=d.bat_speed.values; fall=d.fall.values; up=d.aa.values+P['up']; sp=d.spin.values
    ln=closing(vb,va,fall,up); la,ev=collide(np.arcsin(x/2.7)+ln,vb,va,fall,up,sp,P); _,e0=collide(ln,vb,va,fall,up,sp,P); sq=d.sq.values
    off=np.minimum(.95,sq*P['off']*np.maximum(0,1-ev/e0)**P['lose']); lo=np.where(x<0,1-np.minimum(P['most'],sq*P['over']*X**P['pow']),1)
    bar=P['hs']*(np.maximum(0,P['hf']-d.spot.values)/10)**P['hp']+P['el']*d.end.values; T_=np.where(x<0,P['tieO'],P['tieU'])*X**P['tiep']; bar=np.minimum(.9,sq*bar*(1+T_))
    e=d.top.values*P['top']/1.0275*np.clip((1-off)*lo,.05,1)*(1-bar)*np.exp(-sq*np.where(x<0,P['sprO'],P['sprU'])*X**P['sprp']*(r.exponential(size=n) if P['gam']==1 else GQ(P['gam'],r.random(n))))+P['noise']*r.normal(0,1,n)
    K=P['keep']; o=x<K[0]; kp=1/(1+(np.abs((x-K[0])/np.where(o,K[3],K[1])))**np.where(o,K[4],K[2])); kp=np.where(np.abs(la)>=90,0,kp); u=la-up; aa=d.aa.values
    ad=S['per']*(d.front.values-28.8)+S['foot']*d.ins.values+S['mean']; lost=np.clip(1-e/(1.23*va+.2116*d.release_speed.values),0,.7); L=np.clip(la,-89,89); u=np.clip(la-aa,-70,70); I=inside(ad,d.ins.values,u,L,d.R.values==0,lost); C=I+(1-I)*CA(L)
    return pd.DataFrame(dict(la=L,ev=np.maximum(20,e),aa=aa,x=x,w=kp*C,kept=kp,bat_speed=va,release_speed=d.release_speed.values,t=d.t.values,la0=la))
def homers(tab,la,ev,w): i=np.clip(((la-10)//3).astype(int),0,14); j=np.clip(((ev-86)//3).astype(int),0,11); return (w*np.where((la>=10)&(la<55)&(ev>=86),tab[i,j],0)).sum()/w.sum()*100
def table(d): k=(d.r==2)&d.la.between(10,54.99)&(d.ev>=86); i=((d.la[k]-10)//3).astype(int); j=np.clip(((d.ev[k]-86)//3).astype(int),0,11); A=np.zeros((15,12)); B=np.zeros((15,12)); np.add.at(A,(i,j),(d.hit[k]==4)*1.); np.add.at(B,(i,j),1.); return A/np.maximum(B,1)
def peak(la,aa,ev,bat,spd,n=0,cap=250000):   # 521c's own: where the hardest contact tops out at an attack of 8, and a degree's worth
    q=pd.DataFrame(dict(launch_angle=la,attack_angle=aa,sq=ev/(1.2242*bat+.2242*.9*spd),b=bat)); q=q.dropna(); q=q[q.b.between(64,84)&q.attack_angle.between(-10,28)]; q=q[(q.launch_angle-q.attack_angle).abs()<25]; q=q if len(q)<cap else q.sample(cap,random_state=1); f=HT.fit(q.launch_angle.values,q.attack_angle.values-8,q.sq.values); return f[0],f[1]
LAB=np.arange(-70,81,10.); lah=lambda l,w=None:(lambda h:h/h.sum())(np.histogram(np.clip(l,-69.99,79.99),LAB,weights=w)[0])
hard=lambda la,ev,w:100*w[(la>=15)&(la<40)&(ev>=98)].sum()/w.sum()
