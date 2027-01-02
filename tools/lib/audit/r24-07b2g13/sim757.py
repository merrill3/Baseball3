# 757 parts 1 to 3: the table of rows with errors, inputs, the right model's pass rate, MLB's years, the half-slope model.   python3 -I -B -W ignore sim757.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib757 import *
SN=['all','2024','2025','2026','even','odd','input','judged']; P=np.load(W+'/p757.npy'); p={k:P[0][i] for i,k in enumerate(SN)}; p2={k:P[1][i] for i,k in enumerate(SN)}; B={k:np.load(W+'/b757-%s.npy'%k) for k in ('judged','2024','2025','2026','input')}
dv={k:v-v.mean(0) for k,v in B.items()}; s={k:v.std(0,ddof=1) for k,v in B.items()}; Yk=('2024','2025','2026'); Y=np.stack([p[k] for k in Yk]); sy=np.stack([s[k] for k in Yk]); sd=Y.std(0,ddof=1); ys=sd/np.sqrt(3)
sAll=np.sqrt((sy**2).sum(0))/3; eAll=np.maximum(sAll,ys); eJ=np.maximum(s['judged'],ys); tau=np.sqrt(np.maximum(0,sd**2-(sy**2).mean(0))); SIZE=[(G==g).sum() for g in GS]
LINES=[('A fair of 100',range(0,9)),('A fouls 25 up',range(9,18)),('B turn SD',range(36,45)),('B turn middle half',range(45,54))]+[('D speed %dth'%q,range(71+9*i,80+9*i)) for i,q in enumerate(PQ)]
def line_(v,i,w): x=ST; y=v[...,list(i)]; mx=(w*x).sum(); b=(y*w*(x-mx)).sum(-1)/(w*(x-mx)**2).sum(); return b,(y*w).sum(-1)-b*mx
def yearz(Yv,strict):   # each year against the other two
    o=[]
    for a in range(3):
        b,c=[i for i in range(3) if i!=a]; g=np.abs(Yv[...,b,:]-Yv[...,c,:]); so=np.sqrt(sy[b]**2+sy[c]**2); t2=np.maximum(0,g**2/2-so**2/2); ea=sy[a] if strict else np.sqrt(sy[a]**2+t2); eo=so/2 if strict else np.maximum(so/2,g/2); o.append((Yv[...,a,:]-(Yv[...,b,:]+Yv[...,c,:])/2)/np.hypot(ea,eo))
    return np.stack(o)
def sim(T,shift=0,seed=757):
    r=np.random.default_rng(seed); V=(Y-Y.mean(0))/np.maximum(sd,1e-9)/np.sqrt(2); dr=lambda:tau*(r.standard_normal((T,3))@V); pick=lambda k:dv[k][r.integers(0,len(dv[k]),T)]
    dd=np.stack([dr() for _ in range(3)],1); J=pick('judged')+.25*dd[:,0]+.25*dd[:,1]+.5*dd[:,2]; Yv=np.stack([pick(k) for k in Yk],1)+dd; e1=np.maximum(s['judged'],Yv.std(1,ddof=1)/np.sqrt(3))
    mo=np.stack([dv[Yk[j%3]][r.integers(0,len(dv[Yk[j%3]]),T)] for j in r.permutation(4)],1); m=mo.mean(1)+shift; e2=np.maximum(np.sqrt((sy**2).mean(0))/2,mo.std(1,ddof=1)/2); d=m-J
    return d/np.hypot(e1,e2),d/np.sqrt(s['judged']**2+.375*tau**2+(sy**2).mean(0)/4),Yv
def cnt(z): a=np.abs(z); return np.stack([(a[...,G==g]>2).sum(-1) for g in GS],-1),np.stack([(a[...,G==g]>4).any(-1) for g in GS],-1)
def rule(z,K): c,f=cnt(z); return (c<=np.array(K))&~f
def findk(z):
    K=[]
    for i in range(6):
        k=0
        while rule(z,[99 if j!=i else k for j in range(6)])[:,i].mean()<.9 and k<SIZE[i]: k+=1
        K.append(k)
    return K   # k = the group's size: no k reaches it
pc=lambda v:' '.join('%5.1f'%(100*x) for x in v)
if __name__=='__main__':
    out=open(os.path.dirname(os.path.abspath(__file__))+'/out/rows.txt','w'); print('group | row | MLB all | 2024 2025 2026 | even odd | INPUT (not to be judged on) | JUDGED, its error, from s = sampling or y = the years | JUDGED by way 2 of the unread fouls | resampling of one year',file=out)
    for j,(g,t,u) in enumerate(NM): f=(lambda v:'%8.3f'%v) if g=='F' or (g=='E' and j<111) else (lambda v:'%7.2f'%v); print(g,'| %-26s'%(t+', '+u),'|',f(p['all'][j]),'|',*(f(p[k][j]) for k in Yk),'|',f(p['even'][j]),f(p['odd'][j]),'|',f(p['input'][j]),'|',f(p['judged'][j]),f(eJ[j]),'y' if ys[j]>s['judged'][j] else 's','|',f(p2['judged'][j]) if abs(p2['judged'][j]-p['judged'][j])>1e-9 else '   same','|',f(sy[:,j].mean()),file=out)
    out.close(); print('rows a group',dict(zip(GS,SIZE)),'| error set by the years, rows of a group',*('%s %d'%(g,(ys>s['judged'])[G==g].sum()) for g in GS),'| largest correlation inside JUDGED draws, pairs past .5: %d of %d'%((lambda c:((np.abs(c)>.5).sum()-NR)//2)(np.corrcoef(B['judged'].T)),NR*(NR-1)//2))
    w=pd.read_pickle(W+'/hold757.pkl')[1]['all']; M=theirs(); d=own(M); d=d[touched(d,9)]; wt=np.bincount(np.clip(np.round(d.d/2),-4,4).astype(int)+4)/len(d); print('\nINPUTS (even games of 2024 and 2025): slope a mph and level at d = 0, error; JUDGED\'s line beside, to read only')
    for t,i in LINES:
        r=[]
        for k in ('input','judged'): b,a=line_(p[k],i,wt); bb,aa=line_(B[k],i,wt); by=np.array([line_(Y[q],i,wt) for q in range(3)]).std(0,ddof=1)/np.sqrt(2 if k=='input' else 3); r.append('%+.3f (%.3f) at %.2f (%.2f)'%(b,max(bb.std(),by[0]),a,max(aa.std(),by[1])))
        print('  %-20s'%t,' | '.join(r))
    for j in [54]+list(range(56,71,4))+[120,124,128]: print('  %-34s input %.3f (%.3f) | judged %.3f (%.3f)'%(NM[j][0]+' '+NM[j][1]+', '+NM[j][2],p['input'][j],max(s['input'][j],sd[j]/np.sqrt(2)),p['judged'][j],eJ[j]))
    z=(p['input']-p['judged'])/np.sqrt(s['input']**2+s['judged']**2+.625*tau**2); print('INPUT against JUDGED, rows past two errors:',*('%s %d'%(g,(np.abs(z)>2)[G==g].sum()) for g in GS),'largest %.1f'%np.abs(z).max())
    T=20000; z,zk,Yv=sim(T); np.save(W+'/simz757.npy',z[:4000].astype('f4')); print('\nA RIGHT MODEL: rows past two of 100: %.1f, past three %.2f, past four %.3f (errors known: %.1f, %.2f, %.3f)'%tuple(100*(np.abs(v)>c).mean() for v in (z,zk) for c in (2,3,4))); print('pass of 100 by k, none past four',' | columns',*GS)
    for k in range(0,11): print('  k=%2d'%k,pc(rule(z,[k]*6).mean(0)),'| errors known',pc(rule(zk,[k]*6).mean(0)))
    print('  the cap of four alone',pc((~cnt(z)[1]).mean(0)),'| a cap of three alone',pc(np.array([(np.abs(z[:,G==g])<=3).all(1).mean() for g in GS])))
    K=findk(z); print('K, 9 in 10 a group:',dict(zip(GS,K)),pc(rule(z,K).mean(0)),'| all groups at once %.1f (errors known %.1f)'%(100*rule(z,K).all(1).mean(),100*rule(zk,K).all(1).mean())); K0=list(K); o=[0,3,1,2,4,5]; n=0
    while rule(z,K).all(1).mean()<.9 and n<12: K[o[n%6]]+=1; n+=1; print('   raised',GS[o[(n-1)%6]],K,'all groups %.1f'%(100*rule(z,K).all(1).mean()))
    print('K for all groups at once (if under 90 after two rounds of raises: NO k reaches it; what is left is the cap of four):',dict(zip(GS,K)),pc(rule(z,K).mean(0)),'| all at once %.1f (errors known %.1f)'%(100*rule(z,K).all(1).mean(),100*rule(zk,K).all(1).mean())); import json; json.dump([K0,K],open(W+'/k757.json','w')); print('  rows past two in a right model, mean',*('%s %.1f'%v for v in zip(GS,cnt(z)[0].mean(0))))
    for strict in (False,True):
        yz=yearz(Y,strict); c,f=cnt(yz); sz=yearz(Yv,strict); print('\nMLB\'S YEARS, each against the other two,','sampling errors alone' if strict else 'as the rule would')
        for a in range(3): print('  ',Yk[a],*('%s %d past two%s;'%(GS[i],c[a,i],', past four' if f[a,i] else '') for i in range(6)),'passes K0:',''.join(GS[i] for i in range(6) if rule(yz,K0)[a,i]),'| K:',''.join(GS[i] for i in range(6) if rule(yz,K)[a,i]),'| largest %.1f'%np.abs(yz[a]).max()); print('       past two:','; '.join('%s %s, %s %+.1f'%(*NM[j],yz[a,j]) for j in np.flatnonzero(np.abs(yz[a])>2)))
        print('   a made year of the same kind passes, K0:',pc(rule(sz,K0).mean((0,1))),'all %.1f'%(100*rule(sz,K0).all(-1).mean()),'| K:',pc(rule(sz,K).mean((0,1))),'all %.1f'%(100*rule(sz,K).all(-1).mean()))
    sh=np.zeros(NR)
    for t,i in LINES: sh[list(i)]=-.5*line_(p['all'],i,wt)[0]*ST
    for a in range(18,36,3): sh[a:a+3]=-.5*(p['all'][a+2]-p['all'][a])/8*ST[[2,4,6]]
    h=sim(T,sh)[0]; print('\nHALF THE SLOPE by step (A, B, D), passes of 100, K0:',pc(rule(h,K0).mean(0)),'| K:',pc(rule(h,K).mean(0)),'| rows past two, mean',*('%s %.1f'%v for v in zip(GS,cnt(h)[0].mean(0))))
