# 7b2x part 5: our recorded catches worked again with a rule changed; nothing played.   python3 -I -W ignore paper.py > out/paper.txt
import pandas as pd,numpy as np
o=pd.read_pickle('/root/w/o644.pkl'); a=pd.read_pickle('/root/w/d644.pkl'); A=20.; r=np.random.default_rng(5); N=400
def rt(d,v): d=np.maximum(d,0); da=v*v/2/A; return np.where(d<=da,np.sqrt(2*A*d)/A,v/A+(d-da)/v)
def back(s,v,v0): dr=v0/A; d=s+v0*v0/2/A; return dr+.3+np.maximum(d/(.8*v),rt(d,v))
AT={1:.55,2:0.,3:.55}; inf=(~o.of)&(o.la<25); fr=o.froze==1; go=o.going==1; can=o.outs<3
th=np.maximum(o.ft+o.xf+o.th,o.cv); own=o.ft+.1+rt(o.fd-2,o.fv)
def P(tb,ball): m=(ball+.12-tb); return np.where(ball<tb+.6,1/(1+np.exp(np.clip(m/.07,-50,50))),0)
def freeze(q,add=0.,at=AT):
    i=q.index; t=np.array([at[b] for b in q.b]); ball=np.minimum(own[i],th[i]).values; p=np.zeros(len(q))
    for _ in range(N): turn=np.minimum(q.tc.values,np.maximum(.15,t+.3*np.clip(r.normal(size=len(q)),-2.5,2.5))); p+=P(turn+q.back0.values+add,ball)
    return p/N*can[i]
def look(q,L):   # he runs until L after contact (or the catch), then stops, turns and gets back
    i=q.index; t=np.minimum(q.tc.values,L); s=np.minimum(q.s0.values+q.v.values*np.maximum(0,t),88); return P(t+back(s,q.v.values,q.v.values),th[i].values)*can[i]
S=lambda p:np.sum(p)/4
print('check, nothing changed: going, as noted %.0f a season, worked %.0f; frozen, as noted %.1f, worked %.1f (chance of four seasons %.1f)'%(o[go].out.sum()/4,S(P(o[go].tBack,o[go].tBall.fillna(99))),o[fr].out.sum()/4,S(freeze(o[fr])),np.sqrt(o[fr].out.sum())/4))
low=o[inf&~fr&~go]; W={}
air=o[go&~inf]; gl=o[go&inf]
now=dict(liner_ng=o[inf&~go].out.sum()/4,liner_g=gl.out.sum()/4,air=air.out.sum()/4); print('now, a season:',{k:round(v,1) for k,v in now.items()},'total %.0f'%sum(now.values()))
M=a.copy(); mi=(~M.of)&(M.launch_angle<25)
m=dict(liner_ng=sum((M['d%d'%b]&mi&~M.go).sum() for b in(1,2,3))/3,liner_g=sum((M['d%d'%b]&mi&M.go).sum() for b in(1,2,3))/3,air_g=sum((M['d%d'%b]&~mi&M.go).sum() for b in(1,2,3))/3,air_ng=sum((M['d%d'%b]&~mi&~M.go).sum() for b in(1,2,3))/3); print('MLB, a season (on second the mark can be the other man\'s):',{k:round(v,1) for k,v in m.items()},'total %.0f'%sum(m.values()))
u=S(freeze(low)); print('\n(b) alone: the freeze asked under 10 degrees too, its numbers as they are: +%.0f a season (off first %.0f, second %.0f, third %.0f); total %.0f'%(u,*[S(freeze(low[low.b==b])) for b in(1,2,3)],sum(now.values())+u))
for add in (.1,.2,.3,.4,.5,.6,.7): print('    ... and the man back %.1f s later everywhere: liners, not going %.0f a season (MLB %.0f): off first %.0f second %.0f third %.0f'%(add,S(freeze(o[inf&~go],add)),m['liner_ng'],*[S(freeze(o[inf&~go&(o.b==b)],add)) for b in(1,2,3)]))
print('    ... off second turning as off first (.55 s, not 0), else as it is: %.0f'%S(freeze(o[inf&~go],0.,{1:.55,2:.55,3:.55})))
# MLB's own rates on our chances: by base, who caught it, under or over 10 degrees
c=0; d={}
M['zz']=np.where(M.launch_angle<10,0,1); q=o[inf&~go].copy(); q['zz']=np.where(q.la<10,0,1)
for (b,w,z),x in q.groupby(['b','who','zz']):
    y=M[mi&~M.go&M['on%d'%b]&(M.who==w)&(M.zz==z)]; v=y['d%d'%b].mean()*len(x)/4 if len(y) else 0; d[b]=d.get(b,0)+v
bmlb=sum(d.values()); print('(b) with MLB\'s own rates on our chances: liners, not going %.0f a season (off first %.0f, second %.0f, third %.0f), MLB %.0f; %+.0f; total %.0f'%(bmlb,d[1],d[2],d[3],m['liner_ng'],bmlb-now['liner_ng'],sum(now.values())+bmlb-now['liner_ng']))
print('\n(a) alone: the going man looks up L s after contact and turns back (never past the catch); by L: pops and flies to infielders; liners and flies under 3.5 s to outfielders; longer; total in the air; all, a season')
k1=~air.of; k2=air.of&(air.tc<3.5); k3=air.of&(air.tc>=3.5); la={}
for L in (.3,.5,.7,.9,1.1,1.3,1.5,2.,2.5,3.): v=[S(look(air[k],L)) for k in(k1,k2,k3)]; la[L]=sum(v); print('    L %.1f: %.1f %.1f %.1f | %.1f | total %.0f (%+.0f)'%(L,*v,sum(v),sum(now.values())-now['air']+sum(v),sum(v)-now['air']))
# MLB's own rates for the marked man, by seconds in the air, on our chances
g=M[M.on1&M.go&~mi]; e=[0,2.5,3.5,4.5,5.5,9]; am=0
for l,h in zip(e,e[1:]): am+=g[(g.air>=l)&(g.air<h)].d1.mean()*((air.tc>=l)&(air.tc<h)).sum()/4
print('(a) with MLB\'s own rates for the marked man, by seconds in the air, on our chances: %.0f a season in the air (now %.0f, MLB %.0f marked); %+.0f; total %.0f'%(am,now['air'],m['air_g'],am-now['air'],sum(now.values())+am-now['air']))
print('\nboth: the freeze\'s numbers as they are and L .7: %.0f; both with MLB\'s own rates: %.0f; MLB %.0f (of which %.0f in the air by men not marked, which no rule here makes)'%(now['liner_ng']+u+now['liner_g']+la[.7],bmlb+now['liner_g']+am,sum(m.values()),m['air_ng']))
