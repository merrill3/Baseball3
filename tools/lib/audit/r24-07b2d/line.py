# Part 1.3: why so many hard flies come down past 30 degrees to the other field: the flight's turn, the bell or the stray balls?   python3 line.py OURS.f32 ..     and 1.2: distance the other way, by hand
import sys,os; sys.path.insert(0,'../r24-07b2c'); from replay import *; import pandas as pd
o=ours(*sys.argv[1:]); o=o[o.r==2].reset_index(drop=True); m=mlb((2024,2025)); m=m[m.fair&m.la.notna()&m.ev.notna()&m.p.notna()]; hf=lambda d:(d.ev>=98)&d.la.between(20,40); T=lambda a,w=5,k=1:' '.join('%*.*f'%(w,k,x) for x in a)
D=[-91,-30,-15,0,15,30,91]; V=[86,92,95,98,101,104,107,125]
for n,d in (('MLB 24-25',m),('ours',o)):
    print(n,'of 100 flies at 20 to 40, past 30 the other way, by speed 86 92 95 98 101 104 107:',T([100*(d.p[(d.ev>=u)&(d.ev<v)&d.la.between(20,40)]<-30).mean() for u,v in zip(V,V[1:])]),'| 98 up %.1f'%(100*(d.p[hf(d)]<-30).mean()))
# the rule's own parts for each ball: the bell's chance and the stray's, as the game drew them
q=o[hf(o)].copy(); u=(q.la-q.aa).values; e=q.ev.values; lost=np.clip(1-e/q.top.values,0,.7); ad,ins,L,la=q.ad.values,q.ins.values,q.R.values==0,q.la.values
mid=S['A']+S['bat']*ad+S['inside']*ins-S['topped']*u-(S['under']-S['topped'])*soft(u); sd=np.exp(S['sd']+S['lost']*lost+S['turned']*(u*u/1600)/(1+u*u/1600)); st=S['stray']; w=1/(1+np.exp(-(st['at']+st['turned']*np.clip(-u,0,40)/20+st['lost']*lost)))
air=1/(1+np.exp((10-la)/2)); sh=np.where(L,.5,-.5)*((1-air)*S['left'][0]+air*S['left'][1]); F=np.array(S['field']); G_,A_=np.array(S['ground']),np.array(S['air'])
def back(p): p=p-sh; y=np.array([np.interp(x,F,(1-a)*G_+a*A_) if abs(x)<=45 else ((1-a)*G_+a*A_)[0 if x<0 else -1]+x-(45 if x>0 else -45) for x,a in zip(p,air)]); return y
be=lambda p:ndtr((back(p)-mid)/sd); sy=lambda p:ndtr((p-st['mid'])/st['sd']); bi=be(np.full(len(q),45.))-be(np.full(len(q),-45.)); si=sy(45.)-sy(-45.); den=(1-w)*bi+w*si; b=(1-w)*(be(np.full(len(q),-30.))-be(np.full(len(q),-45.)))/den; s=w*(sy(-30.)-sy(-45.))/den
print('ours, 98 up at 20 to 40, past 30 the other way and fair: played %.1f; told by the rule %.1f = the bell %.1f + stray balls %.1f (stray balls are %.1f %% of them all)'%(100*(q.p<-30).mean(),100*(b+s).mean(),100*b.mean(),100*s.mean(),100*(w*si/den).mean()))
F_=S['turn']; f=np.concatenate([np.fromfile(x.replace('f32','fly'),'f4').reshape(-1,24) for x in sys.argv[1:]]); f=f[(f[:,12]==0)&(f[:,0]>=98)&(f[:,1]>=20)&(f[:,1]<=40)]; v=(f[:,3]-F_['at'])/F_['W']; meant=f[:,3]+np.interp(f[:,1],F_['la'],F_['by'])*v/np.sqrt(1+v*v); print('the flight\'s turn: past 30 where the rule meant them %.1f, where they were fielded %.1f; fielded less meant by where meant (-45 -30 -15 0 15 30)'%(100*(meant<-30).mean(),100*(f[:,13]<-30).mean()),T([(f[:,13]-meant)[(meant>=a)&(meant<c)].mean() for a,c in zip([-45,-30,-15,0,15,30],[-30,-15,0,15,30,45])]))
g=lambda d,k,n:print('   %-10s'%n,'loss of speed',np.round([np.mean((1-d.ev/(1.2242*d.bat_speed+.2018*d.release_speed))[k&(d.p>=a)&(d.p<b_)]) for a,b_ in zip(D,D[1:])],3),'bat-ball angle',T([np.mean((d.la-d.aa)[k&(d.p>=a)&(d.p<b_)]) for a,b_ in zip(D,D[1:])]),'attack direction',T([np.mean(d.ad[k&(d.p>=a)&(d.p<b_)]) for a,b_ in zip(D,D[1:])]))
print('hard flies by where they went, opposite to pulled'); g(m[m.bat_speed.notna()&m.aa.notna()],hf(m[m.bat_speed.notna()&m.aa.notna()]),'MLB'); g(o,hf(o),'ours')
# the direction's spread at one attack direction, by speed
for n,d in (('MLB',m[m.ad.notna()&m.aa.notna()]),('ours',o)):
    r=[]
    for u_,v_ in zip(V,V[1:]): z=d[(d.ev>=u_)&(d.ev<v_)&d.la.between(20,40)]; X=np.c_[np.ones(len(z)),z.ad,z.ins,z.la,z.aa,z.la**2]; e_=z.p-X@np.linalg.lstsq(X,z.p,rcond=None)[0]; r.append((np.quantile(e_,.84)-np.quantile(e_,.16))/2); r.append(100*(e_<-30).mean())
    print('%-5s spread of direction round what the bat says, and %% more than 30 off the other way, by speed:'%n,' | '.join('%.1f %.1f'%(r[2*i],r[2*i+1]) for i in range(7)))
