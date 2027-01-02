# 758 parts 2 to 5: drift by family, errors, the right model in three worlds, k, MLB's years, the wrong models.   python3 -I -B -W ignore sim758.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib758 import *
T=20000; SEEDS=(758,1758); N=114; LV=113; YK=('2024','2025','2026'); S6=np.r_[IC,IE[0],IE[1],LV]; SIZE=[(G==g).sum() for g in GS]; ORD=(0,3,1,2,4,5); WN=('tied as 757','half common','untied')
PP=np.load(W+'/p758.npy'); P={k:PP[0][i] for i,k in enumerate(SETS)}; P2={k:PP[1][i] for i,k in enumerate(SETS)}; B={k:np.load(W+'/b758-%s.npy'%k) for k in ('judged','input')+YK}; WT=np.load(W+'/wt758.npy')
SIX=os.path.exists(W+'/be758-2021.npy')
def ow(x):   # D's rows less D's mean that year; every other column as it is
    x=x.copy(); x[...,ID]-=x[...,ID].mean(-1,keepdims=True); return x
Y3=np.stack([P[k] for k in YK]); DV=[B[k]-B[k].mean(0) for k in YK]; DJ=B['judged']-B['judged'].mean(0); sJ2=DJ.var(0,ddof=1); sy2=np.stack([d.var(0,ddof=1) for d in DV]); so2=np.stack([ow(d).var(0,ddof=1) for d in DV]); LEV=np.abs(P['all'])
Y6=np.load(W+'/pe758.npy') if SIX else None; DE=[(lambda b:b-b.mean(0))(np.load(W+'/be758-%d.npy'%y)) for y in EY] if SIX else None; se2=np.stack([d.var(0,ddof=1) for d in DE]) if SIX else None
R=np.arange; F0=[('A fair by step',IA[0],0,3),('A fouls by step',IA[1],0,3),('A fair by kind',IK[0],0,3),('A fouls by kind',IK[1],0,3),('B SD',IB[0],0,3),('B middle half',IB[1],0,3),('C squared up',R(46,47),0,3),('C foul speeds',IC,0,6)]+[('D own, %dth'%p,ID[7*i:7*i+7],0,3) for i,p in enumerate(PQ)]+[('E hard balls a game',IE[0],1,6),('E launch shares',IE[1],0,6),('F spread of d',IF[[0,1,3]],1,3),('F median of d',IF[[2]],0,3),('F mph an inch',IF[4:7],0,3),('F correlation',IF[[7]],0,3),('F mph for 10 deg',IF[[8]],0,3)]
if not SIX: F0=[(a,b,c,3) for a,b,c,_ in F0]
def excess(Y,sv): return Y.var(-2,ddof=1)-sv.mean(0)   # years' variance less sampling variance, a row
def rowx(y3,s3,o3,ye,see):   # a row's own excess: three years' (D's own part), six years' where there are six, the level's
    x=excess(ow(y3),o3)
    if SIX: x[...,S6]=excess(np.concatenate([y3[...,S6],ye],-2),np.concatenate([s3[:,S6],see]))
    return x
def drift(x,FAM):   # by family, in the family's units, cut at 0 after the average; D adds the level's
    t=np.zeros(x.shape[:-1]+(NR,))
    for _,i,rel,_ in FAM: u=LEV[i]**2 if rel else 1.; t[...,i]=np.maximum(0,(x[...,i]/u).mean(-1,keepdims=True))*u
    t[...,ID]+=np.maximum(0,x[...,LV])[...,None]; return t
X0=rowx(Y3,sy2,so2,Y6,se2)
def families():
    out=[]; note=[]
    for n,i,rel,yr in F0:
        u=LEV[i]**2 if rel else np.ones(len(i)); x=X0[i]/u; p=max(0,x.mean()); 
        if len(i)==1: out.append((n,i,rel,yr)); continue
        if yr==6: r=np.sqrt(np.maximum(0,x)/max(p,1e-30)); lim=1.8
        else: s=so2[:,i].mean(0)/u; r=(x+s)/(s+p); lim=np.log(20*len(i))
        go=r>lim if p>0 or yr==3 else np.zeros(len(i),bool); note.append('%s: '%n+('no drift in the family' if p==0 and yr==6 else 'largest %.2f (limit %.2f)'%(r.max(),lim))+'%s'%(' LEAVES: '+'; '.join(', '.join(NM[j][1:]) for j in i[go]) if go.any() else '')); out.append((n,i[~go],rel,yr)); 
        if go.any(): out.append((n+', apart',i[go],rel,yr))
    return out,note
FAM,NOTE=families(); FO=np.zeros(NR,int); CAP=np.ones(NR,bool)
for f,(n,i,rel,yr) in enumerate(FAM): FO[i]=f; CAP[i]=not(len(i)==1 and yr==3)
t2=drift(X0,FAM); TL=np.sqrt(max(0,X0[LV])); TO=np.sqrt(np.maximum(0,t2-np.where(np.isin(R(NR),ID),TL**2,0))); TR=np.sqrt(np.maximum(0,X0[:NR])); sm2=sy2.mean(0)[:NR]/4; sj2=sJ2[:NR]; eJ=np.sqrt(sj2+.375*t2)
o3=ow(Y3); o3[:,LV]=Y3[:,ID].mean(1); o3=o3-o3.mean(0); UN=o3/np.maximum(np.sqrt((o3**2).sum(0)),1e-12)
def made(r,T,w,tau,ny):   # the years' drift in world w: (T,ny,114), the level in the last column and in D's rows
    if w==0: z=r.standard_normal((T,ny,3))@UN; d=np.empty((T,ny,N)); d[...,:NR]=z[...,:NR]*tau; d[...,LV]=z[...,LV]*TL
    else: e=r.standard_normal((T,ny,N)); d=np.empty((T,ny,N)); own_=e[...,:NR] if w==2 else np.sqrt(.5)*e[...,:NR]+np.sqrt(.5)*r.standard_normal((T,ny,len(FAM)))[...,FO]; d[...,:NR]=own_*tau; d[...,LV]=e[...,LV]*TL
    d[...,ID]+=d[...,[LV]]; return d
def world(w,seed,tau):
    r=np.random.default_rng([seed,w]); pk=lambda d:d[r.integers(0,len(d),T)]; dd=made(r,T,w,tau,3); y3=np.stack([pk(d) for d in DV],1)+dd+P['all']; J=pk(DJ)[:,:NR]+.25*dd[:,0,:NR]+.25*dd[:,1,:NR]+.5*dd[:,2,:NR]
    ye=np.stack([pk(d) for d in DE],1)+made(r,T,w,tau,3)[...,S6]+P['all'][S6] if SIX else None; m=np.stack([pk(DV[j]) for j in (0,1,2,0)],1).mean(1)[:,:NR]
    e=np.sqrt(sm2+sj2+.375*drift(rowx(y3,sy2,so2,ye,se2),FAM)); return m-J,e,y3,ye
def yearz(y3,ye):   # each year against the other two; the drift from the years left
    o=[]
    for a in range(3): b=[i for i in range(3) if i!=a]; t=drift(rowx(y3[...,b,:],sy2[b],so2[b],ye,se2),FAM); o.append((y3[...,a,:NR]-y3[...,b,:NR].mean(-2))/np.sqrt(sy2[a,:NR]+sy2[b][:,:NR].sum(0)/4+1.5*t))
    return np.stack(o,-2)
def tally(z): a=np.abs(z); return np.stack([(a[...,G==g]>2).sum(-1) for g in GS],-1),np.stack([(a[...,(G==g)&CAP]>4).any(-1) for g in GS],-1)
ok=lambda t,K:(t[0]<=np.array(K))&~t[1]
def findk(TT):
    K=[next((k for k in range(SIZE[i]+1) if all(((t[0][:,i]<=k)&~t[1][:,i]).mean()>=.9 for t in TT)),SIZE[i]) for i in range(6)]; K0=list(K); n=0; al=lambda K:min(ok(t,K).all(1).mean() for t in TT)
    while al(K)<.9 and n<12: K[ORD[n%6]]+=1; n+=1
    return K0,K,n
pc=lambda v:' '.join('%5.1f'%(100*x) for x in np.atleast_1d(v))
LINES=[('A fair of 100',IA[0]),('A fouls 25 up',IA[1]),('B turn SD',IB[0]),('B turn middle half',IB[1])]+[('D speed %dth'%q,ID[7*i:7*i+7]) for i,q in enumerate(PQ)]
def line_(v,i): y=v[...,i]; mx=(WT*ST).sum(); b=(y*WT*(ST-mx)).sum(-1)/(WT*(ST-mx)**2).sum(); return b,(y*WT).sum(-1)-b*mx
def wrong():
    a=np.zeros(NR); al=P['all']
    for _,i in LINES: a[i]=-.25*line_(al,i)[0]*ST
    for j in range(14,32,3): a[j:j+3]=-.25*(al[j+2]-al[j])/8*np.array([-4,0,4])
    b=np.zeros(NR); b[ID]=1; c=np.zeros(NR); c[IC]=1.5; d=np.zeros(NR); d[IB[0]]=al[IB[0][3]]-al[IB[0]]; return (('3/4 of the slope, A B D',a),('D 1.0 mph high',b),('C foul speeds 1.5 mph high',c),('B SD flat at its level at 0',d))
if __name__=='__main__':
    O=os.path.join(H,'out'); part=np.stack([sm2,sj2,.375*t2]); big=part.argmax(0); nm=('model','judged','years'); E=np.sqrt(part.sum(0))
    with open(O+'/rows.txt','w') as f:
        print("group | row | MLB all | 2024 2025 2026 | even odd | INPUT (not to be judged on) | JUDGED, its error (sampling + .375 drift) | the error of a miss with a four-season model's sampling, its largest part | drift a year | JUDGED by way 2 of the unread fouls",file=f)
        for j,(g,t,u) in enumerate(NM): v=lambda x:('%8.3f' if g=='F' or j in IE[0] else '%7.2f')%x; print(g,'| %-32s'%(t+', '+u),'|',v(P['all'][j]),'|',*(v(P[k][j]) for k in YK),'|',v(P['even'][j]),v(P['odd'][j]),'|',v(P['input'][j]),'|',v(P['judged'][j]),v(eJ[j]),'|',v(E[j]),nm[big[j]],'' if CAP[j] else 'outside the cap','|',v(np.sqrt(t2[j])),'|',v(P2['judged'][j]) if abs(P2['judged'][j]-P['judged'][j])>1e-9 else '   same',file=f)
        print('level row: exit speed of every read touched ball, mean of four quantiles |',' '.join('%.2f'%x for x in ([*Y6[:,-1]] if SIX else [])+[*Y3[:,LV]]),file=f)
    print('six years' if SIX else 'THREE YEARS ONLY: the early fetch did not finish','| rows a group',' '.join('%s %d'%v for v in zip(GS,SIZE)),'| outside the cap:','; '.join(', '.join(NM[j]) for j in np.flatnonzero(~CAP))); print('\nWHO LEAVES A FAMILY'); print(*('  '+n for n in NOTE),sep='\n')
    print('\nDRIFT A YEAR BY FAMILY (SD; shares of level in 100): used | on 2024 to 2026 alone | rows past two errors of 100 in a right model, by world: below'); X3=excess(ow(Y3),so2)
    for n,i,rel,yr in FAM: u=LEV[i]**2 if rel else 1.; q=lambda x:(100 if rel else 1)*np.sqrt(max(0,(x[i]/u).mean())); print('  %-26s %2d rows, %d years: %.3f | three years %.3f | sampling SD of a year %.3f'%(n,len(i),yr,q(X0),q(X3),(100 if rel else 1)*np.sqrt((so2[:,i].mean(0)/u).mean())))
    print("  level of exit speed: six years %.3f | all touched, three years %.3f | D's own 28-row mean, three years %.3f"%(TL,np.sqrt(max(0,Y3[:,LV].var(ddof=1)-sy2[:,LV].mean())),np.sqrt(max(0,Y3[:,ID].mean(1).var(ddof=1)-np.mean([d[:,ID].mean(1).var(ddof=1) for d in DV])))))
    print("  of D's drift variance the level is, of 100:",*('%s %.0f'%(n,100*TL**2/max(t2[i[0]],1e-12)) for n,i,_,_ in FAM if n[0]=='D'))
    print('  a miss\'s error, largest part, rows:',*('%s '%g+' '.join('%s %d'%(nm[k],(big[G==g]==k).sum()) for k in range(3))+';' for g in GS))
    print("\nINPUTS (even games of 2024, 2025): slope a mph, level at 0 | JUDGED's line, to read only | all")
    for n,i in LINES: print('  %-20s'%n,' | '.join('%+.3f (%.3f) at %.2f (%.2f)'%((lambda p,b:(p[0],b[0].std(),p[1],b[1].std()))(line_(P[k],i),line_(B[k],i))) for k in ('input','judged')),'| %+.3f at %.2f'%line_(P['all'],i),'(sampling errors)')
    for j in [46,*IC[1::4],IF[0],IF[4],IF[8]]: print('  %-34s input %.3f | judged %.3f (%.3f)'%(', '.join(NM[j]),P['input'][j],P['judged'][j],eJ[j]))
    z=(P['input']-P['judged'])[:NR]/np.sqrt(B['input'].var(0,ddof=1)[:NR]+sj2+.375*t2); print('  INPUT against JUDGED, rows past two errors:',*('%s %d'%(g,(np.abs(z)>2)[G==g].sum()) for g in GS),'largest %.1f'%np.abs(z).max())
    def run(tau,title,given=None):
        W_=[(w,s,world(w,s,tau)) for w in range(3) for s in SEEDS]; Z=[a[2][0]/a[2][1] for a in W_]; TT=[tally(z) for z in Z]; K0,K,n=findk(TT); print('\n'+title); print('  k',dict(zip(GS,K0)),'| after %d raises'%n,dict(zip(GS,K)))
        for (w,s,_),z,t in zip(W_,Z,TT): print('  %-12s seed %d: rows past two of 100 %.1f, past four %.3f | k: %s at once %.1f | raised: %s at once %.1f | the cap alone at once %.1f'%(WN[w],s,100*(np.abs(z)>2).mean(),100*(np.abs(z[:,CAP])>4).mean(),pc(ok(t,K0).mean(0)),100*ok(t,K0).all(1).mean(),pc(ok(t,K).mean(0)),100*ok(t,K).all(1).mean(),100*(~t[1]).all(1).mean()))
        if given:
            for (w,s,_),t in zip(W_,TT): print("  with the RULE'S OWN k %s, %-12s seed %d: %s at once %.1f"%(given,WN[w],s,pc(ok(t,given).mean(0)),100*ok(t,given).all(1).mean()))
        print('  rows past two of 100 by family (three worlds):'); [print('    %-26s %s'%(FAM[f][0],pc([np.mean([(np.abs(z[:,FAM[f][1]])>2).mean() for (w,_,_),z in zip(W_,Z) if w==v]) for v in range(3)]))) for f in range(len(FAM))]
        for (w,s,(d,e,y3,ye)) in W_: t=tally(yearz(y3,ye)); print('  a made year, %-12s seed %d: %s at once %.1f'%(WN[w],s,pc(ok(t,K).mean((0,1))),100*ok(t,K).all(-1).mean()),'| wrong models, caught of 100:',', '.join('%s %.1f (%s)'%(n,100*(1-ok(t,K).all(1).mean()),pc(1-ok(t,K).mean(0))) for n,h in wrong() for t in [tally((d+h)/e)]),flush=True)
        yz=yearz(Y3,Y6); t=tally(yz)
        for a in range(3): print('  ',YK[a],*('%s %d%s;'%(GS[i],t[0][a,i],' past four' if t[1][a,i] else '') for i in range(6)),'FAILS: '+(''.join(GS[i] for i in range(6) if not ok(t,K)[a,i]) or 'none'),'| with k unraised: '+(''.join(GS[i] for i in range(6) if not ok(t,K0)[a,i]) or 'none'),'| past two:','; '.join('%s %s, %s %+.1f'%(*NM[j],yz[a,j]) for j in np.flatnonzero(np.abs(yz[a])>2)))
        return K
    KK=run(TO,"THE RULE: drift of its family's size (the criteria are scored here)"); run(TR,"READ BESIDE: each row its own drift size, cut at 0 row by row; k found again in that world (nothing scored)",KK)
