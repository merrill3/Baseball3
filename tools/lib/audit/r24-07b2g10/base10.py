# 7b2g10 part 3, WRITTEN AFTER lag10's first result was seen: the same launch test on both sets of balls with the pitch's spin left out (the machine's spin isn't known), and with it; the lag it asks, with an error; whether the spin's part is right (MLB by the pitch's lift).   python -I -W ignore base10.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import part1,ball10; from ball10 import hitax,place,unit,RAD; from lib10 import *
d=pd.read_pickle('/root/obp/d1.pkl'); X=lambda c:np.array(d[c].tolist())[:,0]; A=np.stack([np.cos(d.hang*RAD)*np.cos(X('Lhaa')*RAD),np.cos(d.hang*RAD)*np.sin(X('Lhaa')*RAD),-np.sin(d.hang*RAD)],-1); V=np.stack([np.cos(d.climb*RAD)*np.cos(d.ad*RAD),np.cos(d.climb*RAD)*np.sin(d.ad*RAD),np.sin(d.climb*RAD)],-1)*d.speed.values[:,None]; ok=((d.pitch>40)&d.la.notna()&(d.pitch_angle<0)&d.ev.notna()).values; q=d[ok]; V,A=V[ok],A[ok]; dn=-q.pitch_angle.values*RAD; p=np.stack([-np.cos(dn),0*dn,-np.sin(dn)],-1)*q.pitch.values[:,None]*.95; rel=(q.ev/(1.23*q.speed+.2116*q.pitch)).values
D=swings(); D=D[(D.r==3)&D.la.notna()&D.ev.notna()&(D.haa.abs()<12)].reset_index(drop=True); D['rel']=D.ev/(1.23*D.bat+.2116*D.v); r=np.random.default_rng(1)
for share in (.8,.7):
    t=rel>=np.quantile(rel,share); s=D[D.rel>=D.groupby('yr').rel.transform(lambda v:v.quantile(share))]
    for vz in (0.,10.,20.):
        e=(q.la.values-hitax(np.zeros((len(q),1)),V,A,p,vz=vz)[0][:,0])[t]; u=q.user.values[t]; U=np.unique(u); b=np.std([np.concatenate([e[u==z] for z in r.choice(U,len(U))]).mean() for _ in range(300)])
        f=lambda T,g:(g.la-hit(np.zeros(len(g)),**args(later(g,T),**({'vz':np.zeros(len(g))} if vz==0 else {})))[0]).mean(); m=[]
        for y in Y: g=s[s.yr==y]; a0,a4=f(0,g),f(4,g); m.append((a0,(a0-e.mean())/((a0-a4)/4)))
        m=np.array(m); print('squarest %.0f of 100, %s: Driveline %+.1f (%.1f, n %d) | MLB %s | lag %s, error %.2f'%(100-100*share,'no spin in either' if vz==0 else 'spin in, the machine\'s lift %d in'%vz,e.mean(),b,t.sum(),T(m[:,0],'%+.1f'),T(m[:,1],'%+.2f'),np.hypot(b/1.75,se3(m[:,1]))))
s=D[D.rel>=D.groupby('yr').rel.transform(lambda v:v.quantile(.8))]
for n,z in (('spin in',None),('spin out',0.)): e=s.la-hit(np.zeros(len(s)),**args(s,**({} if z is None else {'vz':np.zeros(len(s))})))[0]; print('MLB, %s, by the pitch\'s lift to -5 0 5 10 15: %s'%(n,T(e.groupby(np.digitize(s.vz,[-5,0,5,10,15])).mean(),'%+.1f')))
