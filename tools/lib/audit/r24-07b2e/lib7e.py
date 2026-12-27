# 7b2e's shared parts: our touched balls with the rule's insides (rec.js), MLB's, and the direction rule told exactly (bell, curved map, the side's shift, stray balls).   from lib7e import *
import sys; sys.path.insert(0,'../r24-07b2c'); from replay import *; import pandas as pd
DC='lean wild dv tm mid y meant bell bid pid'.split(); G4=['/root/w/r2/g-%d.f32'%s for s in (104,105,106,107)]; T=lambda a,w=5,k=1:' '.join('%*.*f'%(w,k,x) for x in a)
def our(*F): 
    r=[]
    for f in F: a=ours(f); b=pd.DataFrame(np.fromfile(f.replace('f32','dir'),'f4').reshape(-1,10).astype('f8'),columns=DC); assert len(a)==len(b); r.append(pd.concat([a,b],axis=1).assign(seed=f))
    d=pd.concat(r,ignore_index=True); d['R']=d.R==1; d['fair']=d.r==2; d['hr']=(d.hit==4)*1.; return d
def big(y=(2024,2025)): m=mlb(y); m['hr']=(m.events=='home_run')*1.; m['lean']=0.; m['wild']=1.; return m
HF=lambda d,a=20,b=40:d.la.between(a,b)&(d.ev>=98)
FLD=np.array(S['field'],float); GR,AI=np.array(S['ground']),np.array(S['air'])
def parts(d,C=S,lean=True,wild=True):
    u=np.clip((d.la-d.aa).values,-70,70); lost=np.clip(1-d.ev.values/(1.23*d.bat_speed.values+.2116*d.release_speed.values),0,.7); q=u*u/1600; mid=C['A']+C['bat']*d.ad.values+C['inside']*d.ins.values-C['topped']*u-(C['under']-C['topped'])*soft(u)+(d.lean.values if lean else 0)
    sd=np.exp(C['sd']+C['lost']*lost+C['turned']*q/(1+q))*(d.wild.values if wild else 1); st=C['stray']; w=1/(1+np.exp(-(st['at']+st['turned']*np.minimum(40,np.maximum(0,-u))/20+st['lost']*lost))); return u,lost,mid,sd,w
def cdf(d,X,C=S,**k):   # chance the rule means the ball short of each X, degrees (plus: pulled)
    u,lost,mid,sd,w=parts(d,C,**k); air=1/(1+np.exp((10-d.la.values)/2)); sh=np.where(d.R.values==0,.5,-.5)*((1-air)*C['left'][0]+air*C['left'][1]); K=(1-air)[:,None]*GR+air[:,None]*AI; st=C['stray']; o=[]
    for x in X:
        p=x-sh; i=np.clip(((p+45)//9).astype(int),0,9); j=np.arange(len(p)); y=K[j,i]+(p-FLD[i])/9*(K[j,i+1]-K[j,i]); y=np.where(p<-45,K[:,0]+p+45,np.where(p>45,K[:,10]+p-45,y)); o.append((1-w)*ndtr((y-mid)/sd)+w*ndtr((x-st['mid'])/st['sd']))
    return np.array(o)
D6=[-45,-30,-15,0,15,30,45]
def six(d,**k): P=np.diff(cdf(d,D6,**k),axis=0).sum(1); return 100*P/P.sum()
have=lambda d:d.dropna(subset=['ad','aa','ins','la','ev','bat_speed','release_speed'])
