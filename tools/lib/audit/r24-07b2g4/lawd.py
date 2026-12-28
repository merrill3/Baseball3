# 7b2g4: SWING.steer in numpy, for thousands of balls at once; and MLB's swings with the camera's error taken off by draws: what the bat truly did, given what was tracked and the pitch.   from lawd import *
from dd import *; G8=json.load(open(ME4+'/../r24-07b2r5i/arms/g8.json')); ST0=G8['SWING.steer']; soft3=lambda x:3*np.logaddexp(0,x/3)
def draws(n,seed=1): r=np.random.default_rng(seed); return r.normal(size=n),r.random(n),r.normal(size=n)
def law(C,x,z,path=0.):   # x: ad aa la ev lost ins R; where the ball is picked up or comes down, pull +
    u=np.clip(x['la']-x['aa'],-70,70); lost=x['lost']; q=u*u/1600; t=np.clip(-u,0,40)/20; air=1/(1+np.exp((10-x['la'])/2)); lo=C.get('low'); L=np.where(x['R'],-.5,.5)
    g=lambda k:C[k] if not lo or k not in lo else C[k]*air+lo[k]*(1-air)
    mid=g('A')+g('bat')*x['ad']+g('inside')*x['ins']-g('topped')*u-(C['under']-C['topped'])*soft3(u)+path; y=mid+z[0]*np.exp(g('sd')+C['lost']*lost+C['turned']*q/(1+q)); S=C['stray']; F=np.array(C['field']); Gm,A_=np.array(C['ground']),np.array(C['air']); n=len(F)-1
    K=(1-air)[:,None]*Gm+air[:,None]*A_; i=np.clip((K<=y[:,None]).sum(1)-1,0,n-1); j=np.arange(len(y)); p=F[i]+(F[i+1]-F[i])*(y-K[j,i])/(K[j,i+1]-K[j,i]); p=np.where(y<K[:,0],F[0]+y-K[:,0],np.where(y>K[:,-1],F[-1]+y-K[:,-1],p))+L*((1-air)*C['left'][0]+air*C['left'][1])
    return np.where(z[1]<1/(1+np.exp(-(S['at']+S['turned']*t+S['lost']*lost))),S['mid']+S['sd']*z[2],p)
def inp(x,ad='ad',aa='aa'): return dict(ad=x[ad].values,aa=x[aa].values,la=x.la.values,ev=x.ev.values,lost=np.clip(1-x.ev.values/(1.23*x.bat.values+.2116*x.v.values),0,.7),ins=np.clip(x.ins.values,-3,3),R=x.R.values.astype(bool))
def swung(y=(2024,2025,2026)):   # MLB's fair balls with a tracked bat, the direction put right joined on
    M=real(y); m=M[(M.c==2)&M.ev.notna()&M.la.notna()&M.ad.notna()&M.aa.notna()&M.front.notna()&(M.bat>=50)].copy(); b=mlb()[['game_pk','at_bat_number','land','written','how']]; m=m.drop(columns=['land']).merge(b,on=['game_pk','at_bat_number'],how='inner'); return m.reset_index(drop=True)
def prior(m,c):   # the tracked angle told by where he met it and the pitch, by hand and kind; what is left has the bat's own part and the camera's
    X=np.c_[np.ones(len(m)),m.front-30,np.maximum(m.front-36,0),np.maximum(24-m.front,0),m.ins,m.z-2.4,(m.v-88)/10,(m.front-30)*m.ins,(m.front-30)*(m.z-2.4),m.vz/10]+0.; o=np.zeros(len(m)); sd=np.zeros(len(m))
    for p in range(4):
        for k in ((0,1),(2,),(3,4,5),(6,7)):
            i=((m.pr==p)&m.t.isin(k)).values
            if i.sum()>50: B=np.linalg.lstsq(X[i],m[c].values[i],rcond=None)[0]; o[i]=X[i]@B; sd[i]=(m[c].values[i]-o[i]).std()
    return o,sd
def true(m,c,e,seed):   # one draw of the true angle for each ball, e: the camera's error
    if not e: return m[c].values.copy()
    o,s=prior(m,c); k=np.clip(1-e*e/(s*s),.05,1); return o+k*(m[c].values-o)+np.sqrt(k)*e*np.random.default_rng(seed).normal(size=len(m))
