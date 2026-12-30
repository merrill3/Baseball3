# 7b2u16: e3 and e3h from e2 (plan.md): each lever moved on its own measure alone, in turn, until none moves; everything else e2's.   python3 -u -W ignore fit682.py e2 HOLDAIM|held SEED ..
from lib682 import *; from multiprocessing import get_context; import copy
arm=sys.argv[1]; hold=sys.argv[2]; S=[int(x) for x in sys.argv[3:]]; l0=lev5(arm); C,t=load(DD,arm,S); c=C[C.base==1].reset_index(drop=True); c3=C[C.base==2].reset_index(drop=True); H,A=prep(c); A.attrs['nc']=len(c); pw,nc,_=played_who(arm,S); N=len(c)
pk=pd.factorize(A.p.astype(str)+'/'+A.y.astype(str))[0]; one=(A.occ==1).values; n=np.bincount(c.rk,(c.occ==1)*1.); V=np.bincount(c.rk,c.v)/np.maximum(np.bincount(c.rk),1); q=n>=162; left=A.left.values.astype(int); nh=np.bincount(c.left.values.astype(int))
def habit(w):                   # the habit row's own estimator on drawn tries; the draws' numbers fixed, so the row moves smoothly
    lam=KAP*np.bincount(A.rk.values[one],w[one],len(n))[q]; u=np.random.default_rng(680).random((8,q.sum())); return np.mean([L6.bn(poisson.ppf(x,lam),n[q],L6.spd(V[q]))[1] for x in u])
def LR(w): a=np.bincount(left,w); return a[1]/nh[1]/(a[0]/nh[0])
def read(l):
    e,w=goes(c,H,A,l); r=who_goes(A,w,KAP,nc); r.update(habit=habit(w),LR=LR(w),out=100*(w*e['pout']).sum()/w.sum(),gainL=(w*e['gain'])[left==1].sum()/w[left==1].sum(),gainR=(w*e['gain'])[left==0].sum()/w[left==0].sum(),tries=w.sum()*KAP/len(S)); h=hrows(e['T2'],e['d'],A.left,pk,w); r.update({k:h[k] for k in ('relsd','dhand','relhand')}); r['hold']=drawn(pk,e['gain'],w,24)[0]; r['third']=(E0.emu(c3,l,2)['g0']*mult(l['when'],c3,1)).sum()*KAP/len(S)
    a=lambda h:100*(w*e['pout'])[left==h].sum()/w[left==h].sum(); r['outL-R']=a(1)-a(0); return r
r0=read(l0); BK=['band %d'%i for i in range(5)]; RK=['runner '+z for z in ('25','50','75','90')]
MLB=dict(habit=(.67,.04),LR=(.78,.06),hold=(.94,.05),relhand=(.27,.06),third=(r0['third'],1.),**{k:(x[0],x[1]) for k,x in zip(BK,OM['bands']['all tries'])},**{k:(x[0],x[1]) for k,x in zip(RK,OM['curve'][1:5])})
# (reading, its error) of e2 as played, state.md 680: an aim is shifted only where the emulator is off by more than that error
PL=dict(habit=(.82,.02),LR=(.78,.02),relhand=(.13,.04),**{k:(pw[k],s) for k,s in zip(BK+RK,(.23,.43,.27,1.24,1.71,.01,.03,.10,.15))}); PL['hold']=drawn.played if hasattr(drawn,'played') else (.58,.12)
AIM={}
for k,(m,s) in MLB.items():
    d=r0[k]-PL[k][0] if k in PL else 0; AIM[k]=(m+(d if k in PL and abs(d)>PL[k][1] else 0),s); print('  %-10s MLB %.3f | e2 played %s, emulated %.3f | aim %.3f'%(k,m,'%.3f (%.3f)'%PL[k] if k in PL else '-',r0[k],AIM[k][0]))
def setl(l,k,v):
    l=copy.deepcopy(l)
    if k=='L': l['when']['hand'][0][1]=v
    elif k in ('lev2','lev3'): l['level'][k=='lev3']=v
    else: l[k]=v
    return l
def getl(l,k): return l['when']['hand'][0][1] if k=='L' else l['level'][k=='lev3'] if k in ('lev2','lev3') else l.get(k,0.)
LV=[('habit',['habit'],.3,1.2),('green',RK,0.,1.),('lev2',BK,-.1,.5),('L',['LR'],.2,1.2),('lev3',['third'],.2,.7)]+([] if hold=='held' else [('hold',['hold'],0.,.3)])
def allr(l):
    e,w=goes(c,H,A,l); r=who_goes(A,w,KAP,nc); r.update(habit=habit(w),LR=LR(w),relhand=hrows(e['T2'],e['d'],A.left,pk,w)['relhand'],third=(E0.emu(c3,l,2)['g0']*mult(l['when'],c3,1)).sum()*KAP/len(S)); return r
def jobf(i): return allr(job[i])
def par(f,n):
    with get_context('fork').Pool(4) as p: return p.map(f,range(n),chunksize=1)
def run(l,LV,turns=10,quiet=False):         # every lever at the best of its own measure at once: J_k(own)' (miss + J step) = 0 for each lever k, the slopes by a small step, four at a time
    global job; ks=[a for _,a,*_ in LV]; al=[a for x in ks for a in x]; miss=lambda r:np.array([(r[a]-AIM[a][0])/AIM[a][1] for a in al]); own=[[al.index(a) for a in x] for x in ks]; st=np.array([(hi-lo)*.03 for *_,lo,hi in LV])
    for i in range(turns):
        x=np.array([getl(l,k) for k,*_ in LV]); L=[l]+[setl(l,k,x[j]+st[j]) for j,(k,*_) in enumerate(LV)]; job=L
        R=[miss(r) for r in (map(jobf,range(len(L))) if quiet else par(jobf,len(L)))]
        J=np.array([(r-R[0])/s for r,s in zip(R[1:],st)]).T; M=np.array([J[o,k]@J[o] for k,o in enumerate(own)]); v=-np.array([J[o,k]@R[0][o] for k,o in enumerate(own)]); d=np.clip(np.linalg.solve(M,v),-5*st,5*st)
        for (k,_,lo,hi),a,b in zip(LV,x,d): l=setl(l,k,float(np.clip(a+b,lo,hi)))
        quiet or print('  turn %d: '%(i+1)+' '.join('%s %.4f'%(k,getl(l,k)) for k,*_ in LV),flush=True)
        if (abs(d)<.03*st).all(): break
    return l
def save(l,out):
    rd=lambda x:[rd(y) for y in x] if isinstance(x,(list,tuple)) else {k:rd(y) for k,y in x.items()} if isinstance(x,dict) else round(float(x),4); hd=l.pop('handed'); l=rd(l); l['handed']=hd; b=json.load(open(H9+'/../r24-07b2u15/arms/e2.json'))
    b.update({'CPU.steal.when':l['when'],'CPU.steal.green':l['green'],'CPU.steal.habit':l['habit'],'STEAL.level':l['level'],'STEAL.hold':dict(sd=l['hold'])}); b.update({'STEAL.leftCost':l['leftCost']} if l.get('leftCost') else {}); json.dump(b,open(H9+'/arms/%s.json'%out,'w')); json.dump(l,open(H9+'/arms/l%s.json'%out,'w')); return l
print('e3: green on the curve alone; at each green every other lever stands at the best of its own measure (the level of tries is the bands\' to set)')
IN=[x for x in LV if x[0]!='green']; GR=[.0,.1,.2,.3,.371,.45,.55,.65]; cost=lambda r:sum(((r[k]-AIM[k][0])/AIM[k][1])**2 for k in RK); bc=lambda r:sum(((r[k]-AIM[k][0])/AIM[k][1])**2 for k in BK)
def at(i): l=run(setl(l0,'green',GR[i]),IN,5,True); r=allr(l); return l,r
Z=par(at,len(GR)); f=[cost(r) for _,r in Z]
for g,(l,r),v in zip(GR,Z,f): print('  green %.3f: curve cost %5.1f (25 50 75 90: %s) | bands cost %5.1f (%s) | habit %.3f level %.3f left %.3f third %.3f'%(g,v,' '.join('%.2f'%r[k] for k in RK),bc(r),' '.join('%.1f'%r[k] for k in BK),l['habit'],l['level'][0],l['when']['hand'][0][1],l['level'][1]))
i=int(np.clip(np.argmin(f),1,len(GR)-2)); a=np.polyfit(GR[i-1:i+2],f[i-1:i+2],2); g=float(np.clip(-a[1]/2/a[0],GR[i-1],GR[i+1])) if a[0]>0 else GR[int(np.argmin(f))]; print('  best green %.4f'%g); l3=run(setl(Z[i][0],'green',g),IN,8)
l3=save(l3,'e3'); r3=read(l3)
print('e3h: e3, the cost and the left-hander\'s share of goes only'); lh=run(dict(copy.deepcopy(l3),leftCost=.03),[('leftCost',['relhand'],0.,.12),('L',['LR'],.2,1.4)]); lh=save(lh,'e3h'); rh=read(lh)
print('  %-10s %8s %8s %8s %8s'%('emulated','e2','e3','e3h','aim')); print('\n'.join('  %-10s %8.3f %8.3f %8.3f %8s'%(k,r0[k],r3[k],rh[k],'%.3f'%AIM[k][0] if k in AIM else '') for k in r0))
