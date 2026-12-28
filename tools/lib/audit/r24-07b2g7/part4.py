from fit7 import *; S0=json.load(open(ME7+'/out/p3-shared.json')); E=EVEN(); q5=mlb6((2025,),'shared'); FE,F5=fair(E),fair(q5); t3=lambda q:tab3(q.ad.values,q.u.values,q.land.values,np.ones(len(q))); A3,A5=t3(FE),t3(F5); X=ours6('g8'); b=lambda l:np.digitize(l,[-20,0,10,20,30,40,50,60,70]); r_=(X.r>1)&(abs(X.land)>45); kk=b(X.la0); CT=np.bincount(kk[r_&(X.c==2)],minlength=10)/np.maximum(np.bincount(kk[r_],minlength=10),1)
def ready4(W):
    x,D=our7(); u,xx,di,sp,la=turn7(x,D,W); fl=turn1(x,D,dict(W0))[3]; x['u'],x['xx'],x['di'],x['ln'],x['ct']=u,xx,di,la,CT[b(la)]; x['sp']=sp*np.where(x.ev.notna()&(x.r>1),np.clip(x.ev/fl,.4,1.1),1.); return x
H4=dict(HV,sl=.6)
def go(F,WD,V): v=np.array([V[w] for w in WD]); v,f=gn(F,v,np.array([H4[w] for w in WD]),20); return dict(V,**{w:float(q) for w,q in zip(WD,v)})
def foul_all(l,x,V):
    p,g=pfoul(x,V); d,w=deal(x,V,g); n=len(d); t=lambda s:np.tile(np.asarray(s),n); la=np.round(x.ln.values); f=1-p; h=lambda k:100*(f*k).sum()/f.sum(); lo=(d*0+la<10)&(np.tile(x.sp.values,(n,1))>=85); q=smear(d,x.ln.values,np.random.default_rng(6))
    print('   %s fair launch 5 10 25 50 75 90 95 %s, over 50 %.1f, over 60 %.1f, under 0 %.1f | fouls of 100 %.1f by depth %s | hard low 10 50 90 %s'%(l,T(wq(la,f,QS),'%.0f'),h(la>50),h(la>60),h(la<0),100*p.mean(),T([100*p[np.digitize(x.front,DB)==i].mean() for i in range(6)],'%.0f'),T(wq(q[lo],w[lo]+1e-12,[.1,.5,.9]),'%.0f')))
for n,W in (('hang 1',S0['W1']),('hang freed by the turn',S0['W2'])):
    x=ready4(W); V=dict(V0,at=14.,sd=11.7,sl=8.,ce=-.0317,cu=1.66,su=3.7,ct=3.5,st=2.)
    for _ in range(2): g=pfoul(x,V)[1]; V=go(lambda v:res3(our3(x,dict(V,**dict(zip(('at','sd','sl'),v))),g),A3),['at','sd','sl'],V)
    O=our3(x,V,g); Vk=go(lambda v:res3(our3(x,dict(V,**dict(zip(('at','sd','sl','kg'),v))),g),A3),['at','sd','sl','kg'],V); V=go(lambda v:res2(*tab2(x,pfoul(x,dict(V,**dict(zip(('cu','su'),v))))[0]),*tab(E)),['cu','su'],V); a=tab2(x,pfoul(x,V)[0])
    print('## %s: direction left %.0f, 2025 %.0f (stretch asked %.2f) | foul table %.0f, 2025 %.0f'%(n,(res3(O,A3)**2).sum(),(res3(O,A5)**2).sum(),Vk['kg'],(res2(*a,*tab(E))**2).sum(),(res2(*a,*tab(q5))**2).sum()),{k:round(V[k],2) for k in ('at','sd','sl','cu','su')},flush=True); foul_all(n,x,V); json.dump(V,open(ME7+'/out/p4-%s.json'%n[:6].strip().replace(' ','_'),'w'))
    if n=='hang 1':   # who the furthest-out fouls are: past which line, by turn, against MLB
        k=x.front.values>46; p=pfoul(x,V)[0]; e=q5[q5.front>46]; c=[-30,-12,5,20,35]; f=lambda u,z,w:T([100*(z*w)[np.digitize(u,c)==i].sum()/w[np.digitize(u,c)==i].sum() for i in range(6)],'%.0f'); print('   furthest out, fouls of 100 by turn (to -30 -12 5 20 35 past): ours',f(x.u.values[k],p[k],np.ones(k.sum())),'MLB',f(e.u.values,(e.c==1).values*1.,e.w.values),'| where the bat points there 10 50 90: ours',T(np.quantile(x.ad[k],[.1,.5,.9]),'%.0f'),'MLB',T(np.quantile(e.ad,[.1,.5,.9]),'%.0f'))
# control: our own balls at a hang of 1 read back, whole table and under 40
x,D=our7(); y,Dy=our7(s=2,s0=71); W=S0['W1']; u=turn7(y,Dy,dict(W,sp=.9))[0]; TT=hist1(u,cell1(y),np.ones(len(y))); B=['mid','sp','rise','hc']
for top in (17,12): Z,f=fit(lambda v:res1(hist1(turn7(x,D,mk7(v,B,W))[0],cell1(x),np.ones(len(x)))[:,:top],TT[:,:top]),B,dict(W,hc=.8)); print('control, truth 1 (spread .9), top bin %d: hang read %.2f spread %.2f'%(top,Z['hc'],Z['sp']))
