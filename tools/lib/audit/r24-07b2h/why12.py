# 7b2h: 542b read ours 12.2 ft off. What of that is the flight? The same reading (95 to 101 mph, both sides, shape), one thing changed at a time.   python3 why12.py
import time; from lib7h import *
d=mlb((2024,2025),ev=95); d=d[d.ev<101].reset_index(drop=True); A=table(d); N=A[:,:,4]; H=[dict(q=Q0)]
def lad(X,n): r,mx=off(shape(X),shape(A[:,:,3]),N); print('%-64s shape off %.1f, worst %.0f | center less MLB %s'%(n,r,mx,T3(X[:,4]-A[:,4,3],0,4))); return X
def mean(aaf,q=Q0):   # mean balls, 98 mph, each band's middle, by landing place
    O=np.full((7,9),np.nan); P=np.arange(-64,64.1,1.)
    for i,l in enumerate(LM): o=fly(98.,np.full(len(P),l),P,aaf(l,P),q); y=ref(98.,np.array([l]))[0]; b=np.digitize(o[:,DIR],DB)-1; O[i]=[(o[b==j,R_]-y).mean() if (b==j).any() else np.nan for j in range(9)]
    return O
old=dict(Q0,drag=B['drag'],sd=PK['bend']['sd'])
lad(mean(lambda l,P:4+.3*l+0*P,old),'mean balls, one bat for every direction, as 542b')
d['s0']=aim(d); h=d[d.has]; bat={}
print('\nMLB bats climb (aa), by where the ball landed, -45 to 45:')
for i,l in enumerate(LM):
    k=h[(h.la0>=LB[i])&(h.la0<LB[i+1]+(i==6))]; g=k.groupby(np.clip(k.s0//10*10+5,-55,55)).aa.mean(); bat[l]=g; print(l,T3(k.groupby(pd.cut(k.p,DB)).aa.mean(),1))
lad(mean(lambda l,P:np.interp(P,bat[l].index,bat[l].values)),"mean balls, MLB's own mean climb at that launch and direction"); t=time.time(); e=again(d); print('%.1f s'%(time.time()-t))
lad(table(e)[:,:,3],"MLB's own balls, own bats, with the draws (the honest reading)")
x=d.copy(); x['aa']=4+.3*x.la0; lad(table(again(x))[:,:,3],'the same with one bat for every direction')
lad(table(again(d,dict(Q0,sd=0.,dragSd=0.,airSd=0.)))[:,:,3],'own bats, no draws')
z=dict(Q0,a=0.); lad(table(again(d,z))[:,:,3],"own bats, climb's part taken out (a = 0), level not refitted")
r=np.random.default_rng(1); fl=[]
for _ in range(6): m=r.permutation(d.game_pk.unique()); k=d.game_pk.isin(m[:len(m)//2]); a,b=table(d[k]),table(d[~k]); fl.append(off(shape(a[:,:,3]),shape(b[:,:,3]),N)[0]/2)
print('floor: halves of the same two years, brought to the whole: %.1f'%np.mean(fl)); d6=mlb((2026,),ev=95); d6=d6[d6.ev<101]; b=table(d6); print('2026 against 2024-25: %.1f'%off(shape(b[:,:,3]),shape(A[:,:,3]),np.minimum(N,b[:,:,4]))[0])
print('\nshape by launch, MLB | honest reading'); X=table(e)
for i in range(7): print('%5s'%LM[i],T3(shape(A[:,:,3])[i]),'|',T3(shape(X[:,:,3])[i]))
